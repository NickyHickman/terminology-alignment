"""Stage 3 extractor for ReSpec (W3C) sources: <dt><dfn>term</dfn></dt><dd>definition</dd>.

Keeps terms whose name is in the slice (by name only: the W3C sources are reference sources).
Links go to the dated Recommendation with the dfn's fragment.
"""
import html
import re

from extract_lib import SRC, plain, shorten, slug, theme_for

FILES = {"w3c-did-1.0": "w3c/did-1.0.html", "w3c-vcdm-2.0": "w3c/vc-data-model-2.0.html",
         "w3c-cid-1.0": "w3c/cid-1.0.html"}
DT = re.compile(r"<dt[^>]*>\s*<dfn([^>]*)>(.*?)</dfn>.*?</dt>\s*<dd[^>]*>(.*?)</dd>", re.S)


def extract(source_id, source_row):
    text = (SRC / FILES[source_id]).read_text(encoding="utf-8")
    rows, seen, total = [], set(), 0
    for m in DT.finditer(text):
        total += 1
        attrs, name, dd = m.group(1), plain(html.unescape(m.group(2))), m.group(3)
        theme = theme_for([name])
        if not theme:
            continue
        fid = re.search(r'id="([^"]+)"', attrs)
        definition = shorten(plain(html.unescape(dd)))
        # Data-model properties (code-formatted names) are fields, terms in prose are defs.
        kind = "field" if ("<code" in m.group(2) or definition.startswith(f"The {name} property")) else "def"
        tid = f"{source_id}:{slug(name)}" + ("-property" if kind == "field" else "")
        if tid in seen:
            continue
        seen.add(tid)
        section = "Terminology" if kind == "def" else "Data model property"
        rows.append(dict(term_id=tid, source_id=source_id, term=name, definition=definition,
                         link=source_row["link"] + ("#" + fid.group(1) if fid else ""),
                         notes="", kind=kind, section=section, req_count="", theme=theme))
    return rows, total
