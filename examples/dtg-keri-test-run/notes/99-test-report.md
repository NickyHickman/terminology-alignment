# Test report: the terminology alignment method on the DTG acting-for and entity-model slice

> AI-assisted (Claude), 2026-12-04. Blind run: no earlier DTG terminology work was read (see `01-sources.md`,
> "Found and not read"). Every judgement is AI-drafted and marked `not yet reviewed`.
> Nothing was published or posted; all outputs are local.

## Results

| | Count |
|---|---|
| Sources | 25 (12 DTG in-scope, 3 ToIP/eSSIF-Lab library, 7 KERI across-scope, 3 W3C reference) |
| Terms extracted (`data/terms.csv`) | 455 (def 262, body 109, field 68, tref 16); 389 mapped, 66 unmapped |
| Concepts (`data/concepts.csv`) | 43; DTG meaning `open` for 13 |
| Mappings (`data/mappings.csv`) | 409: within DTG 212 (Aligned 151, Same word different meaning 37, Similar different words 18, One source only 6); across scopes 197 (Related 85, Close 57, Narrower 29, No counterpart 15, Broader 11, Exact 0) |
| Priorities | P1 19, P2 19, P3 5 |
| Anchor | entity, party, principal, delegation, authority (open); acting under granted authority, controller, VTA (agreed-by-sources) |
| Outputs | `out/register.csv` (409 rows), `out/alignment-map.html` (self-contained, filters, no external requests), `out/skos.ttl` (2,961 triples, parses with rdflib) |

Pipeline: `scripts/extract_all.py` → `crosswalk.py` → `prioritise.py` → `homes.py` → `build.py`.

## Time and effort by stage

Wall-clock times come from file timestamps on 2026-12-04 and are approximate; effort is the share of the work.

| Stage | Approx. time | Effort | Notes |
|---|---|---|---|
| 0–1 Purpose and sources | ~35 min (round 1) | High | Discovery across 3 GitHub orgs, the wiki and the web; pinning 20 repos; the pin-date bug |
| 2 Rules | ~10 min (round 1) | Medium | Impacts and scoring had to be invented (method gives none) |
| 3 Extract | ~25 min | **Highest** | Five extractors; body-text quote selection and 48 exclusions by eye; 19 manual quotes |
| 4 Crosswalk | ~15 min | **High** | 409 judgements; reading every DTG and KERI quote side by side |
| 5 Anchor | ~5 min | Low | Fell out of the crosswalk conflicts |
| 6 Prioritise | ~5 min | Low | Mechanical once impacts were scored in stage 4 |
| 7 Homes | ~5 min | Low | Draft actions only |
| 8 Publish (local) | ~10 min | Medium | Build script, HTML filters, SKOS, parse checks |

## What was hard

1. **Sources without definitions.** Most DTG outputs other than VTI and Credentials only *use* the slice words.
   Picking a fair quote from body text was the slowest and least repeatable step.
2. **KERI specs tref everything.** Their own text is the body use, so KERI relations rest on reading the specs, not
   the glossary.
3. **Ordering of stages 4 and 5.** Cross-scope relations need a DTG meaning that stage 5 has not fixed yet.
4. **Label gaps.** No within-scope label for "different words, different meaning", no "false friend", no way to
   record "searched, none found".
5. **Pinning.** Commit-date pinning let in a commit merged after the cut-off; caught by a merge-time check.

## Key findings for DTG (not yet reviewed)

- **Principal** has four DTG readings (VTI: whoever a VTA represents, including software agents; white paper:
  ultimate controller who bears responsibility; VSC: data subject; Trust Tasks registry: authenticated caller).
- **Delegation**: VTI says "expressed as an access control entry and by no other means"; Credentials expresses it as
  a VDC that "expresses delegation, not authority". KERI's delegation is identifier delegation, a false friend.
- **Entity/party**: defined in a circle in DTG, and wider than the ToIP glossary DTG imports (ToIP: a thing
  "cannot be a party").
- **Authority** is used in 145 VTI requirement sentences and defined nowhere in DTG.
- The DTG Glossary (Google Doc, January 2026) is out of date against Credentials for 7 concepts.

## Method log, summarised by section, with suggested fixes

Full text in `method-log.md` (47 items; H = high, M = medium, L = low).

| Section | Items | Summary | Suggested fix |
|---|---|---|---|
| Stage 0–1 Sources | 1–10, 26–27 | No rule for what counts as a source, how to pin each kind, where to look, granularity, dependencies between glossaries, access (wiki, Google Docs, binaries); the method cites the earlier DTG run's files; commit-date pinning admits late merges; reviewer-supplied copies. | Source checklist with a slice notion; pin "what `main` pointed to at the cut-off" and check merge times; allow supplied copies with a hash; remove references to the earlier run's outputs. |
| Data model | 11–16, 24, 37–38 | `scope`, `extraction`, `version`, `link`, `licence`, `date_read` under-specified; no place for extra columns; a term may map to several concepts; no way to record "searched, none found". | List allowed values; "append extra columns after the base ones"; allow `<source_id>:` or a `searched_scopes` column. |
| Stage 2 Rules | 17–25 | Labels are fixed, so what is agreed is how to apply them; no recipe for impacts or P1–P3; editorial/substantive defined too late; alignment per mapping vs per concept; no within-scope specialisation label; which glossary is "the" glossary; who checks. | Borderline-case template; impact recipe (0/1/2, P1 rule); move editorial/substantive test into phase 1; name a term-steward reviewer. |
| Stage 3 Extract | 28–34 | No rule for quoting body text; missing kinds (YAML, front matter, text exports); Spec-Up-T parsing quirks; public safety of quotes; neighbours' role; truncation; what is normative for `req_count`. | Quote-selection order (defining → requirement → first use, then hand review); add `field`/`body` kinds; public-safety check at stage 3; neighbours are context only; define `req_count`. |
| Stage 4 Crosswalk | 20, 35–41 | Stage 4 needs stage 5's answer; label gap for different words and different meaning; false friends; direction of Broader/Narrower; concept granularity. | Provisional `dtg_reference` (or `open`) at stage 4 and a re-check step at stage 5; add a label or make `difference` a base column; a `false friend` note; state the relation direction; "one concept per meaning". |
| Stage 5 Anchor | 42 | "Agreed" has no owner in a blind run. | Two states: agreed-by-sources, agreed-by-WG. |
| Stage 6 Prioritise | 43–44 | VTI's many requirement sentences make P1 large; responsibility edge cases (guardian, custodial control) fall to P2. | Use conflicts as a second key or cap P1; let the WG raise a concept by recorded decision. |
| Stage 7–8 | 45–47 | Owner as person or group; pipeline order; SKOS has no property for within-scope labels. | "Owner is a group"; one place for judgements or a documented order; name the namespace and properties. |

## Not done

- Nothing posted or published (as instructed). `method/method.md` and `data-model.md` unchanged.
- No human has reviewed stages 3–8. The 13 `open` concepts need working-group decisions before the relations on
  them can be confirmed.
