"""Stage 3 extractors for Markdown, YAML and plain-text glossaries.

- essif-lab-framework: Docusaurus term files; front matter `glossaryText` (else `hoverText`).
- keri-wot-terms: one file per term; the paragraph under "## Definition".
- dtg-glossary-gdoc: plain-text export of the Google Doc; alternating term and definition lines.
- dtg-rahp-toolkit: `persona_type` values in method/vocabularies.yaml.
All by slice name, as for the other glossaries.
"""
import re

from extract_lib import SRC, blob_link, plain, repo_pin, shorten, slug, theme_for


def _row(source_id, term, definition, link, notes="", kind="def", section="", theme=""):
    return dict(term_id=f"{source_id}:{slug(term)}", source_id=source_id, term=term,
                definition=definition, link=link, notes=notes, kind=kind, section=section,
                req_count="", theme=theme)


def essif(source_id, row):
    repo, sha = repo_pin(row)
    rows, total = [], 0
    for f in sorted((SRC / "framework/docs/terms").glob("*.md")):
        text = f.read_text(encoding="utf-8")
        fm = re.match(r"---\n(.*?)\n---", text, re.S)
        if not fm:
            continue
        total += 1
        meta = dict(re.findall(r'^(\w+):\s*"?(.*?)"?\s*$', fm.group(1), re.M))
        if meta.get("termType") == "pattern":
            continue
        name = meta.get("term") or f.stem
        theme = theme_for([name, f.stem])
        if not theme:
            continue
        key = "glossaryText" if meta.get("glossaryText") else "hoverText"
        line = next(i for i, l in enumerate(text.splitlines(), 1) if l.startswith(key + ":"))
        rows.append(_row(source_id, name, shorten(plain(meta.get(key, ""))),
                         blob_link(repo, sha, f"docs/terms/{f.name}", line),
                         notes=f"Front matter `{key}`; status: {meta.get('status', 'not stated')}.",
                         section="Terms", theme=theme))
    return rows, total


def wot(source_id, row):
    repo, sha = repo_pin(row)
    rows, total = [], 0
    for f in sorted((SRC / "WOT-terms/docs/04_glossary").glob("*.md")):
        total += 1
        name = f.stem.replace("-", " ")
        theme = theme_for([f.stem])
        if not theme:
            continue
        lines = f.read_text(encoding="utf-8").splitlines()
        try:
            start = next(i for i, l in enumerate(lines) if l.strip().lower() == "## definition")
        except StopIteration:
            continue
        body = []
        for l in lines[start + 1:]:
            if l.startswith("## "):
                break
            if l.strip() and not l.strip().lower().startswith("source:"):
                body.append(l.strip())
        rows.append(_row(source_id, name, shorten(plain(" ".join(body))),
                         blob_link(repo, sha, f"docs/04_glossary/{f.name}", start + 2),
                         notes="Term name taken from the file name.", section="Definition", theme=theme))
    return rows, total


def gdoc(source_id, row):
    lines = (SRC / "dtg-glossary-gdoc/dtg-glossary.txt").read_text(encoding="utf-8-sig").splitlines()
    # Comments exported as [a], [b] ... at the end; drop markers and the comment block.
    end = next((i for i, l in enumerate(lines) if re.match(r"^\[[a-z]+\]", l)), len(lines))
    body = [re.sub(r"\[[a-z]+\]", "", l).strip() for l in lines[:end]]
    body = [l for l in body if l]
    start = next(i for i, l in enumerate(body) if l.startswith("2. This Google doc")) + 1
    rows, total, i = [], 0, start
    while i + 1 < len(body):
        term, definition = body[i], body[i + 1]
        if len(term) > 90 or term.endswith("."):
            i += 1
            continue
        total += 1
        names = [term] + re.findall(r"\(([^)]+)\)", term) + [re.sub(r"\s*\([^)]*\)", "", term)]
        theme = theme_for(names)
        if theme:
            rows.append(_row(source_id, re.sub(r"\s*\([^)]*\)", "", term), shorten(definition), row["link"],
                             notes=f"Entry heading in the document: \"{term}\". No anchors in the export; find by heading.",
                             section="Glossary", theme=theme))
        i += 2
    return rows, total


def rahp(source_id, row):
    repo, sha = repo_pin(row)
    path = "method/vocabularies.yaml"
    lines = (SRC / "dtgwg-rahp-tf" / path).read_text(encoding="utf-8").splitlines()
    rows, total = [], 0
    start = next(i for i, l in enumerate(lines) if l.startswith("persona_type:"))
    for i in range(start + 1, len(lines)):
        m = re.match(r'\s+- \{value: (\w+),\s*definition: "(.*)"\}', lines[i])
        if lines[i] and not lines[i].startswith(" "):
            break
        if m:
            total += 1
            value, definition = m.groups()
            theme = "acting-for" if "delegat" in definition else "entity-model"
            rows.append(_row(source_id, value, definition, blob_link(repo, sha, path, i + 1),
                             notes="A value of the controlled vocabulary persona_type.",
                             kind="field", section="persona_type", theme=theme))
    return rows, total
