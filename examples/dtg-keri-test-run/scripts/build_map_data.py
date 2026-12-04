"""Build out/map-data.json for the alignment map, from the run's data files.

Reads: data/sources.csv, data/terms.csv, data/concepts.csv, data/mappings.csv (data model v0.1, as in the test run),
pilot/characteristics.csv and pilot/mappings-two-axis.csv (the two-axis pilot), and map-overlay.json (headline,
findings, plain labels, short source names, provisional references: things written by people, not derived).

Writes: out/map-data.json, in the shape described in map-data-schema.md.

Then build the pages: python3 ../../pages/_source/build.py out/map-data.json ../../pages

Licence: Apache 2.0.
"""
import csv, json, os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PILOT = ("TA-011", "TA-012", "TA-018")
ANSWER = {"a": "false-friend", "a?": "false-friend", "b": "synonym", "c": "agreed", "d": "unique",
          "e": "unrelated", "?": "unknown"}


def rd(path):
    with open(os.path.join(BASE, path), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def severity(differs_on, deviation):
    """As data-model.md: high if the kind differs or 3+ characteristics differ; medium if coverage differs."""
    try:
        dev = int(deviation or 0)
    except ValueError:
        dev = 0
    if "kind" in differs_on or dev >= 3:
        return "high"
    if "coverage" in differs_on:
        return "medium"
    return "low"


def main():
    sources, concepts, maps = rd("data/sources.csv"), rd("data/concepts.csv"), rd("data/mappings.csv")
    terms = {t["term_id"]: t for t in rd("data/terms.csv")}
    pilot = {(r["concept_id"], r["term_id"]): r for r in rd("pilot/mappings-two-axis.csv")}
    chars = {(r["concept_id"], r["term_id"]): r for r in rd("pilot/characteristics.csv")}
    with open(os.path.join(BASE, "map-overlay.json"), encoding="utf-8") as f:
        overlay = json.load(f)

    about = {"title": "DTG and KERI test run: acting for others, and the entity model",
             "date": "2026-12-04", "own_scope": "dtg"}
    about.update(overlay.get("about", {}))
    data = {"about": about, "sources": [], "concepts": []}

    for s in sources:
        row = {k: s.get(k, "") for k in ("source_id", "title", "scope", "role", "community", "link", "version", "maturity")}
        if s["source_id"] in overlay.get("source_short", {}):
            row["short"] = overlay["source_short"][s["source_id"]]
        data["sources"].append(row)

    for c in concepts:
        cid, rows = c["concept_id"], []
        for m in maps:
            if m["concept_id"] != cid:
                continue
            t = terms.get(m["term_id"], {})
            r = {"term_id": m["term_id"], "source_id": m["term_id"].split(":")[0], "term": t.get("term", ""),
                 "quote": t.get("definition", ""), "link": t.get("link", ""), "entry": t.get("kind", ""),
                 "v01_label": m["alignment"] or m["relation"], "note": m["note"], "checked_by": m.get("checked_by", "")}
            p, ch = pilot.get((cid, m["term_id"])), chars.get((cid, m["term_id"]))
            if p:
                answer = ANSWER.get(p["cell"], "unknown")
                ta = {k: p[k] for k in ("word", "relation", "deviation", "differs_on", "evidence")}
                ta["answer"] = answer
                if answer == "false-friend":
                    ta["severity"] = severity(p["differs_on"], p["deviation"])
                r["two_axis"] = ta
                if ch:
                    r["characteristics"] = {k: ch[k] for k in ("kind", "coverage", "conditions", "attribution")}
            rows.append(r)
        concept = {"concept_id": cid, "label": c["label"], "theme": c.get("theme", ""), "cluster": c["cluster"],
                   "priority": c["priority"], "impacts": c.get("impacts", ""), "owner": c["owner"],
                   "action": c["action"], "reference": c.get("dtg_reference", ""), "pilot": cid in PILOT,
                   "mappings": rows}
        if cid in overlay.get("provisional_reference", {}):
            concept["provisional_reference"] = overlay["provisional_reference"][cid]
        data["concepts"].append(concept)

    os.makedirs(os.path.join(BASE, "out"), exist_ok=True)
    out = os.path.join(BASE, "out", "map-data.json")
    with open(out, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    n2 = sum(1 for c in data["concepts"] for m in c["mappings"] if "two_axis" in m)
    print(f"wrote {out}: {len(data['concepts'])} concepts, "
          f"{sum(len(c['mappings']) for c in data['concepts'])} mappings, {n2} compared on characteristics")


if __name__ == "__main__":
    main()
