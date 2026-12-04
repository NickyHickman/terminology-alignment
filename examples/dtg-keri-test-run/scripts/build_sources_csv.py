#!/usr/bin/env python3
"""Stage 1: write data/sources.csv in the columns of method/data-model.md.

The source list is kept here as data so the CSV is never edited by hand.
Pins for trustoverip/dtgwg-* repos come from scripts/pin_dtg_commits.sh
(last commit on main on or before 2026-12-01T12:00Z); external pins are the
current commit or published date on the day read.
"""
import csv
import pathlib

WS = pathlib.Path(__file__).resolve().parent.parent
OUT = WS / "data" / "sources.csv"
COLUMNS = ["source_id", "title", "scope", "community", "link", "version",
           "date_read", "licence", "extraction"]
# Extra columns agreed at stage 2 (notes/02-rules.md section 4), appended after the base columns.
EXTRA = ["role", "paths", "derived_from", "maturity"]
READ = "2026-12-04"
GH = "https://github.com/"


def gh(repo, sha, path=""):
    """Link to a repository (or a path in it) at the pinned commit."""
    return f"{GH}{repo}/tree/{sha}{('/' + path) if path else ''}"


SOURCES = [
    # ---- DTG scope: specifications ----
    dict(source_id="dtg-vti-spec",
         title="Verifiable Trust Infrastructure (VTI) Specification (umbrella specification)",
         scope="dtg", community="ToIP/DIF Decentralized Trust Graph WG",
         link=gh("trustoverip/dtgwg-vti-spec", "8e6b017d8f94844762526e2319d53ed83ba76be7"),
         version="Working Draft 0.2.0; commit 8e6b017d8f94844762526e2319d53ed83ba76be7 (2026-12-01)",
         licence="CC BY 4.0", extraction="spec-up-t"),
    dict(source_id="dtg-cred-spec",
         title="Decentralized Trust Graph Credentials: Core Specification",
         scope="dtg", community="DTGWG Credentials Task Force",
         link=gh("trustoverip/dtgwg-cred-spec", "3fbaeb6083e4efe39d15e3cf068a404ebbdcd96f"),
         version="Working Draft 0.7.0; commit 3fbaeb6083e4efe39d15e3cf068a404ebbdcd96f (2026-11-24)",
         licence="CC BY 4.0", extraction="spec-up-t"),
    dict(source_id="dtg-trust-tasks-spec",
         title="Trust Tasks (framework specification)",
         scope="dtg", community="DTGWG Trust Task Protocols Task Force",
         link=gh("trustoverip/dtgwg-trust-tasks-spec", "26597aabe1406b9ed8035ff264cc6eadef6149f8"),
         version="Working Draft 0.7.0; commit 26597aabe1406b9ed8035ff264cc6eadef6149f8 (2026-11-25)",
         licence="CC BY 4.0", extraction="spec-up-t"),
    dict(source_id="dtg-trust-tasks-registry",
         title="Trust Tasks registry: individual Trust Task specifications and transport bindings",
         scope="dtg", community="DTGWG Trust Task Protocols Task Force",
         link=gh("trustoverip/dtgwg-trust-tasks-tf", "1f1cf5fa2da586943ba9d6ab721bc457862c4b76", "specs"),
         version="commit 1f1cf5fa2da586943ba9d6ab721bc457862c4b76 (2026-12-01)",
         licence="OWFa 1.0", extraction="markdown"),
    dict(source_id="dtg-zkp-spec",
         title="Decentralized Trust Graph: Zero-Knowledge Proof Specification",
         scope="dtg", community="DTGWG ZKP Task Force",
         link=gh("trustoverip/dtgwg-zkp-spec", "a8ff49292bc2dc7f2a1f8014b6e2268c0e483677"),
         version="Working Draft 0.1.0; commit a8ff49292bc2dc7f2a1f8014b6e2268c0e483677 (2026-11-24)",
         licence="CC BY 4.0", extraction="spec-up-t"),
    # ---- DTG scope: task-force outputs, papers, tools, glossary ----
    dict(source_id="dtg-zkp-tf",
         title="DTG ZKP Task Force outputs: Implementation Guide, Proof of Liveness Requirements v0.4, Drafting Rules",
         scope="dtg", community="DTGWG ZKP Task Force",
         link=gh("trustoverip/dtgwg-zkp-tf", "3161398689d2f4e9feb210b92fa90ad22f9ea77f"),
         version="Guide Editor's Draft 0.2.0; requirements v0.4; commit 3161398689d2f4e9feb210b92fa90ad22f9ea77f (2026-11-24)",
         licence="CC BY 4.0 (guide documents); Apache 2.0 (repository)", extraction="body-text"),
    dict(source_id="dtg-vsc-registry",
         title="DTG Verifiable Statement Credential (VSC) predicate and purpose registry",
         scope="dtg", community="DTGWG Credentials Task Force",
         link=gh("trustoverip/dtgwg-vsc-registry", "e32366b001021a30d383d2cd8b1ef4262782f553"),
         version="commit e32366b001021a30d383d2cd8b1ef4262782f553 (2026-11-28)",
         licence="OWFa 1.0", extraction="manual"),
    dict(source_id="dtg-htx-taxonomy",
         title="Human Trust Experience (HTX) Shared Taxonomy and Pattern Catalog",
         scope="dtg", community="DTGWG Human Trust Experience Task Force",
         link=gh("trustoverip/dtgwg-htx-tf", "1dfdff348720babec3aa39ade0571e85961bf998", "docs"),
         version="proposed guidance; commit 1dfdff348720babec3aa39ade0571e85961bf998 (2026-10-21)",
         licence="Apache 2.0", extraction="markdown"),
    dict(source_id="dtg-rahp-toolkit",
         title="Risk Assessment and Harms Prevention (RAHP) Toolkit: method vocabularies, data model and personas",
         scope="dtg", community="DTGWG Risk Assessment and Harms Prevention Task Force",
         link=gh("trustoverip/dtgwg-rahp-tf", "a8f0e5aa8049ec65fa1723f80c96ec20b7cd22d7"),
         version="commit a8f0e5aa8049ec65fa1723f80c96ec20b7cd22d7 (2026-11-27; the earlier pin e1c8035 reached main after the cut-off)",
         licence="Apache 2.0", extraction="manual"),
    dict(source_id="dtg-architecture-baseline",
         title="Decentralized Trust Graph: Hybrid Interaction Architecture Baseline (with the DTGWG umbrella README)",
         scope="dtg", community="ToIP/DIF Decentralized Trust Graph WG",
         link=gh("trustoverip/dtgwg-general", "610df666e0a237b109c3ed6656181f9d3479a45f", "architecture"),
         version="Draft baseline v0.1; commit 610df666e0a237b109c3ed6656181f9d3479a45f (2026-09-25)",
         licence="CC BY 4.0", extraction="body-text"),
    dict(source_id="dtg-glossary-gdoc",
         title="DTG Glossary (working draft in Google Docs, linked from the ToIP wiki page 'DTG Glossary')",
         scope="dtg", community="ToIP/DIF Decentralized Trust Graph WG",
         link="https://docs.google.com/document/d/1gqFqUAYy_huBbn6YakPBScotO15PA0nLq1_9uJkr6bY/edit",
         version="document dated 2026-01-24; text export sha256 ee0122c6d5c257f690a45bf2716a663badd99f98790c6a146456cb77596add9e",
         licence="DTGWG IPR (CC BY 4.0)", extraction="manual"),
    dict(source_id="dtg-fpp-white-paper",
         title="The First Person Project White Paper V2.0",
         scope="dtg", community="First Person Project (basis of the DTGWG work)",
         link="https://www.firstperson.network/white-paper",
         version="V2.0, 2026-11-03 (text copy supplied by the reviewer)",
         licence="not stated in the text copy", extraction="body-text"),
    # ---- ToIP scope: glossaries ----
    dict(source_id="toip-main-glossary",
         title="ToIP Main Glossary v1.0",
         scope="toip", community="ToIP Concepts and Terminology WG",
         link=gh("trustoverip/ctwg-main-glossary", "00608bb6ce7f7e6285f202b580548d61ee716621"),
         version="commit 00608bb6ce7f7e6285f202b580548d61ee716621 (2025-11-26)",
         licence="OWFa 1.0", extraction="spec-up-t"),
    dict(source_id="toip-general-glossary",
         title="ToIP General IT Glossary",
         scope="toip", community="ToIP Concepts and Terminology WG",
         link=gh("trustoverip/ctwg-general-glossary", "73604cf54c9f238b0d239daecc413a045f61c75e"),
         version="commit 73604cf54c9f238b0d239daecc413a045f61c75e (2025-11-26)",
         licence="Apache 2.0", extraction="spec-up-t"),
    # ---- eSSIF-Lab scope ----
    dict(source_id="essif-lab-framework",
         title="eSSIF-Lab Framework: terms and patterns",
         scope="essif-lab", community="eSSIF-Lab",
         link=gh("essif-lab/framework", "b840399fc471761c52dbfc8e8e9956c178850ebb", "docs/terms"),
         version="commit b840399fc471761c52dbfc8e8e9956c178850ebb (2024-04-07)",
         licence="CC BY-SA 4.0", extraction="markdown"),
    # ---- KERI suite scope ----
    dict(source_id="keri-spec",
         title="Key Event Receipt Infrastructure (KERI) specification",
         scope="keri", community="ToIP KERI Suite WG",
         link=gh("trustoverip/kswg-keri-specification", "fbdd4a6155e48248873cccd5cf6f79b6b631a021"),
         version="v1.1; commit fbdd4a6155e48248873cccd5cf6f79b6b631a021 (2026-08-28)",
         licence="OWFa 1.0", extraction="spec-up-t"),
    dict(source_id="keri-acdc-spec",
         title="Authentic Chained Data Containers (ACDC) specification",
         scope="keri", community="ToIP KERI Suite WG",
         link=gh("trustoverip/kswg-acdc-specification", "f0bd097de318fbbe2d069a2b46cecd42550762e3"),
         version="v1.1; commit f0bd097de318fbbe2d069a2b46cecd42550762e3 (2026-08-28)",
         licence="OWFa 1.0", extraction="spec-up-t"),
    dict(source_id="keri-cesr-spec",
         title="Composable Event Streaming Representation (CESR) specification",
         scope="keri", community="ToIP KERI Suite WG",
         link=gh("trustoverip/kswg-cesr-specification", "bad6edd84f928fe1e77a722edbdd829e0878377f"),
         version="v1.1; commit bad6edd84f928fe1e77a722edbdd829e0878377f (2026-08-28)",
         licence="OWFa 1.0", extraction="spec-up-t"),
    dict(source_id="keri-did-webs",
         title="did:webs DID Method Specification",
         scope="keri", community="ToIP KERI Suite WG",
         link=gh("trustoverip/kswg-did-method-webs-specification", "2d84ef2b058e7f249aacddd01356be813e3dc358"),
         version="v0.10.3; commit 2d84ef2b058e7f249aacddd01356be813e3dc358 (2026-08-11)",
         licence="OWF CLA 1.0 (copyright); KSWG licensing model", extraction="spec-up-t"),
    dict(source_id="keri-dossier-spec",
         title="Verifiable Dossiers specification",
         scope="keri", community="ToIP KERI Suite WG",
         link=gh("trustoverip/kswg-dossier-specification", "6fcf84127c1a3d65fa091a8996dcad6bbcadb7f7"),
         version="v0.7 Draft; commit 6fcf84127c1a3d65fa091a8996dcad6bbcadb7f7 (2026-10-20)",
         licence="Apache 2.0", extraction="spec-up-t"),
    dict(source_id="keri-suite-glossary",
         title="KERI Suite Glossary (Spec-Up-T)",
         scope="keri", community="ToIP KERI Suite WG",
         link=gh("trustoverip/kerisuite-glossary", "0da7b2cf21f0e68305bed31c4d5f79637ca52df1"),
         version="commit 0da7b2cf21f0e68305bed31c4d5f79637ca52df1 (2026-08-17)",
         licence="Apache 2.0", extraction="spec-up-t"),
    dict(source_id="keri-wot-terms",
         title="WOT-terms: concepts and terminology of the KERI Suite",
         scope="keri", community="WebOfTrust (KERI community)",
         link=gh("WebOfTrust/WOT-terms", "bcf3d1fa162e6611d0c89784e5444bb41d12bd45", "docs/04_glossary"),
         version="commit bcf3d1fa162e6611d0c89784e5444bb41d12bd45 (2026-11-30)",
         licence="Apache 2.0", extraction="markdown"),
    # ---- W3C scope: upstream specifications the DTG specifications bind normatively ----
    dict(source_id="w3c-did-1.0",
         title="Decentralized Identifiers (DIDs) v1.0",
         scope="w3c", community="W3C Decentralized Identifier WG",
         link="https://www.w3.org/TR/2022/REC-did-core-20220719/",
         version="REC 2022-07-19", licence="W3C Document License", extraction="respec"),
    dict(source_id="w3c-vcdm-2.0",
         title="Verifiable Credentials Data Model v2.0",
         scope="w3c", community="W3C Verifiable Credentials WG",
         link="https://www.w3.org/TR/2025/REC-vc-data-model-2.0-20250515/",
         version="REC 2025-05-15", licence="W3C Document License", extraction="respec"),
    dict(source_id="w3c-cid-1.0",
         title="Controlled Identifiers (CIDs) v1.0",
         scope="w3c", community="W3C Verifiable Credentials WG",
         link="https://www.w3.org/TR/2025/REC-cid-1.0-20250515/",
         version="REC 2025-05-15", licence="W3C Document License", extraction="respec"),
]


def X(role, paths, derived_from, maturity):
    return dict(role=role, paths=paths, derived_from=derived_from, maturity=maturity)


EXTRAS = {
    "dtg-vti-spec": X("in-scope", "spec/", "", "Working Draft"),
    "dtg-cred-spec": X("in-scope", "spec/; design-notes/ (non-normative)", "", "Working Draft"),
    "dtg-trust-tasks-spec": X("in-scope", "spec/", "", "Working Draft"),
    "dtg-trust-tasks-registry": X("in-scope", "specs/**/spec.md (latest version of each slug)", "dtg-trust-tasks-spec", "draft registry entries"),
    "dtg-zkp-spec": X("in-scope", "spec/", "dtg-cred-spec", "Working Draft (nothing normative yet)"),
    "dtg-zkp-tf": X("in-scope", "guide/spec/; proof-of-liveness-requirements.md; DRAFTING-RULES.md", "dtg-zkp-spec", "Editor's Draft; proposed TF working draft"),
    "dtg-vsc-registry": X("in-scope", "predicates/; purposes/", "", "registry entries"),
    "dtg-htx-taxonomy": X("in-scope", "docs/taxonomy/; docs/patterns/", "", "proposed guidance"),
    "dtg-rahp-toolkit": X("in-scope", "method/vocabularies.yaml; data/personas.yaml; docs/data-model.md", "", "toolkit (TF output)"),
    "dtg-architecture-baseline": X("in-scope", "architecture/dtg-hybrid-interaction-architecture-baseline.md; README.md", "", "Draft baseline v0.1"),
    "dtg-glossary-gdoc": X("in-scope", "whole document", "toip-main-glossary", "working draft glossary (January 2026)"),
    "dtg-fpp-white-paper": X("in-scope", "whole document (Parts Four to Seven most relevant)", "", "published white paper"),
    "toip-main-glossary": X("library", "spec/terms-definitions/", "essif-lab-framework", "published glossary v1.0"),
    "toip-general-glossary": X("library", "spec/terms-definitions/", "", "published glossary"),
    "essif-lab-framework": X("library", "docs/terms/", "", "stable and draft patterns"),
    "keri-spec": X("across-scope", "spec/ (files named in specs.json)", "keri-suite-glossary", "v1.1"),
    "keri-acdc-spec": X("across-scope", "spec/ (files named in specs.json; not spec_old.md)", "keri-suite-glossary", "v1.1"),
    "keri-cesr-spec": X("across-scope", "spec/ (files named in specs.json)", "keri-suite-glossary", "v1.1"),
    "keri-did-webs": X("across-scope", "spec/", "keri-suite-glossary", "v0.10.3 (alpha)"),
    "keri-dossier-spec": X("across-scope", "spec/", "keri-suite-glossary", "v0.7 Draft"),
    "keri-suite-glossary": X("across-scope", "spec/terms-definitions/", "keri-wot-terms; toip-main-glossary", "published glossary"),
    "keri-wot-terms": X("across-scope", "docs/04_glossary/", "", "community glossary"),
    "w3c-did-1.0": X("reference", "whole document", "", "W3C Recommendation"),
    "w3c-vcdm-2.0": X("reference", "whole document", "", "W3C Recommendation"),
    "w3c-cid-1.0": X("reference", "whole document", "", "W3C Recommendation"),
}


def main():
    ids = [s["source_id"] for s in SOURCES]
    assert len(ids) == len(set(ids)), "duplicate source_id"
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=COLUMNS + EXTRA)
        w.writeheader()
        for s in SOURCES:
            row = {**s, "date_read": READ, **EXTRAS[s["source_id"]]}
            assert set(row) == set(COLUMNS + EXTRA), row["source_id"]
            w.writerow(row)
    print(f"wrote {len(SOURCES)} sources to {OUT.relative_to(WS)}")


if __name__ == "__main__":
    main()
