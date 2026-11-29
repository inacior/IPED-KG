"""Gera uma distribuição estática do OWL, com documentação e checksums."""
import argparse
from hashlib import sha256
from html import escape
from pathlib import Path
import re
from shutil import copyfile

from rdflib import Graph, Namespace, URIRef
from rdflib.compare import isomorphic
from rdflib.namespace import DCTERMS, OWL, RDF, RDFS

HERE = Path(__file__).resolve().parent
BASE = URIRef("https://raw.githubusercontent.com/inacior/IPED-KG/main/ontologia/iped.owl")
IPED = Namespace(str(BASE) + "#")
KINDS = [(OWL.Class, "Classes"), (OWL.ObjectProperty, "Relações"), (OWL.DatatypeProperty, "Atributos")]


def link(url, label):
    return f'<a href="{escape(str(url), quote=True)}">{escape(str(label))}</a>'


def title(graph, resource):
    return next((str(value) for value in graph.objects(resource, RDFS.label) if value.language == "pt"), str(resource))


def term_link(graph, node):
    name = str(node).rsplit("#", 1)[-1]
    return link("#" + name, title(graph, node)) if str(node).startswith(str(IPED)) else link(node, name)


def vocabulary_html(graph, version, *, front_only=False):
    sections = []
    for kind, heading in KINDS:
        terms = sorted(n for n in graph.subjects(RDF.type, kind) if str(n).startswith(str(IPED)))
        items = []
        for term in terms:
            name = str(term).rsplit("#", 1)[1]
            label = title(graph, term)
            definition = escape(str(graph.value(term, RDFS.comment) or ""))
            anchors = ", ".join(link(s, f"Origem {i}") for i, s in enumerate(sorted(graph.objects(term, IPED.sourceCode)), 1))
            details = []
            for predicate, text in (
                (RDFS.subClassOf, "Superclasse"), (RDFS.domain, "Domínio"), (RDFS.range, "Alcance"),
                (RDFS.subPropertyOf, "Superpropriedade"),
            ):
                iris = [n for n in graph.objects(term, predicate) if isinstance(n, URIRef)]
                if iris:
                    values = [term_link(graph, n) for n in sorted(iris)]
                    details.append(f'<dt>{text}</dt><dd>{", ".join(values)}</dd>')
            inverses = set(graph.objects(term, OWL.inverseOf)) | set(graph.subjects(OWL.inverseOf, term))
            if inverses:
                values = [term_link(graph, n) for n in sorted(inverses) if isinstance(n, URIRef)]
                details.append(f'<dt>Inversa</dt><dd>{", ".join(values)}</dd>')
            for head in graph.objects(term, OWL.propertyChainAxiom):
                steps = []
                for step in graph.items(head):
                    if isinstance(step, URIRef):
                        steps.append(term_link(graph, step))
                    else:
                        steps.append("inversa de " + term_link(graph, graph.value(step, OWL.inverseOf)))
                details.append(f'<dt>Cadeia de propriedades</dt><dd>{" → ".join(steps)}</dd>')
            if (term, RDF.type, OWL.TransitiveProperty) in graph:
                details.append("<dt>Característica</dt><dd>Transitiva</dd>")
            if kind == OWL.Class:
                for predicate, detail_heading in ((RDFS.domain, "Relações com este domínio"), (RDFS.range, "Relações com este alcance")):
                    relations = [n for n in graph.subjects(predicate, term) if (n, RDF.type, OWL.ObjectProperty) in graph]
                    if relations:
                        values = [term_link(graph, n) for n in sorted(relations)]
                        details.append(f'<dt>{detail_heading}</dt><dd>{", ".join(values)}</dd>')
            dl = f'<dl>{"".join(details)}</dl>' if details else ""
            items.append(f'<dt id="{escape(name)}">{escape(label)} <code>{escape(name)}</code></dt>'
                         f'<dd><p>{definition}</p>{dl}<p>{anchors}</p></dd>')
        sections.append(f'<h2 id="{heading}">{heading} ({len(terms)})</h2><dl>{"".join(items)}</dl>')
    version_path = f"versions/{escape(version)}/iped.owl"
    license_iri = graph.value(BASE, DCTERMS.license)
    creator = escape(str(graph.value(BASE, DCTERMS.creator)))
    license_name = "CC BY 4.0" if license_iri == URIRef("https://creativecommons.org/licenses/by/4.0/") else "Termos da licença"
    license_text = (
        "Ontologia e catálogo sob " + link(license_iri, license_name) + "."
        if license_iri else "Esta distribuição não declara uma licença de reutilização."
    )
    if front_only:
        repo = "https://github.com/inacior/IPED-KG"
        tag = f"kg-v{version}"
        raw = f"https://raw.githubusercontent.com/inacior/IPED-KG/{tag}/ontologia"
        document_heading = "IPED-KG"
        downloads = (
            f'<a href="{raw}/iped.owl">OWL (RDF/XML)</a> · <a href="{raw}/iped.ttl">Turtle</a> · '
            f'<a href="{raw}/perfil-exportacao.shacl.ttl">SHACL</a> · '
            f'<a href="{repo}/tree/{tag}/sources/IPED-arch/catalogo">Catálogo técnico</a> · '
            f'<a href="{repo}/tree/{tag}/exemplos">Exemplos</a> · '
            f'<a href="{repo}/releases/tag/{tag}">Versão no GitHub</a>'
        )
        search_ui = """<label for="busca">Buscar no vocabulário</label>
<input type="search" id="busca" placeholder="Ex.: mensagem, WhatsApp ou anexo">
<p id="resultado" aria-live="polite"></p>
<nav aria-label="Seções do vocabulário">
<a href="#Classes">Classes</a> · <a href="#Relações">Relações</a> · <a href="#Atributos">Atributos</a>
</nav>"""
        search_script = r"""<script>
const busca = document.getElementById('busca');
const normalize = value => value.normalize('NFD').replace(/\p{Diacritic}/gu, '').toLowerCase();
const termos = [...document.querySelectorAll('main > dl > dt')].map(term => {
  const detail = term.nextElementSibling;
  return {term, detail, text: normalize(term.textContent + ' ' + detail.firstElementChild.textContent)};
});
busca.addEventListener('input', () => {
  const query = normalize(busca.value.trim());
  let matches = 0;
  for (const {term, detail, text} of termos) {
    const found = text.includes(query);
    term.hidden = detail.hidden = !found;
    if (found) matches++;
  }
  document.getElementById('resultado').textContent = query ? matches + ' termos encontrados' : '';
});
</script>"""
    else:
        document_heading = title(graph, BASE)
        downloads = (
            f'<a href="iped.owl">RDF/XML</a> · <a href="iped.ttl">Turtle</a> · '
            f'<a href="{version_path}">Arquivo da versão</a> · '
            '<a href="perfil-exportacao.shacl.ttl">Perfil SHACL</a> · '
            '<a href="CITATION.cff">Citação</a> · <a href="SHA256SUMS">Checksums</a>'
        )
        search_ui = search_script = ""
    return f"""<!doctype html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(document_heading)} | Ontologia de perícia digital</title>
<style>
body{{font:1rem/1.55 system-ui,sans-serif;color:#1c3347;max-width:58rem;margin:2rem auto;padding:0 1rem}}
header{{margin-bottom:1.5rem;padding:1.4rem;background:#eef5fa;border:1px solid #d6e4ee;border-radius:.65rem}}
h1{{margin:0;font-size:2.2rem;line-height:1.15}} a{{color:#064f86}} h2{{border-top:1px solid #d6e4ee;padding-top:1rem}}
label{{display:block;font-weight:bold}} input{{font:inherit;margin-top:.35rem;padding:.5rem;width:min(29rem,100%);box-sizing:border-box}}
#resultado{{margin:.25rem 0;min-height:1.55rem}} nav{{margin:.5rem 0}}
dt{{font-weight:bold;margin-top:1rem}} dd{{margin-left:1.25rem}} code{{overflow-wrap:anywhere}} dd dl dt{{margin:0}}
dd dl dd{{margin-bottom:.25rem}} dt:target{{background:#fff4c7}} [hidden]{{display:none!important}}
</style>
</head><body><main>
<header>
<h1>{escape(document_heading)}</h1>
<p>Ontologia de artefatos para perícia digital baseada no código do IPED. Versão {escape(version)}.</p>
<p>{downloads}</p>
<p>Autoria de {creator}. {license_text}</p>
<p>IRI do esquema: <code>{BASE}</code>.</p>
</header>
{search_ui}
{"".join(sections)}
</main>{search_script}</body></html>"""



def build(output, previous_owl=(), *, front_only=False):
    graph = Graph().parse(HERE / "iped.owl", format="xml")
    version = str(graph.value(BASE, OWL.versionInfo))
    if not re.fullmatch(r"\d+\.\d+\.\d+", version):
        raise SystemExit("owl:versionInfo incompatível com o nome da distribuição.")
    version_iri = str(graph.value(BASE, OWL.versionIRI))
    expected = f"https://raw.githubusercontent.com/inacior/IPED-KG/kg-v{version}/ontologia/iped.owl"
    if version_iri != expected:
        raise SystemExit(f"IRI de versão esperada: {expected}")
    if not graph.value(BASE, DCTERMS.creator):
        raise SystemExit("Falta autoria na distribuição.")
    if output.exists() and (not output.is_dir() or any(output.iterdir())):
        raise SystemExit("Use uma pasta de saída vazia para empacotar a distribuição.")

    if front_only:
        output.mkdir(parents=True, exist_ok=True)
        (output / "index.html").write_text(
            vocabulary_html(graph, version, front_only=True), encoding="utf-8"
        )
        return

    site = output / "ontologia"
    immutable = site / "versions" / version
    immutable.mkdir(parents=True)
    copyfile(HERE / "iped.owl", site / "iped.owl")
    copyfile(HERE / "iped.owl", immutable / "iped.owl")
    for previous in previous_owl:
        archived = Graph().parse(previous, format="xml")
        archived_ontology = archived.value(predicate=RDF.type, object=OWL.Ontology, any=False)
        prior = str(archived.value(archived_ontology, OWL.versionInfo))
        archived_iri = archived.value(archived_ontology, OWL.versionIRI)
        if (not re.fullmatch(r"\d+\.\d+\.\d+", prior)
                or tuple(map(int, prior.split("."))) >= tuple(map(int, version.split(".")))
                or not isinstance(archived_iri, URIRef)):
            raise SystemExit(f"Versão histórica inválida: {previous}")
        destination = site / "versions" / prior / "iped.owl"
        destination.parent.mkdir()
        copyfile(previous, destination)
    graph.serialize(destination=site / "iped.ttl", format="turtle")
    if not isomorphic(graph, Graph().parse(site / "iped.ttl", format="turtle")):
        raise SystemExit("A conversão para Turtle não preservou o grafo.")
    for asset in ["perfil-exportacao.shacl.ttl", "CITATION.cff"]:
        copyfile(HERE / asset, site / asset)
    (site / "index.html").write_text(vocabulary_html(graph, version), encoding="utf-8")
    (output / "index.html").write_text(
        '<!doctype html><html lang="pt-BR"><meta charset="utf-8"><title>Ontologia de artefatos do IPED</title>'
        '<h1>Ontologia de artefatos do IPED</h1><p><a href="ontologia/">Consultar vocabulário</a></p></html>',
        encoding="utf-8",
    )
    (output / ".nojekyll").touch()
    files = sorted(p for p in site.rglob("*") if p.is_file())
    (site / "SHA256SUMS").write_text(
        "".join(f"{sha256(p.read_bytes()).hexdigest()}  {p.relative_to(site).as_posix()}\n" for p in files),
        encoding="utf-8",
    )
    print(f"Distribuição {version} gerada em {output.resolve()}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--previous-owl", action="append", type=Path, default=[])
    parser.add_argument("--front-only", action="store_true")
    args = parser.parse_args()
    if args.front_only and args.previous_owl:
        parser.error("--front-only gera apenas a interface da versão atual")
    build(args.output, args.previous_owl, front_only=args.front_only)
