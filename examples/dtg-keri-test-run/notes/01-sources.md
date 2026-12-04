# Stage 1: Sources

> Draft for the working group's check, 2026-12-04. AI-assisted (Claude), not yet reviewed by
> [@NickyHickman](https://github.com/NickyHickman).
> Data: [`../data/sources.csv`](../data/sources.csv) (built by `scripts/build_sources_csv.py`).
> Pins: `scripts/pin_dtg_commits.sh` (DTG repos, last commit on `main` on or before 2026-12-01T12:00Z),
> `scripts/clone_pinned.sh` (clones at the pinned commit into `sources/`), `scripts/fetch_web_sources.sh`
> (Google Doc export and W3C pages, with hashes).

## How the list was found

1. `gh repo list trustoverip --limit 300` (122 repos), filtered by `dtgwg-`, `kswg-`, `kerisuite`, `ctwg-`, glossary
   and terminology names; then every non-archived repo name was read by eye.
2. The `dtgwg-general` README (the umbrella index): its task-force table, its note that "the umbrella spec for the
   entire DTG suite is the [VTI specification]", and its LF Decentralized Trust Labs table.
3. The normative and informative reference sections of the VTI, Credentials, Trust Tasks and ZKP specifications, and
   the `external_specs` in each Spec-Up-T `specs.json` (every DTG spec imports `ToIP_Glossary`; ZKP also `DTG_CRED`;
   the KERI specs import `kerisuite-glossary`, the ToIP glossaries and a vLEI glossary).
4. Discussion titles (titles only) in the DTG repos, filtered for terminology words. This found the DTG Glossary
   (dtgwg-cred-tf Discussion #21 points to a ToIP wiki page and a Google Doc).
5. The ToIP wiki (Confluence) page tree under the DTGWG home page (titles only), through its public REST API.
6. `gh repo list WebOfTrust` for KERI terms and specification repos.

## Sources in (25)

> **Updated at stage 3 (2026-12-04), after the human review of stages 1 and 2:** the First Person Project white paper V2.0 was added as `dtg-fpp-white-paper` (dtg scope, in-scope, published white paper; text copy supplied by the reviewer, dated 2026-11-03, no anchors and no licence statement in the copy); `dtg-rahp-toolkit` was re-pinned from `e1c8035` to `a8f0e5a` (2026-11-27), because `e1c8035` reached `main` only on 2026-12-02, after the cut-off (found with `scripts/check_pins_merged.sh`); the ToIP Main Glossary is treated as a separate scope (library), not part of DTG; the three W3C sources stay, as reference only.

### DTG scope: specifications

| ID | Why it is in |
|---|---|
| `dtg-vti-spec` | The umbrella specification; defines `principal`, `delegate`, `operator`, `subject`, `member`, `recovery custodian`, `threshold custodian` and other actor and entity terms; 48 term files. |
| `dtg-cred-spec` | Defines `entity`, `persona`, `DTG node`, the delegation (VDC) and authority (VAC) credentials; 51 term files plus a design note on delegation. |
| `dtg-trust-tasks-spec` | Defines `party`, `producer`, `consumer`, and the parties of a Trust Task; normatively referenced by VTI and Credentials. |
| `dtg-trust-tasks-registry` | The individual Trust Task specifications (1,717 `spec.md` files under `specs/`) declare parties (`issuer`, `recipient`) and many act-for operations (ACL grants, VTA and VTC tasks). Body text and front matter only; the TF's `SPEC.md` is excluded as a generated copy of `dtg-trust-tasks-spec`. |
| `dtg-zkp-spec` | Defines roles (`g-role-constructor`, `-maintainer`, `-requester`, `-runner`, `-registry-verifier`) and uses `principal`. |

### DTG scope: task-force outputs, papers, tools, glossary

| ID | Why it is in |
|---|---|
| `dtg-zkp-tf` | Implementation Guide, Proof of Liveness Requirements v0.4 (cited by the ZKP spec) and Drafting Rules; uses `principal` and accountability language. |
| `dtg-vsc-registry` | The predicate and purpose registry the Credentials spec references normatively (`endorses`, `witnessed`, `vetted`, purposes). |
| `dtg-htx-taxonomy` | The HTX Task Force's "shared vocabulary" deliverable (D1 taxonomy, D2 pattern catalogue): the human side of acting and consenting. |
| `dtg-rahp-toolkit` | RAHP's controlled vocabularies, data model and personas: the assessors' own words for actors, harms and who is responsible. RAHP assessors are a named user of the map. |
| `dtg-architecture-baseline` | The group's architecture paper, whose "Layer I: Actors and Entities" and "Three modes of control" are the entity model; plus the umbrella README's definitions of DTG and VTI. |
| `dtg-glossary-gdoc` | The DTG Glossary working draft (dated 2026-01-24), the group's own earlier glossary. Linked from the ToIP wiki page "DTG Glossary" (version 1, 2026-01-07), which only points to it. |

### Existing glossaries (term library candidates)

| ID | Why it is in |
|---|---|
| `toip-main-glossary` | Imported by every DTG spec as `ToIP_Glossary`; defines `entity`, `party`, `actor`, `principal`, `delegation`, `guardian`, `legal entity`, `thing` and more. |
| `toip-general-glossary` | Cited by VTI (informative) and imported by the Main and KERI glossaries; generic IT terms, low expected yield. |
| `essif-lab-framework` | Named in the method's term library; its patterns (party-actor-action, mandates-delegation-hiring, guardianship, party representation) are the origin of several ToIP definitions. |

### KERI suite scope

| ID | Why it is in |
|---|---|
| `keri-spec` | KERI v1.1: defines `controller`; delegation of identifiers (delegator, delegate) in the body text. |
| `keri-acdc-spec` | ACDC v1.1: defines `issuer` and `issuee`; uses delegation in the body text. Extract only from the files `specs.json` builds; the repo also holds `spec_old.md` and `spec_after_old.md`. |
| `keri-cesr-spec` | CESR v1.1: part of the suite; low expected yield (encoding), included so the suite is complete. |
| `keri-did-webs` | did:webs v0.10.3: the bridge between KERI and DIDs, and normatively referenced by VTI (`[DID-WEBS]`). |
| `keri-dossier-spec` | Verifiable Dossiers v0.7: a KSWG specification about a party assembling and attesting evidence; low expected yield for the slice. |
| `keri-suite-glossary` | The KSWG glossary (Spec-Up-T), imported by the KSWG specifications. Note: many entries are `tref`s to the ToIP Main Glossary (for example `delegation`). |
| `keri-wot-terms` | The WebOfTrust KERI glossary (562 entries), which feeds the KSWG glossary and Kerific; the KSWG glossary links to it as the "extended KERI glossary". Use it where the KSWG glossary is thin or a `tref`. |

### W3C: upstream specifications that the DTG specifications bind normatively

| ID | Why it is in |
|---|---|
| `w3c-did-1.0` | Normative for VTI, Credentials and Trust Tasks; defines `DID controller`, `DID subject`. |
| `w3c-vcdm-2.0` | Normative for Credentials; defines `holder`, `issuer`, `subject`, `entity`. |
| `w3c-cid-1.0` | Normative for VTI and Credentials; defines `controller` of a controlled identifier. |

These three are not named in the purpose. They are in as **reference** sources: the DTG specifications use their terms
without redefining them, so the meaning a DTG requirement sentence carries comes from them, and KERI's `controller` has
to be compared with that meaning. **Human check needed:** keep them as reference-only (no relations recorded) or drop
them.

## Considered and left out

| Candidate | Why left out |
|---|---|
| `dtgwg-agent-names-spec`, `dtgwg-vds-spec` | Unfilled ToIP specification templates at the cut-off (placeholder body; two example terms). |
| `dtgwg-agent-names-tf`, `dtgwg-vds-tf` | README only, pointing to Confluence. |
| `dtgwg-rcards-tf`, `dtgwg-ux-tf` | Empty repositories. |
| `dtgwg-cred-tf` | README points to `dtgwg-cred-spec`; `use_cases.md` and `witnessed_vrc_flow.md` have no slice terms (no hits for delegation, on behalf of, principal, guardian). Superseded v0.3 draft not used. |
| `dtgwg-trust-tasks-tf/SPEC.md` | Generated copy of `dtg-trust-tasks-spec` at the same commit (`26597aa`). |
| `dtgwg-trust-tasks-tf` client libraries (Go, Dart, Rust) | Code, not definitions. |
| `kswg-main-glossary` | Empty repository. |
| Archived ToIP KERI repos (`tswg-oobi-`, `-ipex-`, `-ptel-`, `-said-`, `-cesr-proof-specification`, `keri`, `acdc`) | Archived; superseded by the `kswg-*` repos. |
| WebOfTrust `ietf-*` drafts | Parallel IETF drafts of the KSWG specifications; the ToIP KSWG versions were chosen as the KERI suite's sources. Human check: confirm. |
| vLEI Ecosystem Governance Framework (WebOfTrust `vLEI`, `trustoverip/vLEI-EGF-*`) and the vLEI glossary imported by the ToIP and KERI glossaries | GLEIF's governance framework built on KERI, not the KERI suite itself. **Strong candidate:** its Official Organizational Role and Engagement Context Role are exactly "acting for a legal entity". Human decision needed. |
| ToIP Technology Architecture Specification (`tswg-tech-architecture-spec`, `TechArch`) | The DTG README says DTG "builds on" it, but its actor and entity terms are in the ToIP Main Glossary. |
| ToIP Governance Metamodel Specification (PDF, and `egwg-governance-metamodel`) | Cited informatively by three DTG specs; its terms (`governed party`, `governing authority`) are in the Main Glossary. Candidate if the "under what grant" theme needs it. |
| Trust Spanning Protocol (`tswg-tsp-specification`) | VTI cites `[TSP]` as *(pending)*; not yet bound. |
| ToIP AIM WG `aimwg-agent-fiduciary-duties`, `aimwg-trust-enabled-agents` | About agents acting for principals, but a different ToIP scope, and no DTG source cites them. Candidates for a later across-scope run. |
| DIF Well-Known DID Configuration, W3C Data Integrity, VC-COND, ZCAP-LD, UCAN, A2A AgentCard | Referenced by DTG specs, but for mechanisms, not for slice terms. ZCAP-LD and UCAN (delegation of capabilities) are cited informatively by Credentials; candidates if the "under what grant" theme needs them. |
| OpenVTC implementations (`dtg-credentials`, `openvtc`, `verifiable-trust-infrastructure`) | LF Decentralized Trust Labs code, not DTGWG deliverables. |
| Discussions, including dtgwg-cred-tf #40 "Delegation as a case study in the design-time window", dtgwg-general #21 (Verifiable Agent Relationship Architecture), #25 (agenthood), #32 | Discussions are not sources under the method. #40's proposal is kept in `dtgwg-cred-spec/design-notes/delegation-design-time-window.md` (in `dtg-cred-spec`), which says it "does not describe the credential the specification defines": treat its terms as non-normative. Human check: is a proposal discussion like #21 a "paper"? |
| ToIP wiki (Confluence) pages "Personhood Credentials (PHCs)", "Verifiable Relationship Credentials (VRCs)", "Privacy-Preserving Personas" (all 2025-09-24) | Early concept pages, reachable but not read; likely superseded by `dtg-cred-spec`. Candidate if `persona` needs history. |
| ToIP wiki "D1 Shared HTX Taxonomy (Draft)" (2026-11-13) | The GitHub version (`dtg-htx-taxonomy`) was used; the wiki draft may differ. |
| Meeting notes (ToIP wiki) | Not definitions. |
| RAHP `archive/` (legacy spreadsheets and a .docx) | Archived. |

## Believed to exist but not reached or not retrieved

- **HTX research Google Doc** linked from `dtgwg-htx-tf/docs/references.md` (not retrieved; a Google Doc with no
  pinnable version).
- **HTX D4, TADAL concept paper** ("Trust-Aware Disclosure and Agency Layer"): listed as a deliverable, no public
  location found.
- **HTX `ux_framework_20260819_2.pptx`** in the HTX repo: binary, not read.
- **First Person Project white paper** (firstperson.network): now IN as `dtg-fpp-white-paper` (reviewer decision at
  stage 2; V2.0 text copy supplied by the reviewer).
- The three HTX items above stay out (reviewer decision at stage 2): not reached, so not in `sources.csv`.
- **VTI pending references**: `[STATUS]`, `[TSP]`, `[PCS]`, `[COMPOSITION-EVIDENCE]` have no fixed citation yet.
- **DTG Glossary Google Doc**: reached through its public text export, but Google Docs has no public revision ID, so it
  cannot be pinned to the 2026-12-01 cut-off. Pinned instead by the date in the document (2026-01-24) and a SHA-256
  hash of the export.

## Found and not read (blind-run rule)

- `trustoverip/vti-glossary`: created 2026-12-04, after the cut-off, with no description. It may hold or derive from
  earlier terminology work. Not opened.
- `dtgwg-general` Discussions #37 ("Terminology alignment across the DTG specs: a register, priorities and a
  proposal") and #34 ("Terminology proposal: trust agents"): their titles appeared in a title listing of discussions.
  Not opened.
- The `terminology/` folder of `dtgwg-general`: not present at the pinned commit (`610df66`, 2026-09-25); later
  commits were not looked at.
- ToIP wiki meeting notes of 2026-12-01 and 2026-12-02: titles seen in the page tree; not opened.

## Version notes

- `dtgwg-general` was last changed on `main` on 2026-09-25 before the cut-off; its later commits fall after it.
- `kswg-keri-specification` and `kerisuite-glossary` were pushed after their pinned commit, on branches other than
  the default; the pin is the default branch. The published GitHub Pages version may differ from the pin.
- Document status numbers (for example "Working Draft 0.7.0") are recorded with the commit, because both matter for
  conformance.
