#!/usr/bin/env python3
"""Rebuild a syntax inventory of the pinned IPED checkout; no project dependencies.

Requires Python 3.9+ and a full JDK 17+. Does not compile or execute IPED.
Generated documents are evidence indexes, not an automatically inferred ontology.
"""
import argparse
import collections
import csv
import hashlib
import json
import re
import subprocess
import tempfile
import urllib.parse
import xml.etree.ElementTree as ET
from pathlib import Path

CAT = Path(__file__).resolve().parents[1]
ROOT = CAT.parent / "IPED"
COMMIT = "3bf1af4743ef6e8fda76894c6be5116219af3ae5"
URL = f"https://github.com/sepinf-inc/IPED/blob/{COMMIT}/"
DATA = CAT / "dados"
GEN = CAT / "gerado"


def git(*args):
    return subprocess.check_output(["git", "-C", str(ROOT), *args], text=True).strip()


def link(path, line=1):
    return URL + urllib.parse.quote(path, safe="/") + (f"#L{line}" if line is not None else "")


def compact(value):
    return re.sub(r"\s+", " ", str(value or "")).strip()


def cell(value):
    return compact(value).replace("|", "&#124;").replace("`", "&#96;").replace("<", "&lt;").replace(">", "&gt;")


def code(value):
    return "`" + (compact(value) or "—").replace("|", "\\|").replace("`", "'") + "`"


def cite(record, label="fonte"):
    return f"[{label}]({record.get('source_url') or link(record['path'], record['line'])})"


def dump(name, rows):
    (DATA / (name + ".json")).write_text(json.dumps(rows, ensure_ascii=False, indent=2) + "\n")


def csvout(name, rows, keys):
    with (DATA / (name + ".csv")).open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=keys, extrasaction="ignore")
        writer.writeheader()
        for row in rows:
            writer.writerow({k: json.dumps(row[k], ensure_ascii=False) if isinstance(row.get(k), (list, dict)) else row.get(k) for k in keys})


def strip_xml_comments(text):
    return re.sub(r"<!--.*?-->", lambda m: re.sub(r"[^\n]", " ", m.group()), text, flags=re.S)


def lineat(text, pos):
    return text.count("\n", 0, pos) + 1


def family(path, package=""):
    if package.startswith("iped.parsers."):
        return "parsers-" + package.split(".")[2]
    if "/java-dbf/" in path:
        return "parsers-java-dbf"
    return path.split("/")[0]


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--check", action="store_true", help="Verify tracked-source fingerprints and generated source links without rebuilding")
    args = cli.parse_args()
    if args.check:
        validate()
        return
    if git("rev-parse", "HEAD") != COMMIT:
        raise SystemExit("Checkout differs from pinned snapshot; review and update COMMIT explicitly")
    if git("status", "--porcelain", "--untracked-files=no"):
        raise SystemExit("IPED tracked files have local modifications; inventory requires the pristine snapshot")
    files = sorted(git("ls-files").splitlines())
    java = [p for p in files if p.endswith(".java")]
    DATA.mkdir(parents=True, exist_ok=True)
    GEN.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="iped-catalog-") as temp:
        names = Path(temp) / "java-files.txt"
        names.write_text("\n".join(java) + "\n")
        result = subprocess.run(["java", str(Path(__file__).with_name("JavaInventory.java")), str(ROOT), str(names)], text=True, capture_output=True)
        if result.returncode:
            raise SystemExit(result.stderr)
        records = [json.loads(line) for line in result.stdout.splitlines()]
    texts = {p: (ROOT / p).read_text(encoding="utf-8-sig") for p in java}
    packages = {r["path"]: r["package"] for r in records if r["kind"] == "source"}
    for r in records:
        r["source_url"] = link(r["path"], r["line"])
        r["scope"] = "test" if "/src/test/" in r["path"] else "main"
        r["family"] = family(r["path"], packages[r["path"]])
    grouped = collections.defaultdict(list)
    for r in records:
        grouped[r["kind"]].append(r)
    types = {r["qualified_name"]: r for r in grouped["type"]}
    fields = collections.defaultdict(list)
    for r in grouped["field"]:
        fields[r["owner"]].append(r)
    imports = {r["path"]: [s.removeprefix("import ").rstrip(";") for s in r["imports"] if not s.startswith("import static ")] for r in grouped["source"]}
    static_imports = {r["path"]: [s.removeprefix("import static ").rstrip(";") for s in r["imports"] if s.startswith("import static ")] for r in grouped["source"]}

    def resolve(expr, path, owner, seen=None):
        """Conservative constant expansion: literal, concatenation, known fields only."""
        if not expr:
            return None
        expr = compact(expr)
        seen = set() if seen is None else seen
        if expr in seen:
            return None
        seen = seen | {expr}
        if re.fullmatch(r'"(?:[^"\\]|\\.)*"', expr):
            try:
                return json.loads(expr)
            except ValueError:
                return None
        # Split concatenation only outside calls and quoted strings.
        parts, start, depth, quote, escaped = [], 0, 0, None, False
        for pos, char in enumerate(expr):
            if quote:
                if escaped: escaped = False
                elif char == "\\": escaped = True
                elif char == quote: quote = None
            elif char in ('"', "'"): quote = char
            elif char in "([{": depth += 1
            elif char in ")]}": depth -= 1
            elif char == "+" and depth == 0:
                parts.append(expr[start:pos].strip())
                start = pos + 1
        parts.append(expr[start:].strip())
        if len(parts) > 1:
            resolved = [resolve(s, path, owner, seen) for s in parts]
            return "".join(resolved) if all(isinstance(v, str) for v in resolved) else None
        call = re.fullmatch(r"(?:Property\.\w+|MediaType\.(application|audio|image|video|text|parse))\((.*)\)", expr)
        if call:
            value = resolve(call[2], path, owner, seen)
            if value is None:
                return None
            return value if not call[1] or call[1] == "parse" else call[1] + "/" + value
        if re.fullmatch(r"[\w.$]+", expr):
            if "." in expr:
                class_name, name = expr.rsplit(".", 1)
                candidates = [class_name, packages[path] + "." + class_name]
                candidates += [i for i in imports[path] if i.endswith("." + class_name)]
            else:
                name = expr
                candidates = [owner, owner.split("$")[0]]
            for candidate in candidates:
                for f in fields.get(candidate, []):
                    if f["name"] == name:
                        return resolve(f["initializer"], f["path"], candidate, seen)
            if "." not in expr:
                imported=[]
                for imp in static_imports[path]:
                    if imp.endswith("."+name): imported.append(imp.rsplit(".",1)[0])
                    elif imp.endswith(".*"): imported.append(imp[:-2])
                matches=[f for candidate in dict.fromkeys(imported) for f in fields.get(candidate,[]) if f["name"]==name]
                if len(matches)==1:
                    f=matches[0]
                    return resolve(f["initializer"],f["path"],f["owner"],seen)
        if expr.endswith(".getName()"):
            return resolve(expr[:-10], path, owner, seen)
        if expr.endswith(".toString()"):
            return resolve(expr[:-11], path, owner, seen)
        return None

    def split_arguments(expr):
        result, start, depth, quote, escaped = [], 0, 0, None, False
        for pos,char in enumerate(expr):
            if quote:
                if escaped: escaped=False
                elif char=="\\": escaped=True
                elif char==quote: quote=None
            elif char in ('"',"'"): quote=char
            elif char in "([{": depth+=1
            elif char in ")]}": depth-=1
            elif char=="," and depth==0:
                result.append(expr[start:pos].strip()); start=pos+1
        if expr[start:].strip(): result.append(expr[start:].strip())
        return result

    def expand_set(expr,path,owner,seen=None):
        """Expand only known static collection wrappers. Preserve unresolved terms."""
        seen=set() if seen is None else seen
        if not expr or (path,owner,expr) in seen: return [],[expr]
        seen=seen|{(path,owner,expr)}
        value=resolve(expr,path,owner)
        if value is not None: return [value],[]
        simple=re.fullmatch(r"(?:[\w$]+\.)?([\w$]+)",expr)
        if simple:
            for f in fields.get(owner,[]):
                if f["name"]==simple[1] and f["initializer"]:
                    return expand_set(f["initializer"],path,owner,seen)
        wrapper=re.fullmatch(r"(?:Collections\.(?:singleton|singletonList|unmodifiableSet|emptySet)|Arrays\.asList|Set\.of|MediaType\.set|new\s+(?:HashSet|TreeSet|LinkedHashSet)(?:<[^>]*>)?)\((.*)\)",compact(expr))
        if wrapper:
            values,unresolved=[],[]
            for term in split_arguments(wrapper[1]):
                v,u=expand_set(term,path,owner,seen)
                values+=v; unresolved+=u
            return values,unresolved
        return [],[expr]

    for f in grouped["field"]:
        f["resolved_value"] = resolve(f["initializer"], f["path"], f["owner"])
        outer=(f["java_type"] or "").split("<",1)[0].strip().rsplit(".",1)[-1]
        f["outer_java_type"]=outer
        maps={"Map","SortedMap","NavigableMap","ConcurrentMap","ConcurrentNavigableMap","HashMap","TreeMap","LinkedHashMap","ConcurrentHashMap","ConcurrentSkipListMap","WeakHashMap","IdentityHashMap","EnumMap","Hashtable","Properties"}
        collections_java={"Collection","List","Set","SortedSet","NavigableSet","Queue","Deque","BlockingQueue","BlockingDeque","TransferQueue","ArrayList","LinkedList","HashSet","LinkedHashSet","TreeSet","Vector","Stack","ArrayDeque","PriorityQueue","EnumSet","CopyOnWriteArrayList","CopyOnWriteArraySet","ConcurrentLinkedQueue","ConcurrentLinkedDeque","ConcurrentSkipListSet","LinkedBlockingQueue","ArrayBlockingQueue","LinkedBlockingDeque","PriorityBlockingQueue","DelayQueue","SynchronousQueue","LinkedTransferQueue"}
        f["shape"] = "array" if (f["java_type"] or "").endswith("[]") else "map" if outer in maps else "collection" if outer in collections_java else "scalar-or-object"
        f["is_static"] = "static" in f["modifiers"].split()

    # Structural reference candidates; Java field/reference is not an OWL predicate.
    def bind_type(token, path, owner):
        candidates = [token, packages[path] + "." + token]
        parts = owner.split("$")
        while parts:
            candidates.append("$".join(parts) + "$" + token)
            parts.pop()
        for imp in imports[path]:
            if imp.endswith("." + token): candidates.append(imp)
            elif imp.endswith(".*"): candidates.append(imp[:-1] + token)
        matches = list(dict.fromkeys(c for c in candidates if c in types))
        return matches[0] if len(matches) == 1 else None

    edges = []
    unresolved_types = []
    for t in grouped["type"]:
        if t["scope"] != "main": continue
        references = [("extends", t["extends"])] + [("extends-interface", s) for s in t["extends_interfaces"]] + [("implements", s) for s in t["implements"]]
        references += [("field:" + f["name"], f["java_type"]) for f in fields[t["qualified_name"]]]
        for role, expression in references:
            if not expression: continue
            field = next((f for f in fields[t["qualified_name"]] if role == "field:" + f["name"]), None)
            if field and field["is_static"]: continue
            tokens = list(dict.fromkeys(re.findall(r"[A-Za-z_$][\w$]*(?:\.[A-Za-z_$][\w$]*)*", expression)))
            # Comparable<Message> means implements Comparable, not implements Message.
            if role in ("extends", "extends-interface", "implements"): tokens = tokens[:1]
            for token in tokens:
                if token in ("extends", "super", "boolean", "byte", "short", "char", "int", "long", "float", "double", "void"): continue
                target = bind_type(token,t["path"],t["qualified_name"])
                evidence = field or t
                row = {"from": t["qualified_name"], "role": role, "java_expression": expression, "token": token, "path": evidence["path"], "line": evidence["line"], "source_url": evidence["source_url"], "family": t["family"]}
                if target: edges.append({**row, "to": target, "target_source_url": types[target]["source_url"]})
                else: unresolved_types.append(row)

    # Active configuration occurrences; XML comments excluded, duplicate occurrences retained.
    registries = []
    resources = []
    for path in files:
        if (path.endswith(("ParserConfig.xml", "ExternalParsers.xml", "TaskInstaller.xml", "custom-mimetypes.xml", "CustomSignatures.xml")) or "/META-INF/services/" in path):
            text = (ROOT / path).read_text(encoding="utf-8-sig")
            resources.append({"path": path, "line": 1, "source_url": link(path)})
            if "/META-INF/services/" in path:
                for n, entry in enumerate(text.splitlines(), 1):
                    entry = entry.split("#", 1)[0].strip()
                    if entry:
                        registries.append({"kind": "service", "name": entry, "path": path, "line": n, "source_url": link(path, n), "service": path.rsplit("/", 1)[1]})
                continue
            clean = strip_xml_comments(text)
            root = ET.fromstring(clean)
            counters = collections.defaultdict(int)
            for element in root.iter():
                tag = element.tag.rsplit("}", 1)[-1]
                if tag == "parser":
                    cls = element.attrib.get("class")
                    name = cls or element.findtext("name") or "(anonymous)"
                    pattern = r'<parser\s+class\s*=\s*[\'\"]' + re.escape(cls) + r'[\'\"]' if cls else r'<name>\s*' + re.escape(name) + r'\s*</name>'
                    matches = list(re.finditer(pattern, clean))
                    idx = counters[(tag, name)]
                    counters[(tag, name)] += 1
                    pos = matches[min(idx, len(matches)-1)].start() if matches else 0
                    line = lineat(clean, pos)
                    registries.append({"kind": "parser" if cls else "external_parser", "name": name, "path": path, "line": line, "source_url": link(path, line), "mimes": [e.text.strip() for e in element.iter() if e.tag.rsplit("}",1)[-1] in ("mime", "mime-type") and e.text], "parameters": [{"name": e.attrib.get("name"), "type": e.attrib.get("type"), "value": (e.text or "").strip()} for e in element.iter("param")], "command": element.findtext("command")})
                elif tag == "task":
                    name = element.attrib.get("class") or element.attrib.get("script")
                    pattern = r'<task\s+(?:class|script)\s*=\s*[\'\"]' + re.escape(name) + r'[\'\"]'
                    match = re.search(pattern, clean)
                    line = lineat(clean, match.start()) if match else 1
                    registries.append({"kind": "task", "name": name, "path": path, "line": line, "source_url": link(path, line)})
                elif tag == "mime-type" and element.attrib.get("type"):
                    name = element.attrib["type"]
                    match = re.search(r'<mime-type\s+type\s*=\s*[\'\"]' + re.escape(name), clean)
                    line = lineat(clean, match.start()) if match else 1
                    registries.append({"kind": "mime_definition", "name": name, "path": path, "line": line, "source_url": link(path, line), "aliases": [e.attrib for e in element.findall("alias")], "subclasses": [e.attrib for e in element.findall("sub-class-of")]})

    # Compile-time supported-type return expressions, not evaluated runtime sets.
    parser_types = []
    for t in grouped["type"]:
        if t["scope"] != "main":
            continue
        own_methods = [m for m in grouped["method"] if m["owner"] == t["qualified_name"]]
        own_names = {m["name"] for m in own_methods}
        if "getSupportedTypes" in own_names or any(r["name"] == t["qualified_name"] and r["kind"] == "parser" for r in registries):
            returns=[r for r in grouped["supported_return"] if r["owner"] == t["qualified_name"]]
            candidates,unresolved=[],[]
            for r in returns:
                values,unknown=expand_set(r["expression"],r["path"],r["owner"])
                candidates+=values; unresolved+=unknown
            parser_types.append({**t, "supported_returns":returns, "static_supported_type_candidates":sorted(set(candidates)), "unresolved_supported_expressions":list(dict.fromkeys(unresolved)), "registrations": [r for r in registries if r["name"] == t["qualified_name"] and r["kind"] == "parser"], "has_parse_method": "parse" in own_names})

    metadata = []
    dynamic = []
    for c in grouped["call"]:
        args = c["arguments"]
        if c["scope"] != "main":
            continue
        if c["name"].startswith("getField") or c["name"] in ("getModelField", "getModelFields", "setField", "addFieldValue"):
            dynamic.append({**c, "key_expression": args[0] if args else None, "resolved_key": resolve(args[0], c["path"], c["owner"]) if args else None})
        receiver = c["select"].rsplit(".", 1)[0] if "." in c["select"] else ""
        declared = set(re.findall(r"\bMetadata\s+(\w+)", texts[c["path"]]))
        if (c["name"] in ("set", "add", "remove") and (receiver in declared or "getMetadata()" in receiver or re.search("metadata", receiver, re.I))) or c["name"] in ("setExtraAttribute", "setMediaType", "parseEmbedded", "setParentId", "setParentIds", "writeNode", "writeRelationship"):
            metadata.append({**c, "key_expression": args[0] if args else None, "resolved_key": resolve(args[0], c["path"], c["owner"]) if args else None, "resolved_value":resolve(args[1],c["path"],c["owner"]) if len(args)>1 and c["name"] in ("set","add","setExtraAttribute") else None, "classification": "syntactic-callsite-not-type-bound"})

    for p in parser_types:
        p["output_mime_writes"]=[r for r in metadata if r["owner"]==p["qualified_name"] and r["resolved_key"] in ("Indexer-Content-Type","Content-Type")]
        p["embedded_emit_sites"]=[r for r in metadata if r["owner"]==p["qualified_name"] and r["name"]=="parseEmbedded"]

    tests = [{"path": p, "line": 1 if p.endswith(".java") else None, "source_url": link(p,1 if p.endswith(".java") else None), "family": family(p, packages.get(p, "")), "kind": "test-source" if p.endswith(".java") else "fixture", "size_bytes":(ROOT/p).stat().st_size} for p in files if "/src/test/" in p]
    scripts = []
    for p in files:
        if "/scripts/" in p and p.endswith((".py", ".js")) and "/src/test/" not in p:
            text = (ROOT / p).read_text(encoding="utf-8-sig")
            scripts.append({"path": p, "line": 1, "source_url": link(p), "functions": [{"name": m[1], "line": lineat(text,m.start()), "source_url": link(p,lineat(text,m.start()))} for m in re.finditer(r"(?:^\s*def\s+|\bfunction\s+)(\w+)\s*\(", text, re.M)], "data_calls": [{"expression": compact(m[0]), "line": lineat(text,m.start()), "source_url": link(p,lineat(text,m.start()))} for m in re.finditer(r"[^\n]*(?:setExtraAttribute|setField|parseEmbedded|setMediaType|\.set\(|\.add\()[^\n]*", text)]})

    regexes = []
    for p in files:
        if p.endswith("RegexConfig.txt"):
            for n, line in enumerate((ROOT / p).read_text(encoding="utf-8-sig").splitlines(), 1):
                if not line.strip() or line.lstrip().startswith("#") or "=" not in line:
                    continue
                key, pattern = line.split("=", 1)
                regexes.append({"name": key.strip(), "pattern": pattern.strip(), "path": p, "line": n, "source_url": link(p,n)})

    categories = []
    category_path = "iped-app/resources/config/conf/CategoriesConfig.json"
    category_text = (ROOT / category_path).read_text(encoding="utf-8-sig")
    # JSON includes comments; use a string-aware lexer to remove only comments.
    category_clean = re.sub(r'"(?:[^"\\]|\\.)*"|//[^\n]*|/\*.*?\*/', lambda m: m[0] if m[0].startswith('"') else "", category_text, flags=re.S)
    def walk_categories(obj, parents):
        if isinstance(obj, list):
            for entry in obj:
                walk_categories(entry, parents)
        elif isinstance(obj, dict):
            name = obj.get("name")
            trail = parents + ([name] if name else [])
            if name:
                encoded = json.dumps(name, ensure_ascii=False)
                match = re.search(r'"name"\s*:\s*' + re.escape(encoded), category_text)
                n = lineat(category_text,match.start()) if match else 1
                categories.append({"name": name, "hierarchy": trail, "mimes": obj.get("mimes", []), "path": category_path, "line": n, "source_url": link(category_path,n)})
            walk_categories(obj.get("categories", []), trail)
    walk_categories(json.loads(category_clean), [])

    mime_records = []
    for c in grouped["mime_expression"]:
        if c["scope"] == "main": mime_records.append({**c, "resolved_value": resolve(c["expression"],c["path"],c["owner"]), "evidence_kind": "MediaType-constructor"})
    for r in registries:
        if r["kind"] == "mime_definition": mime_records.append({**r, "resolved_value": r["name"], "evidence_kind": "XML-definition"})
        for value in r.get("mimes", []): mime_records.append({**r, "resolved_value": value, "evidence_kind": "XML-parser-binding"})
    for r in categories:
        for value in r["mimes"]: mime_records.append({**r, "resolved_value": value, "evidence_kind": "category-binding"})
    mime_literals = [r for r in grouped["mime_literal"] if r["scope"] == "main"]
    # Maven dependencies are declarations, not the resolved runtime dependency graph.
    dependencies = []
    ns = {"m": "http://maven.apache.org/POM/4.0.0"}
    for p in files:
        if not p.endswith("pom.xml"): continue
        text = (ROOT/p).read_text(encoding="utf-8-sig")
        tree = ET.fromstring(strip_xml_comments(text))
        for element in tree.findall(".//m:dependency", ns):
            artifact = element.findtext("m:artifactId", namespaces=ns)
            group = element.findtext("m:groupId", namespaces=ns)
            match = re.search(r"<artifactId>\s*" + re.escape(artifact) + r"\s*</artifactId>", text)
            n = lineat(text,match.start()) if match else 1
            dependencies.append({"group_id":group,"artifact_id":artifact,"version_expression":element.findtext("m:version", namespaces=ns),"scope":element.findtext("m:scope", default="compile",namespaces=ns),"optional":element.findtext("m:optional",namespaces=ns),"path":p,"line":n,"source_url":link(p,n)})

    properties = collections.defaultdict(lambda: {"declarations":[], "callsites":[]})
    for f in grouped["field"]:
        if f["scope"]=="main" and f["owner"] in ("iped.properties.BasicProps","iped.properties.ExtraProperties","iped.properties.MediaTypes"):
            key = f["resolved_value"] if f["resolved_value"] is not None else f["owner"] + "." + f["name"]
            properties[key]["declarations"].append(f)
    for c in metadata:
        if c["name"] in ("set","add","remove","setExtraAttribute"):
            key = c["resolved_key"] if c["resolved_key"] is not None else "expression:" + str(c["key_expression"])
            properties[key]["callsites"].append(c)
    property_rows = [{"key_or_expression":key,**value} for key,value in sorted(properties.items())]

    sources = [{**r, "sha256": hashlib.sha256((ROOT / r["path"]).read_bytes()).hexdigest()} for r in grouped["source"]]
    fingerprints = {p: hashlib.sha256((ROOT / p).read_bytes()).hexdigest() for p in files}
    stats = {"tracked_files": len(files), "java_sources": len(sources), "java_main_sources": sum(r["scope"] == "main" for r in sources), "java_test_sources": sum(r["scope"] == "test" for r in sources), "main_types": sum(r["scope"] == "main" for r in grouped["type"]), "main_named_types": sum(r["scope"] == "main" and not r["name"].startswith("<anonymous@") for r in grouped["type"]), "main_fields": sum(r["scope"] == "main" for r in grouped["field"]), "enum_constants": sum(r["scope"] == "main" and r["enum_constant"] for r in grouped["field"]), "parser_implementations_or_registrations": len(parser_types), "metadata_callsites": len(metadata), "dynamic_field_callsites": len(dynamic), "structural_reference_candidates":len(edges), "mime_constructor_and_config_occurrences":len(mime_records), "property_keys_or_expressions":len(property_rows), "config_occurrences": len(registries), "test_files_and_fixtures": len(tests), "scripts": len(scripts), "regex_config_entries": len(regexes), "categories": len(categories), "syntax_errors": 0}
    generator_hashes={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in (Path(__file__),Path(__file__).with_name("JavaInventory.java"))}
    manifest = {"repository": "https://github.com/sepinf-inc/IPED", "commit": COMMIT, "version": "4.4.0-SNAPSHOT", "method": "JDK compiler tree API parse only; no symbol attribution/runtime execution", "generator_sha256":generator_hashes,"stats": stats, "tracked_sha256": fingerprints}
    dump("manifesto",manifest)
    for name, values in [("fontes",sources),("tipos",grouped["type"]),("campos",grouped["field"]),("metodos",grouped["method"]),("chamadas",grouped["call"]),("parsers",parser_types),("metadados",metadata),("campos-dinamicos",dynamic),("registros-config",registries),("testes",tests),("scripts",scripts),("regex",regexes),("categorias",categories),("relacoes-estruturais",edges),("tipos-nao-resolvidos",unresolved_types),("tipos-mime",mime_records),("literais-formato-mime",mime_literals),("dependencias",dependencies),("propriedades",property_rows)]:
        dump(name,values)
    csvout("campos",grouped["field"],["owner","name","java_type","outer_java_type","shape","modifiers","initializer","resolved_value","enum_constant","scope","family","path","line","source_url"])
    csvout("metadados",metadata,["owner","method","select","key_expression","resolved_key","resolved_value","arguments","classification","family","path","line","source_url"])
    csvout("parsers",parser_types,["qualified_name","extends","implements","has_parse_method","static_supported_type_candidates","unresolved_supported_expressions","supported_returns","output_mime_writes","embedded_emit_sites","registrations","path","line","source_url"])
    csvout("relacoes-estruturais",edges,["from","role","to","java_expression","token","family","path","line","source_url","target_source_url"])

    # Per-family reference, including ALL declared fields and ALL method signatures in JSON.
    type_groups = collections.defaultdict(list)
    for t in grouped["type"]:
        if t["scope"] == "main":
            type_groups[t["family"]].append(t)
    md = ["# Índice do inventário gerado", "", f"Snapshot `{COMMIT}`. Extração de sintaxe Java sem resolução de dependências. Não equivale a teste de execução nem a schema inferido.", "", "Cada família contém todos os tipos e campos declarados; interfaces, classes internas e enums estão incluídos. Métodos completos estão em [metodos.json](../dados/metodos.json). Mapas UFED, metadados dinâmicos e classes de bibliotecas externas exigem as análises manuais.", "", "| Família | Tipos | Campos |", "|---|---:|---:|"]
    by_owner_meta=collections.defaultdict(list)
    by_owner_dyn=collections.defaultdict(list)
    by_owner_method=collections.defaultdict(list)
    by_owner_returns=collections.defaultdict(list)
    for r in metadata: by_owner_meta[r["owner"]].append(r)
    for r in dynamic: by_owner_dyn[r["owner"]].append(r)
    for r in grouped["method"]: by_owner_method[r["owner"]].append(r)
    for r in grouped["supported_return"]: by_owner_returns[r["owner"]].append(r)
    for fam, entries in sorted(type_groups.items()):
        count_fields=sum(len(fields[t["qualified_name"]]) for t in entries)
        md.append(f"| [{fam}]({fam}.md) | {len(entries)} | {count_fields} |")
        page=[f"# {fam}: tipos, campos e pontos de projeção", "", f"Gerado do commit `{COMMIT}`. Campos são declarações Java, inclusive estado auxiliar; **não são automaticamente propriedades da ontologia**. `array`, `map` e `collection` descrevem forma Java, sem mínimo/máximo OWL. As chamadas de metadados são candidatas sintáticas; confirmar receptor e caminho executado no código.", ""]
        for t in sorted(entries,key=lambda x:x["qualified_name"]):
            owner=t["qualified_name"]
            inherits=t["extends"] or ", ".join(t["extends_interfaces"]) or "—"
            page += [f"## {owner}","",f"{code(t['type_kind'])} · {cite(t,'declaração')} · herda {code(inherits)} · implementa {code(', '.join(t['implements']) or '—')}", ""]
            if fields[owner]:
                page += ["| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |", "|---|---|---|---|---|"]
                for f in fields[owner]:
                    val=f["initializer"] or "—"
                    if f["resolved_value"] is not None: val += " ⇒ " + f["resolved_value"]
                    if len(val)>600: val=val[:600]+" … [completo em campos.json]"
                    page.append(f"| {code(f['name'])}{' (enum)' if f['enum_constant'] else ''}{' (static)' if f['is_static'] else ''} | {code(f['java_type'])} | {f['shape']} | {code(val)} | {cite(f)} |")
                page.append("")
            else: page += ["Sem campos declarados neste tipo; verificar herança e métodos.", ""]
            access=[m for m in by_owner_method[owner] if m["name"].startswith(("get","is","has")) and not m["parameters"]]
            if access:
                page += ["Getters sem parâmetros (incluem propriedades computadas): " + "; ".join(f"[{cell(m['name'])}()]({m['source_url']}) → {code(m['return_type'])}" for m in access) + ".", ""]
            if by_owner_returns[owner]:
                page += ["`getSupportedTypes` retorna: " + "; ".join(code(r["expression"]) + " " + cite(r) for r in by_owner_returns[owner]) + ". A expressão pode depender de configuração; não é uma lista avaliada.", ""]
            if by_owner_dyn[owner]:
                page += ["### Acessos a campos dinâmicos", "", "| Método Java | Acesso | Campo literal/expressão | Código |", "|---|---|---|---|"]
                for c in by_owner_dyn[owner]: page.append(f"| {code(c['method'])} | {code(c['select'])} | {code(c['resolved_key'] if c['resolved_key'] is not None else c['key_expression'])} | {cite(c)} |")
                page.append("")
            if by_owner_meta[owner]:
                page += ["### Chamadas candidatas de projeção e ligação", "", "| Método Java | Operação | Chave/primeiro argumento | Demais argumentos | Código |", "|---|---|---|---|---|"]
                for c in by_owner_meta[owner]:
                    rest=", ".join(c["arguments"][1:])
                    if len(rest)>450: rest=rest[:450]+" … [completo em metadados.json]"
                    page.append(f"| {code(c['method'])} | {code(c['select'])} | {code(c['resolved_key'] if c['resolved_key'] is not None else c['key_expression'])} | {code(rest or '—')} | {cite(c)} |")
                page.append("")
        fam_tests=[r for r in tests if r["family"]==fam]
        if fam_tests:
            page += ["## Testes e fixtures da família", "", "Fixtures são listadas por caminho; não foram executadas nesta catalogação.", ""]
            page += [f"- [{cell(r['path'])}]({r['source_url']})" for r in fam_tests]
        (GEN/(fam+".md")).write_text("\n".join(page)+"\n")
    md += ["", "## Cobertura observável", ""] + [f"- `{k}`: {v}." for k,v in stats.items()]
    (GEN/"README.md").write_text("\n".join(md)+"\n")

    regmd=["# Registro de parsers, tarefas e extensões", "", "Somente elementos ativos dos XML (comentários excluídos). Ocorrências repetidas preservam perfis e configurações diferentes. Registro não garante habilitação efetiva de cada recurso: parâmetros e configuração de execução ainda se aplicam. Tipos estáticos são expansão conservadora de constantes/coleções; condições de execução e expressões dinâmicas permanecem no código e no JSON.", "", "## Implementações Java com getSupportedTypes ou registro", "", "| Classe | Herança | Tipos estáticos candidatos / retorno bruto | XML ativos | Código |", "|---|---|---|---|---|"]
    for p in parser_types:
        regmd.append(f"| {code(p['qualified_name'])} | {code(p['extends'] or '—')} | {code(', '.join(p['static_supported_type_candidates']) or 'não resolvido')} / {code('; '.join(compact(r['expression']) for r in p['supported_returns']) or 'herdado/configurado')} | {'; '.join(cite(r,r['path'].split('/config/')[-1]) for r in p['registrations']) or 'nenhum registro XML direto'} | {cite(p)} |")
    regmd += ["", "## Escritas MIME e emissões na classe do parser", "", "Chamadas em helpers/handlers e produtores dinâmicos estão também nos capítulos por domínio e no inventário de projeções. As escritas abaixo não são automaticamente saídas: podem configurar parser auxiliar ou metadado da entrada.", "", "| Parser | Escrita de MIME (expressão/valor) | Código |", "|---|---|---|"]
    for p in parser_types:
        for r in p["output_mime_writes"]:
            value=r["resolved_value"] if r["resolved_value"] is not None else ", ".join(r["arguments"][1:])
            regmd.append(f"| {code(p['qualified_name'])} | {code(value)} | {cite(r)} |")
    for kind,title in [("parser","Configurações de parser, inclusive bibliotecas"),("external_parser","Parsers por comando externo"),("task","Ordem das tarefas por arquivo"),("service","Provedores de serviços"),("mime_definition","Definições MIME XML")]:
        regmd += ["",f"## {title}","","| Nome | Configuração / tipos / parâmetros | Código |","|---|---|---|"]
        for r in registries:
            if r["kind"]!=kind: continue
            details={k:v for k,v in r.items() if k not in ("kind","name","path","line","source_url") and v}
            regmd.append(f"| {code(r['name'])} | {code(json.dumps(details,ensure_ascii=False))} | {cite(r,r['path'].split('/config/')[-1])} |")
    (GEN/"registros.md").write_text("\n".join(regmd)+"\n")
    extmd=["# Scripts, detecções e categorias", "", "Este inventário inclui extensões fora da árvore Java. Categorias da interface não definem classes OWL; regexes definem detectores, sem provar titularidade/uso de uma entidade.", "", "## Scripts distribuídos", ""]
    for s in scripts:
        extmd += [f"### {s['path']}", "", cite(s,"arquivo"), "", "Funções: "+", ".join(cite(f,f["name"]) for f in s["functions"])+".", ""]
        for c in s["data_calls"]: extmd.append("- "+code(c["expression"])+" "+cite(c))
        extmd.append("")
    extmd += ["## Entradas ativas de RegexConfig", "", "Expressões completas em [regex.json](../dados/regex.json). Inclui opções globais e definições de padrões, identificadas pelo nome bruto antes de `=`.", "", "| Nome/configuração bruta | Código |", "|---|---|"]
    extmd += [f"| {code(r['name'])} | {cite(r)} |" for r in regexes]
    extmd += ["", "## Categorias e tipos MIME associados", "", "| Hierarquia da categoria | Tipos MIME/prefixos | Código |", "|---|---|---|"]
    extmd += [f"| {cell(' / '.join(r['hierarchy']))} | {code(', '.join(r['mimes']) or 'sem MIME direto')} | {cite(r)} |" for r in categories]
    (GEN/"extensoes.md").write_text("\n".join(extmd)+"\n")
    propmd=["# Dicionário de propriedades e pontos de escrita", "", "Agrupa constantes públicas do núcleo e chamadas sintáticas de set/add/remove/setExtraAttribute. Expressões não resolvidas permanecem com prefixo `expression:`. `set` e `add` indicam operação no código, não cardinalidade universal. Chaves dinâmicas e de bibliotecas externas não podem ser fechadas por esta análise.", ""]
    for prop in property_rows:
        propmd += ["## " + code(prop["key_or_expression"]), ""]
        propmd += ["- Declaração "+code(f["owner"]+"."+f["name"])+" "+cite(f) for f in prop["declarations"]]
        propmd += ["- "+code(c["owner"]+"::"+c["method"])+" · "+code(c["select"])+" · "+code(", ".join(c["arguments"][1:])[:450])+" "+cite(c) for c in prop["callsites"]]
        propmd.append("")
    (GEN/"propriedades.md").write_text("\n".join(propmd)+"\n")
    mimemd=["# Tipos MIME: construções e associações", "", "Agrupa ocorrências em construtores MediaType, XML e categorias. Não infere entrada/saída a partir de um literal: confirmar getSupportedTypes, detecção e escrita em Content-Type. Expressões dinâmicas ficam preservadas. Literais apenas parecidos com MIME estão separados em [literais-formato-mime.json](../dados/literais-formato-mime.json), pois podem ser caminhos de arquivos.", "", "| Tipo ou expressão | Evidência | Código |", "|---|---|---|"]
    mimemd += [f"| {code(r.get('resolved_value') or r.get('expression'))} | {r['evidence_kind']} | {cite(r)} |" for r in sorted(mime_records,key=lambda r:str(r.get('resolved_value') or r.get('expression')))]
    (GEN/"tipos-mime.md").write_text("\n".join(mimemd)+"\n")
    validate()
    print(json.dumps(stats,ensure_ascii=False,indent=2))


def validate():
    manifest=json.loads((DATA/"manifesto.json").read_text())
    if git("rev-parse","HEAD") != manifest["commit"]:
        raise SystemExit("Commit mismatch")
    for name,expected in manifest["generator_sha256"].items():
        if hashlib.sha256(Path(__file__).with_name(name).read_bytes()).hexdigest()!=expected:
            raise SystemExit("Generator changed; rebuild the inventory: "+name)
    current=sorted(git("ls-files").splitlines())
    if current != sorted(manifest["tracked_sha256"]):
        raise SystemExit("Tracked file set differs from manifest")
    for p,expected in manifest["tracked_sha256"].items():
        if hashlib.sha256((ROOT/p).read_bytes()).hexdigest()!=expected:
            raise SystemExit("Source fingerprint differs: "+p)
    lines = {}
    def check_records(value):
        if isinstance(value,list):
            for child in value: check_records(child)
        elif isinstance(value,dict):
            if {"path","line","source_url"} <= value.keys():
                path=ROOT/value["path"]
                if not path.is_file(): raise SystemExit("Missing source "+str(path))
                if value["path"] not in lines: lines[value["path"]]=len(path.read_bytes().splitlines())
                if value["line"] is not None and not 1<=value["line"]<=max(lines[value["path"]],1): raise SystemExit("Invalid line "+str(value))
                if value["source_url"]!=link(value["path"],value["line"]): raise SystemExit("Invalid permalink "+str(value))
            for child in value.values(): check_records(child)
    for path in DATA.glob("*.json"):
        if path.name != "manifesto.json": check_records(json.loads(path.read_text()))
    sources=json.loads((DATA/"fontes.json").read_text())
    expected_java={p for p in current if p.endswith(".java")}
    if {r["path"] for r in sources} != expected_java or len(sources)!=len(expected_java):
        raise SystemExit("Java source coverage differs from tracked source set")
    all_types=json.loads((DATA/"tipos.json").read_text())
    if len({r["qualified_name"] for r in all_types})!=len(all_types):
        raise SystemExit("Type identity collision")
    all_fields=json.loads((DATA/"campos.json").read_text())
    observed={"java_sources":len(sources),"java_main_sources":sum(r["scope"]=="main" for r in sources),"java_test_sources":sum(r["scope"]=="test" for r in sources),"main_types":sum(r["scope"]=="main" for r in all_types),"main_fields":sum(r["scope"]=="main" for r in all_fields)}
    for name,count in observed.items():
        if count!=manifest["stats"][name]: raise SystemExit("Coverage count differs: "+name)
    # All declared members must have an owning type; Java fields are not regex guesses.
    types={r["qualified_name"] for r in all_types}
    for r in all_fields:
        if r["owner"] not in types: raise SystemExit("Field without owner: "+str(r))
    print("Snapshot fingerprints, record source paths/lines and ownership validated.")


if __name__=="__main__":
    main()
