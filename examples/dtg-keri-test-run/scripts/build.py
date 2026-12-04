#!/usr/bin/env python3
"""Stage 8 (local only): build the outputs from the four CSV files in data/.

  out/register.csv        one row per mapping, with the concept, the term and its source (wide view)
  out/alignment-map.html  one self-contained page: per concept, every source's quoted definition side by side
  out/skos.ttl            SKOS: DTG concepts, source terms, and the cross-scope relations as SKOS mapping properties

Order of the pipeline: extract_all.py -> crosswalk.py -> prioritise.py -> homes.py -> build.py.
No network access and no external dependencies.
"""
import csv
import html
import json
import pathlib
import re

WS = pathlib.Path(__file__).resolve().parent.parent
DATA, OUT = WS / "data", WS / "out"
BASE = "https://example.org/dtg-terminology-method-test/"  # placeholder namespace for this test run
SKOS_REL = {"Exact match": "skos:exactMatch", "Close match": "skos:closeMatch", "Broader": "skos:broadMatch",
            "Narrower": "skos:narrowMatch", "Related": "skos:relatedMatch"}
PRIORITY_ORDER = {"P1": 0, "P2": 1, "P3": 2, "": 3}


def read(name):
    with (DATA / name).open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def load():
    sources = {r["source_id"]: r for r in read("sources.csv")}
    terms = {r["term_id"]: r for r in read("terms.csv")}
    concepts = read("concepts.csv")
    mappings = read("mappings.csv")
    for m in mappings:
        sid = m["term_id"].split(":", 1)[0]
        assert sid in sources, m
        assert m["term_id"].endswith(":") or m["term_id"] in terms, m
        assert bool(m["alignment"]) != bool(m["relation"]), m
    return sources, terms, concepts, mappings


def build_register(sources, terms, concepts, mappings):
    cols = (["concept_id", "label", "cluster", "theme", "priority", "dtg_reference", "glossary_state",
             "term_status", "owner", "action", "impacts"]
            + ["term_id", "source_id", "scope", "role", "term", "kind", "definition", "link", "req_count"]
            + ["alignment", "relation", "difference", "confidence", "note", "checked_by"])
    cby = {c["concept_id"]: c for c in concepts}
    rows = []
    for m in mappings:
        c, sid = cby[m["concept_id"]], m["term_id"].split(":", 1)[0]
        t, s = terms.get(m["term_id"], {}), sources[sid]
        rows.append({**{k: c.get(k, "") for k in cols[:11]},
                     "term_id": m["term_id"], "source_id": sid, "scope": s["scope"], "role": s["role"],
                     "term": t.get("term", ""), "kind": t.get("kind", ""), "definition": t.get("definition", ""),
                     "link": t.get("link", s["link"]), "req_count": t.get("req_count", ""),
                     **{k: m[k] for k in ("alignment", "relation", "difference", "confidence", "note", "checked_by")}})
    rows.sort(key=lambda r: (PRIORITY_ORDER[r["priority"]], r["concept_id"]))
    with (OUT / "register.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        w.writerows(rows)
    return len(rows)


CSS = """
body{font-family:system-ui,-apple-system,"Segoe UI",sans-serif;margin:0;color:#1d1d1f;background:#fafafa;line-height:1.45}
header{background:#fff;border-bottom:1px solid #ddd;padding:1rem 1.5rem;position:sticky;top:0;z-index:2}
h1{font-size:1.3rem;margin:0 0 .3rem}
.sub{color:#555;font-size:.9rem;margin:0 0 .6rem}
.filters{display:flex;flex-wrap:wrap;gap:.8rem;align-items:end}
.filters label{font-size:.8rem;color:#444;display:flex;flex-direction:column;gap:.15rem}
select,input{font:inherit;font-size:.9rem;padding:.25rem .4rem;border:1px solid #bbb;border-radius:4px;background:#fff}
main{padding:1rem 1.5rem;max-width:1400px}
.concept{background:#fff;border:1px solid #ddd;border-radius:6px;margin:0 0 1.2rem;padding:.8rem 1rem}
.concept h2{font-size:1.1rem;margin:.1rem 0 .4rem}
.meta{font-size:.85rem;color:#444;display:flex;flex-wrap:wrap;gap:.3rem .9rem;margin-bottom:.4rem}
.pill{display:inline-block;border-radius:3px;padding:0 .35rem;font-size:.8rem;font-weight:600}
.P1{background:#fde2e1;color:#8a1c14}.P2{background:#fff1cc;color:#6b4b00}.P3{background:#e6eef7;color:#22466b}
.open{background:#f1e4fa;color:#5a2380}
.cnotes{font-size:.9rem;margin:.3rem 0 .6rem;color:#222}
.action{font-size:.88rem;background:#f4f7f4;border-left:3px solid #4d7f4d;padding:.3rem .6rem;margin:.3rem 0 .6rem}
table{border-collapse:collapse;width:100%;font-size:.86rem}
th,td{border-top:1px solid #e3e3e3;padding:.35rem .4rem;vertical-align:top;text-align:left}
th{font-size:.78rem;color:#555;font-weight:600;background:#f6f6f6}
td.def{max-width:38rem}
td.def blockquote{margin:0;padding-left:.5rem;border-left:3px solid #ccc;white-space:pre-wrap}
.lab{font-weight:600;white-space:nowrap}
.l-aligned{color:#1f6b2b}.l-same-word-different-meaning{color:#a3261b}.l-similar-different-words{color:#8a5a00}
.l-one-source-only{color:#555}.l-no-counterpart{color:#777}
.scope{font-size:.75rem;color:#666}
.small{font-size:.78rem;color:#666}
footer{font-size:.8rem;color:#666;padding:1rem 1.5rem 2rem}
.hidden{display:none}
"""

JS = """
const sel = id => document.getElementById(id);
function apply(){
  const th=sel('f-theme').value, pr=sel('f-priority').value, sc=sel('f-scope').value, so=sel('f-source').value,
        q=sel('f-text').value.toLowerCase();
  let shown=0;
  document.querySelectorAll('.concept').forEach(c=>{
    let ok=(!th||c.dataset.theme===th)&&(!pr||c.dataset.priority===pr);
    let any=0;
    c.querySelectorAll('tr.m').forEach(r=>{
      const v=(!sc||r.dataset.scope===sc)&&(!so||r.dataset.source===so);
      r.classList.toggle('hidden',!v); if(v) any++;
    });
    if((sc||so)&&!any) ok=false;
    if(q&&!c.textContent.toLowerCase().includes(q)) ok=false;
    c.classList.toggle('hidden',!ok); if(ok) shown++;
  });
  sel('count').textContent=shown+' concept(s) shown';
}
document.querySelectorAll('.filters select,.filters input').forEach(e=>e.addEventListener('input',apply));
apply();
"""


def esc(s):
    return html.escape(s or "", quote=True)


def cls(label):
    return "l-" + re.sub(r"[^a-z]+", "-", label.lower()).strip("-")


def build_html(sources, terms, concepts, mappings):
    by = {}
    for m in mappings:
        by.setdefault(m["concept_id"], []).append(m)
    scope_order = {"dtg": 0, "toip": 1, "essif-lab": 2, "keri": 3, "w3c": 4}

    def opts(values, name):
        return "".join(f'<option value="{esc(v)}">{esc(v)}</option>' for v in values)

    themes = sorted({c["theme"] for c in concepts})
    scopes = sorted({s["scope"] for s in sources.values()}, key=lambda s: scope_order.get(s, 9))
    used_sources = [s for s in sources if any(m["term_id"].startswith(s + ":") for m in mappings)]
    counts = {p: sum(1 for c in concepts if c["priority"] == p) for p in ("P1", "P2", "P3")}

    parts = [f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>DTG terminology alignment map (method test, acting-for and entity-model slice)</title>
<style>{CSS}</style></head><body>
<header><h1>DTG terminology alignment map: acting-for and entity model</h1>
<p class="sub">Method test, built locally on 2026-12-04 from sources pinned at the 2026-12-01 cut-off.
{len(concepts)} concepts, {len(mappings)} mappings, {len(sources)} sources; P1 {counts['P1']}, P2 {counts['P2']}, P3 {counts['P3']}.
AI-assisted (Claude): every label, relation, score and action is AI-drafted and <strong>not yet reviewed</strong>.
Definitions are quoted; follow the links for the full text at the pinned version.</p>
<div class="filters">
<label>Theme<select id="f-theme"><option value="">All</option>{opts(themes, 'theme')}</select></label>
<label>Priority<select id="f-priority"><option value="">All</option>{opts(['P1', 'P2', 'P3'], 'p')}</select></label>
<label>Scope<select id="f-scope"><option value="">All</option>{opts(scopes, 'scope')}</select></label>
<label>Source<select id="f-source"><option value="">All</option>{opts(used_sources, 'source')}</select></label>
<label>Text<input id="f-text" type="search" placeholder="filter by any word"></label>
<span class="small" id="count"></span></div></header><main>"""]

    for c in sorted(concepts, key=lambda c: (PRIORITY_ORDER[c["priority"]], c["concept_id"])):
        ref = c["dtg_reference"]
        ref_html = ('<span class="pill open">DTG meaning open</span>' if ref == "open"
                    else f'DTG reference <code>{esc(ref)}</code>')
        impacts = esc(c["impacts"].replace(";", " ").replace(" interface", " (DTG-KERI interface)"))
        parts.append(f"""<section class="concept" id="{esc(c['concept_id'])}" data-theme="{esc(c['theme'])}" data-priority="{esc(c['priority'])}">
<h2>{esc(c['concept_id'])} {esc(c['label'])}</h2>
<div class="meta"><span class="pill {esc(c['priority'])}">{esc(c['priority'])}</span><span>Theme: {esc(c['theme'])}</span>
<span>Cluster: {esc(c['cluster'])}</span><span>{ref_html}</span><span>Glossary: {esc(c['glossary_state'])}</span>
<span>Status: {esc(c['term_status'])}</span><span>Impacts: {impacts}</span></div>
<p class="cnotes">{esc(c['notes'])}</p>
<div class="action"><strong>Proposed home:</strong> {esc(c['owner'])}. {esc(c['action'])}</div>
<table><thead><tr><th>Source</th><th>Term</th><th>Quoted definition or use</th><th>Label / relation</th><th>Difference</th><th>Note</th></tr></thead><tbody>""")
        rows = sorted(by.get(c["concept_id"], []), key=lambda m: (
            scope_order.get(sources[m["term_id"].split(":", 1)[0]]["scope"], 9), m["term_id"]))
        for m in rows:
            sid = m["term_id"].split(":", 1)[0]
            s, t = sources[sid], terms.get(m["term_id"])
            label = m["alignment"] or m["relation"]
            if t:
                quote = t["definition"] or "(no local text: imported with tref)"
                term_cell = (f'<a href="{esc(t["link"])}">{esc(t["term"])}</a><br><span class="small">{esc(t["kind"])}'
                             + (f', {esc(t["req_count"])} req.' if t["req_count"] not in ("", "0") else "") + "</span>")
            else:
                quote, term_cell = "(no term found in this source)", f'<a href="{esc(s["link"])}">source</a>'
            parts.append(f"""<tr class="m" data-scope="{esc(s['scope'])}" data-source="{esc(sid)}">
<td>{esc(sid)}<br><span class="scope">{esc(s['scope'])} · {esc(s['role'])}</span></td><td>{term_cell}</td>
<td class="def"><blockquote>{esc(quote)}</blockquote></td>
<td class="lab {cls(label)}">{esc(label)}<br><span class="small">{esc(m['confidence'])} confidence</span></td>
<td>{esc(m['difference'])}</td><td>{esc(m['note'])}<br><span class="small">{esc(m['checked_by'])}</span></td></tr>""")
        parts.append("</tbody></table></section>")
    parts.append(f"""</main><footer>Within DTG, labels are Aligned; Similar, different words; Same word, different meaning;
One source only. Across scopes, relations are read from the DTG concept to the other term (Broader: the other term
covers more). Built by <code>scripts/build.py</code> from <code>data/*.csv</code>.</footer>
<script>{JS}</script></body></html>""")
    (OUT / "alignment-map.html").write_text("\n".join(parts), encoding="utf-8")


def lit(s):
    s = (s or "").replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n").replace("\r", "")
    return f'"{s}"'


def iri(s):
    return "<" + re.sub(r'[<>"{}|^`\\\s]', lambda m: "%%%02X" % ord(m.group(0)), s) + ">"


def local(s):
    return re.sub(r"[^A-Za-z0-9_-]", "_", s)


def build_skos(sources, terms, concepts, mappings):
    L = ["@prefix skos: <http://www.w3.org/2004/02/skos/core#> .",
         "@prefix dct: <http://purl.org/dc/terms/> .",
         "@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .",
         f"@prefix ta: <{BASE}concept/> .",
         f"@prefix term: <{BASE}term/> .",
         f"@prefix src: <{BASE}source/> .",
         f"@prefix x: <{BASE}vocab#> .", "",
         "# Generated by scripts/build.py. Placeholder namespace; AI-drafted mappings, not yet reviewed.",
         "# Within-DTG alignment labels are recorded with x:alignment (SKOS has no property for them);",
         "# cross-scope relations use SKOS mapping properties; 'No counterpart' is not exported.", "",
         f"<{BASE}scheme/dtg-slice> a skos:ConceptScheme ;",
         '  dct:title "DTG terminology alignment: acting-for and entity-model slice (method test)"@en .', ""]
    for sid, s in sources.items():
        L += [f"src:{local(sid)} a skos:ConceptScheme ;", f"  dct:title {lit(s['title'])} ;",
              f"  dct:source {iri(s['link'])} ;", f"  x:scope {lit(s['scope'])} ;",
              f"  x:version {lit(s['version'])} .", ""]
    used = {m["term_id"] for m in mappings if not m["term_id"].endswith(":")}
    for tid in sorted(used):
        t = terms[tid]
        p = [f"term:{local(tid)} a skos:Concept", f"skos:prefLabel {lit(t['term'])}@en",
             f"skos:inScheme src:{local(t['source_id'])}", f"rdfs:seeAlso {iri(t['link'])}"]
        if t["definition"]:
            p.append(f"skos:definition {lit(t['definition'])}@en")
        L.append(" ;\n  ".join(p) + " .")
    L.append("")
    by = {}
    for m in mappings:
        by.setdefault(m["concept_id"], []).append(m)
    for c in concepts:
        p = [f"ta:{c['concept_id']} a skos:Concept", f"skos:prefLabel {lit(c['label'])}@en",
             f"skos:inScheme <{BASE}scheme/dtg-slice>", f"skos:scopeNote {lit(c['notes'])}@en",
             f"x:priority {lit(c['priority'])}", f"x:dtgReference {lit(c['dtg_reference'])}",
             f"skos:editorialNote {lit('Proposed home: ' + c['owner'] + '. ' + c['action'])}@en"]
        for m in by.get(c["concept_id"], []):
            if m["term_id"].endswith(":"):
                continue
            if m["relation"] in SKOS_REL:
                p.append(f"{SKOS_REL[m['relation']]} term:{local(m['term_id'])}")
            elif m["alignment"]:
                p.append(f"x:hasDtgTerm term:{local(m['term_id'])}")
        L.append(" ;\n  ".join(p) + " .")
        for m in by.get(c["concept_id"], []):
            if m["alignment"] and not m["term_id"].endswith(":"):
                L.append(f"term:{local(m['term_id'])} x:alignment {lit(m['alignment'])} .")
        L.append("")
    (OUT / "skos.ttl").write_text("\n".join(L), encoding="utf-8")


def main():
    OUT.mkdir(exist_ok=True)
    sources, terms, concepts, mappings = load()
    n = build_register(sources, terms, concepts, mappings)
    build_html(sources, terms, concepts, mappings)
    build_skos(sources, terms, concepts, mappings)
    print(json.dumps({"register_rows": n, "concepts": len(concepts), "mappings": len(mappings)}))


if __name__ == "__main__":
    main()
