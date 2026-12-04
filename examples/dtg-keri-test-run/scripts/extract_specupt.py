"""Stage 3 extractor for Spec-Up-T sources.

Reads specs.json for the terms directory and the markdown files, takes each
[[def: ...]] (and records each [[tref: ...]] as an import), and keeps the slice
terms (by name for every source; by name or definition words for DTG sources).
For DTG sources it adds one-hop neighbours (terms that a slice definition refs)
and counts requirement sentences in normative sections that use the term.
"""
import json
import re

from extract_lib import (SLICE_CONTENT, SRC, blob_link, count_term, normative_sentences,
                         plain, repo_pin, shorten, slug, theme_for)

DEF = re.compile(r"\[\[(def|tref):\s*([^\]]+)\]\]")


def parse_term_file(text):
    """Return (kind, names, external, paragraphs, line_no) or None."""
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    lines = text.splitlines()
    for i, line in enumerate(lines):
        m = DEF.search(line)
        if not m:
            continue
        kind, args = m.group(1), [a.strip() for a in m.group(2).split(",")]
        external = None
        if kind == "tref":
            external, names = args[0], args[1:]
        else:
            names = args
        paras, cur = [], []
        for nxt in lines[i + 1:]:
            s = nxt.strip()
            if s.startswith("~"):
                # Some files wrap one paragraph over several "~" lines: join a line to the
                # previous one when the previous one does not end a sentence.
                if cur and not re.search(r"[.:!?)\]]\s*$", cur[-1]):
                    cur.append(s.lstrip("~").strip())
                    continue
                if cur:
                    paras.append(" ".join(cur))
                cur = [s.lstrip("~").strip()]
            elif not s:
                if cur:
                    paras.append(" ".join(cur))
                    cur = []
            elif cur:
                cur.append(s)
            elif DEF.search(s):
                break
        if cur:
            paras.append(" ".join(cur))
        paras = [p for p in paras if p]
        return kind, [n for n in names if n], external, paras, i + 1
    return None


def is_plural_of(n, m):
    n, m = slug(n), slug(m)
    return n in (m + "s", m + "es") or (m.endswith("y") and n == m[:-1] + "ies")


def preferred_name(names):
    """The source's first name, unless it is an abbreviation; then its longest full form.
    Plural forms are never chosen."""
    singular = [n for n in names if not any(is_plural_of(n, m) for m in names if m != n)] or names
    first = singular[0]
    spaced = [n for n in singular if " " in n and slug(n) == slug(first)]
    if "-" in first and spaced:
        first = spaced[0]
    if first.replace("-", "").isupper() or (len(first) <= 5 and any(c.isupper() for c in first[1:])):
        return max(singular, key=len)
    return first


def spec_config(repo_dir):
    cfg = json.loads((repo_dir / "specs.json").read_text())["specs"][0]
    spec_dir = cfg.get("spec_directory", "./spec").strip("./") or "spec"
    terms_dir = f"{spec_dir}/{cfg.get('spec_terms_directory', 'terms-definitions')}"
    mds = [f"{spec_dir}/{p}" for p in cfg.get("markdown_paths", [])]
    return terms_dir, mds


def extract(source_id, source_row, dtg):
    repo, sha = repo_pin(source_row)
    repo_dir = SRC / repo.split("/")[1]
    terms_dir, mds = spec_config(repo_dir)
    parsed = {}
    for f in sorted((repo_dir / terms_dir).glob("*.md")):
        p = parse_term_file(f.read_text(encoding="utf-8"))
        if p:
            parsed[f] = p
    by_alias = {}
    for f, (kind, names, ext, paras, ln) in parsed.items():
        for n in names:
            by_alias.setdefault(slug(n), f)

    # Requirement sentences of this specification (DTG only).
    sentences = []
    if dtg:
        for md in mds:
            path = repo_dir / md
            if path.exists() and "terms-and-definitions" not in md:
                sentences += normative_sentences(path.read_text(encoding="utf-8"))

    rows, chosen, neighbours = [], {}, set()
    for f, (kind, names, ext, paras, ln) in parsed.items():
        full = " ".join(paras)
        theme = theme_for(names)
        if not theme and dtg and kind == "def" and SLICE_CONTENT.search(plain(full)):
            theme = "acting-for"
        if theme:
            chosen[f] = theme
            if dtg:
                for ref in re.findall(r"\[\[ref:\s*([^\]]+)\]\]", full):
                    t = by_alias.get(slug(ref))
                    if t and t not in chosen:
                        neighbours.add(t)
    for f in neighbours:
        chosen.setdefault(f, "neighbour")

    for f, theme in chosen.items():
        kind, names, ext, paras, ln = parsed[f]
        rel = f.relative_to(repo_dir).as_posix()
        notes = []
        if kind == "tref":
            definition = ""
            notes.append(f"Imported with tref from external spec '{ext}'; no local definition.")
        elif not paras:
            definition = ""
            notes.append("Term file has a def line but no definition text.")
        else:
            first = plain(paras[0])
            # A very short first paragraph is often a different sense or a stub ("See: ..."):
            # quote the second paragraph with it, marked by a pilcrow.
            if len(first) < 120 and len(paras) > 1:
                first = first + " ¶ " + plain(paras[1])
            definition = shorten(first)
            if theme == "acting-for" and not SLICE_CONTENT.search(first) and not theme_for(names):
                later = next((plain(p) for p in paras[1:] if SLICE_CONTENT.search(plain(p))), None)
                if later:
                    definition = shorten(first + " […] " + later)
            if len(paras) > 1:
                notes.append(f"{len(paras)} paragraphs in the source; first quoted.")
        # The full form is used as the term; abbreviations and plurals are kept as aliases.
        term = preferred_name(names)
        others = [n for n in names if n != term and not is_plural_of(n, term)]
        if others:
            notes.append("Aliases: " + "; ".join(others))
        rows.append(dict(
            term_id=f"{source_id}:{slug(term)}",
            source_id=source_id, term=term, definition=definition,
            link=blob_link(repo, sha, rel, ln), notes=" ".join(notes),
            kind=kind, section="Terms and definitions",
            req_count=str(count_term(sentences, names)) if dtg else "",
            theme=theme))
    return rows, len(parsed)
