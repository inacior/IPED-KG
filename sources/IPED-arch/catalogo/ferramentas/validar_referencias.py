#!/usr/bin/env python3
"""Validate documentation targets against the local pinned IPED source (offline)."""
import collections
import html
import re
import urllib.parse
from pathlib import Path

CAT = Path(__file__).resolve().parents[1]
ROOT = CAT.parent / "IPED"
PROJECT = CAT.parents[2]
COMMIT = "3bf1af4743ef6e8fda76894c6be5116219af3ae5"
documents = sorted(set(CAT.rglob("*.md")) | set(CAT.parent.glob("*.md")) | {PROJECT / "README.md"})
errors = []
line_counts = {}
pinned = set()
local_count = 0


def heading_ids(path):
    seen = collections.Counter()
    result = set()
    for title in re.findall(r"^#{1,6}\s+(.+)$", path.read_text(), re.M):
        title = re.sub(r"<[^>]+>", "", html.unescape(title)).strip().lower()
        slug = re.sub(r"[^\w\- ]", "", title).replace(" ", "-")
        suffix = "" if not seen[slug] else "-" + str(seen[slug])
        seen[slug] += 1
        result.add(slug + suffix)
    return result


def validate_target(document, target):
    global local_count
    target = target.strip().removeprefix("<").removesuffix(">")
    if urllib.parse.urlparse(target).scheme:
        return
    parsed = urllib.parse.urlparse(target)
    path = (document.parent / urllib.parse.unquote(parsed.path)).resolve() if parsed.path else document
    if not path.exists():
        errors.append(f"{document.relative_to(PROJECT)}: missing target {target}")
        return
    local_count += 1
    fragment = urllib.parse.unquote(parsed.fragment)
    if fragment and path.suffix == ".md" and fragment not in heading_ids(path):
        errors.append(f"{document.relative_to(PROJECT)}: missing heading {target}")


for document in documents:
    text = document.read_text()
    # Java arrays/regexes inside code spans are not Markdown reference links.
    text = re.sub(r"(?ms)^```[^\n]*\n.*?^```[^\n]*$", " ", text)
    text = re.sub(r"`+[^`]*`+", " ", text)
    definitions = {m[1].lower(): m[2] for m in re.finditer(r"^\[([^\]]+)\]:\s*(\S+)", text, re.M)}
    for match in re.finditer(r"\[[^\[\]\n]+\]\[([^\]]+)\]", text):
        if match[1].lower() not in definitions:
            errors.append(f"{document.relative_to(PROJECT)}: undefined reference {match[1]}")
    targets = [m[1] or m[2] for m in re.finditer(r"\]\((?:<([^>]+)>|([^\s)]+))\)", text)]
    for target in targets + list(definitions.values()):
        validate_target(document, target)
    for match in re.finditer(r"https://github\.com/sepinf-inc/IPED/blob/([^/]+)/([^\s)#]+)#L(\d+)(?:-L(\d+))?", text):
        commit, raw_path, start, end = match.groups()
        path = urllib.parse.unquote(raw_path)
        ref = (commit, path, int(start), int(end or start))
        pinned.add(ref)
        if commit != COMMIT:
            errors.append(f"{document.relative_to(PROJECT)}: unexpected source commit {commit}")
        source = ROOT / path
        if not source.is_file():
            errors.append(f"{document.relative_to(PROJECT)}: missing IPED source {path}")
            continue
        if path not in line_counts:
            line_counts[path] = len(source.read_bytes().splitlines())
        if not 1 <= ref[2] <= ref[3] <= line_counts[path]:
            errors.append(f"{document.relative_to(PROJECT)}: invalid source line {ref}")

if errors:
    raise SystemExit("\n".join(errors))
print(f"OK: {len(documents)} Markdown files; {local_count} local targets/headings; {len(pinned)} unique pinned file/line references; {len(line_counts)} IPED source files.")
