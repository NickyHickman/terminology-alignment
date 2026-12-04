#!/usr/bin/env python3
"""Stage 3: run every extractor and write data/terms.csv (base columns of data-model.md,
then the extra columns agreed at stage 2). Prints a per-source count for notes/03-extract.md."""
import csv
import sys

import extract_bodytext
import extract_manual
import extract_markdown
import extract_respec
import extract_specupt
from extract_lib import DATA, TERM_COLUMNS, TERM_EXTRA, read_sources, slug

SPECUPT = ["dtg-vti-spec", "dtg-cred-spec", "dtg-trust-tasks-spec", "dtg-zkp-spec", "toip-main-glossary",
           "toip-general-glossary", "keri-spec", "keri-acdc-spec", "keri-cesr-spec", "keri-did-webs",
           "keri-dossier-spec", "keri-suite-glossary"]
RESPEC = ["w3c-did-1.0", "w3c-vcdm-2.0", "w3c-cid-1.0"]
MARKDOWN = {"essif-lab-framework": extract_markdown.essif, "keri-wot-terms": extract_markdown.wot,
            "dtg-glossary-gdoc": extract_markdown.gdoc, "dtg-rahp-toolkit": extract_markdown.rahp}


# Body-text hits reviewed by eye and dropped, with the reason (reported in notes/03-extract.md).
EXCLUDE = {
    "dtg-zkp-spec:delegation": "acknowledgements sentence naming people; not a use of the term",
    "dtg-zkp-spec:guardian": "a test-record table row, not the concept",
    "dtg-zkp-spec:member": "table header",
    "dtg-zkp-spec:authority": "register note, not the concept",
    "dtg-zkp-spec:delegate": "same sentence as dtg-zkp-spec:principal",
    "dtg-rahp-toolkit:lpa": "persona narrative with personal details",
    "dtg-rahp-toolkit:supported-decision-maker": "YAML persona record with personal details",
    "dtg-rahp-toolkit:guardian": "a UK job title, not guardianship",
    "dtg-rahp-toolkit:accountable": "release-process text, not the slice",
    "dtg-vti-spec:custodian": "table row about key roles; VTI defines recovery custodian",
    "dtg-vti-spec:thing": "ordinary English 'thing'",
    "dtg-trust-tasks-spec:thing": "ordinary English 'thing'",
    "dtg-trust-tasks-spec:device": "schema fragment name",
    "dtg-trust-tasks-spec:member": "JSON document member (table header)",
    "dtg-trust-tasks-spec:mandate": "used as a verb",
    "dtg-trust-tasks-spec:holder": "'mandate holder' in a sentence quoted under principal",
    "dtg-trust-tasks-spec:on-behalf-of": "same sentence as dtg-trust-tasks-spec:principal",
    "dtg-zkp-tf:authority": "table header",
    "dtg-zkp-tf:ai-agent": "a heading reference",
    "dtg-vsc-registry:member": "table header",
    "dtg-vsc-registry:delegate": "not a use of delegate as a party",
    "dtg-htx-taxonomy:on-behalf-of": "quotes the ToIP definition of trust task; different sense",
    "dtg-htx-taxonomy:actor": "scenario actor in a design method",
    "dtg-htx-taxonomy:authority": "pattern title; delegation row kept",
    "dtg-architecture-baseline:person": "mapping-table row with no definition",
    "dtg-architecture-baseline:device": "mapping-table row with no definition",
    "dtg-architecture-baseline:ai-agents": "README list; ai-agent row kept",
    "dtg-architecture-baseline:controllers": "duplicate of controller",
    "dtg-architecture-baseline:member": "README text about WG membership",
    "dtg-architecture-baseline:software-agent": "same table row as on-behalf-of",
    "dtg-fpp-white-paper:delegate": "DNS delegation",
    "dtg-fpp-white-paper:actor": "'malicious actors', ordinary English",
    "dtg-fpp-white-paper:legal-entity": "names GLEIF; no use of the term",
    "dtg-fpp-white-paper:ai-agent": "same sentence as fiduciary",
    "dtg-cred-spec:person": "'in person', ordinary English",
    "dtg-cred-spec:issuer": "a sentence fragment",
    "dtg-cred-spec:delegate": "same sentence as dtg-cred-spec:delegator",
    "keri-spec:entity": "about certificate authorities",
    "keri-spec:delegate": "same sentence as keri-spec:delegation",
    "keri-acdc-spec:legal-entity": "bibliography entry",
    "keri-acdc-spec:authority": "table row; control authority is in the glossary",
    "keri-did-webs:delegation": "informative note about controller; delegation row kept as 'delegated'",
    "keri-dossier-spec:party": "not about a party as an entity",
    "keri-dossier-spec:legal-entity": "example of a credential name",
    "dtg-fpp-white-paper:fiduciary-service-provider": "same sentence as the manual fiduciary trust agent row",
    "dtg-architecture-baseline:on-behalf-of": "same table row as the manual AI agent row",
    "dtg-architecture-baseline:authority": "replaced by the manual custodial control row",
    "dtg-architecture-baseline:ai-agent": "replaced by the manual AI agent row",
}


def main():
    S = read_sources()
    rows, report = [], []
    for sid in S:
        got, total = [], 0
        if sid in SPECUPT:
            got, total = extract_specupt.extract(sid, S[sid], sid.startswith("dtg-"))
        elif sid in RESPEC:
            got, total = extract_respec.extract(sid, S[sid])
        elif sid in MARKDOWN:
            got, total = MARKDOWN[sid](sid, S[sid])
        if sid == "dtg-trust-tasks-registry":
            got, total = extract_bodytext.registry_roles(sid, S[sid])
        have = {r["term_id"].split(":", 1)[1] for r in got}
        # also skip body search for terms defined under an alias
        have |= {slug(a) for r in got for a in r["notes"].removeprefix("Aliases: ").split("; ")
                 if r["notes"].startswith("Aliases: ")}
        body, nfiles = extract_bodytext.extract(sid, S[sid], have)
        body = [r for r in body if r["term_id"] not in EXCLUDE]
        report.append((sid, total, len(got), len(body)))
        rows += got + body
    manual = extract_manual.extract(S)
    mids = {m["term_id"] for m in manual}
    rows = [r for r in rows if r["term_id"] not in mids]
    order = {sid: i for i, sid in enumerate(S)}
    rows = sorted(rows + manual, key=lambda r: order[r["source_id"]])
    print(f"manual quotes: {len(manual)}", file=sys.stderr)
    ids = set()
    for r in rows:
        while r["term_id"] in ids:
            r["term_id"] += "-2"
        ids.add(r["term_id"])
    with (DATA / "terms.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=TERM_COLUMNS + TERM_EXTRA)
        w.writeheader()
        w.writerows(rows)
    print("source_id,entries_seen,defined_kept,body_kept")
    for r in report:
        print(",".join(map(str, r)))
    print(f"total rows: {len(rows)}", file=sys.stderr)


if __name__ == "__main__":
    main()
