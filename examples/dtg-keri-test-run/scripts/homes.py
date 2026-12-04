#!/usr/bin/env python3
"""Stage 7: propose a home within DTG for each concept. Sets `owner` and `action` in
data/concepts.csv and writes notes/07-homes.md.

Owners are DTG groups, not people (public-safe). "DTGWG (cross-spec)" means the decision spans
specifications and needs the working group. All homes are AI-drafted and not yet reviewed.
"""
import csv
import pathlib

WS = pathlib.Path(__file__).resolve().parent.parent
DATA = WS / "data"

VTI, CRED, TT, WG, ARCH, HTX, RAHP = ("VTI specification", "Credentials task force", "Trust Tasks task force",
                                       "DTGWG (cross-spec)", "Architecture baseline editors", "HTX task force",
                                       "RAHP task force")
HOMES = {
    "TA-001": (WG, "Anchor decision with TA-002: adopt ToIP 'entity' (anything known to exist) and stop defining entity as a party, or define a DTG entity; then fix Credentials' entry."),
    "TA-002": (WG, "Anchor decision: say whether devices, services and agents can be parties; if yes, define party in one DTG home and note the difference from ToIP."),
    "TA-003": (CRED, "Keep Credentials as the home; list node types once and update the DTG Glossary (add VTN, service; widen agent)."),
    "TA-004": (ARCH, "No action: explanatory term, kept in the baseline."),
    "TA-005": (CRED, "tref ToIP 'natural person' from Credentials rather than define."),
    "TA-006": (CRED, "tref ToIP 'organization'; use one spelling across DTG specs."),
    "TA-007": (CRED, "Define device in Credentials' node-type list, or tref ToIP 'device controller' for the control relation."),
    "TA-008": (CRED, "Define the service node type in Credentials; in VTI, note that a host service is not a service node."),
    "TA-009": (WG, "Decide whether an AI agent always acts under delegated authority; record the answer in Credentials and align RAHP's machine_agent."),
    "TA-010": (VTI, "Keep VTI 'client' as the home; tref it from Trust Tasks where party roles say 'acting for'."),
    "TA-011": (WG, "Anchor decision: one meaning of principal (VTI's, or the white paper's narrower one); rename the registry's security-principal uses (for example 'authenticated caller')."),
    "TA-012": (WG, "Anchor decision: reconcile VTI's ACE-only delegation with Credentials' VDC, or name both; add a note that KERI identifier delegation is a different concept."),
    "TA-013": (VTI, "Define authority (the power) in VTI; use a different word for the party sense in the registry and Credentials."),
    "TA-014": (CRED, "Proposed new term if DTG needs organisational representation; otherwise relate to vLEI roles in an informative note."),
    "TA-015": (VTI, "No change: VTI is the home."),
    "TA-016": (VTI, "No change: VTI is the home."),
    "TA-017": (VTI, "Qualify VTI's term as 'access-control role' or add a note that other DTG specs use role in ToIP's general sense."),
    "TA-018": (WG, "Add a DTG entry that trefs W3C CID 'controller'; rename the baseline's node-level use; note the KERI controller relation."),
    "TA-019": (VTI, "Rename to 'ACE subject' (or similar) so it does not clash with the credential subject in VTI itself."),
    "TA-020": (CRED, "tref W3C VCDM 'subject' from Credentials."),
    "TA-021": (VTI, "Rename VTI's 'holder' capability (for example 'credential-holding') to avoid the W3C role name."),
    "TA-022": (TT, "No change: Trust Tasks is the home; tref W3C issuer where credentials are meant."),
    "TA-023": (TT, "No change: Trust Tasks is the home."),
    "TA-024": (VTI, "Keep VTI as the home; add a note that the KERI/ACDC operator is unrelated."),
    "TA-025": (VTI, "Separate the entry (artefact) from the person or party who administers; align the registry's party roles."),
    "TA-026": (VTI, "Keep VTI as the home; Credentials and the Glossary tref it."),
    "TA-027": (CRED, "No change; mark 'personal network manager' as a synonym."),
    "TA-028": (CRED, "No change."),
    "TA-029": (CRED, "No change."),
    "TA-030": (CRED, "No change: Credentials is the home."),
    "TA-031": (WG, "Decide the meaning of persona DID (VTI's or the Glossary's); then retire the other."),
    "TA-032": (VTI, "VTI is the home; update the Glossary entry."),
    "TA-033": (TT, "Trust Tasks is the home; retire the Glossary's four DID types or reconcile them with VTI's DID classes."),
    "TA-034": (WG, "Reconcile admission (VTI) with completing the reverse VMC (Credentials); update the Glossary."),
    "TA-035": (CRED, "Credentials is the home; VTI trefs it."),
    "TA-036": (CRED, "Credentials is the home; update the Glossary for nested VTNs."),
    "TA-037": (CRED, "Credentials is the home; update the Glossary entry for CTA."),
    "TA-038": (VTI, "No change; note that a recovery custodian need not be a party."),
    "TA-039": (WG, "Proposed new term from the baseline: say who answers for acts done under custodial control."),
    "TA-040": (RAHP, "Proposed new term: guardian (tref ToIP guardianship), with the RAHP edge cases (carer, power of attorney, supported decision-making); rename the white paper's protective agent."),
    "TA-041": (HTX, "Informative only; tref ToIP fiduciary if used normatively."),
    "TA-042": (WG, "Distinguish multi-party approval (VTI) from a member's consent (Credentials); two terms."),
    "TA-043": (TT, "Define owner in Trust Tasks or tref ToIP owner."),
}


def main():
    p = DATA / "concepts.csv"
    with p.open(encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    missing = [r["concept_id"] for r in rows if r["concept_id"] not in HOMES]
    if missing:
        raise SystemExit(f"no home for {missing}")
    for r in rows:
        r["owner"], r["action"] = HOMES[r["concept_id"]]
    with p.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    out = ["# Stage 7: Proposed homes (within DTG)", "",
           "> Generated by `scripts/homes.py`. AI-drafted, not yet reviewed by "
           "[@NickyHickman](https://github.com/NickyHickman). Owners are groups, not people.", "",
           "| Priority | Concept | DTG reference | Owner | Draft action |", "|---|---|---|---|---|"]
    for r in sorted(rows, key=lambda r: (r["priority"], r["concept_id"])):
        out.append(f"| {r['priority']} | {r['concept_id']} {r['label']} | `{r['dtg_reference']}` | {r['owner']} | {r['action']} |")
    by = {}
    for r in rows:
        by[r["owner"]] = by.get(r["owner"], 0) + 1
    out += ["", "Concepts per owner: " + ", ".join(f"{k} {v}" for k, v in sorted(by.items(), key=lambda x: -x[1])), ""]
    (WS / "notes" / "07-homes.md").write_text("\n".join(out), encoding="utf-8")
    print(by)


if __name__ == "__main__":
    main()
