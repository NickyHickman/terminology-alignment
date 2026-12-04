# Stage 2: Agree the rules

> Draft for human agreement, 2026-12-04. AI-assisted (Claude), not yet reviewed by
> [@NickyHickman](https://github.com/NickyHickman). Nothing has been scored. Every rule below is a proposal.

## 1. Scopes in this run

| Scope | Sources | Case |
|---|---|---|
| `dtg` | the 11 `dtg-*` sources | **Within scope.** A difference in meaning is a conflict to resolve. |
| `keri` | the 7 `keri-*` sources | **Across scopes.** Record how each term relates to the DTG concept. KERI's words are not changed. |
| `toip`, `essif-lab` | ToIP Main and General glossaries, eSSIF-Lab | **Term library.** The DTG specs import the ToIP glossary, so a DTG term that `tref`s or links to it is treated as adopting it. Recorded as relations (they are other scopes) but used first when proposing a DTG definition (reuse before inventing). |
| `w3c` | DID 1.0, VCDM 2.0, CID 1.0 | **Reference only** (if kept, see `01-sources.md`). Used to tell what an undefined DTG term means; relations recorded only where a DTG or KERI term rests on them. |

Proposal to agree: the ToIP Main Glossary is a separate scope, not part of DTG's, even though every DTG spec imports
it. If the group decides it is DTG's own glossary layer, its rows move to the within-scope case.

## 2. In the slice or not

A term is in the slice if its definition, or its use in a requirement sentence, says any of:
- **Acting for others:** who acts, for whom, under what grant, with what limits, and who is responsible
  (for example principal, agent, delegate, delegator, delegation, authority, mandate, guardian, custodian, operator,
  controller, on behalf of, in the name of, consent, revocation of a grant).
- **The entity model:** what kinds of things exist, and which of them can act, hold identifiers or bear
  responsibility (for example entity, party, actor, person, natural person, organisation, legal entity, thing, device,
  software or AI agent, community, member, persona, node, role, subject).

Plus one hop: a term that a slice definition depends on (`[[ref: ...]]` or a link) is extracted, and marked as a
neighbour, so the crosswalk can see what the definition rests on. Neighbours are not prioritised unless they turn out
to carry the difference.

## 3. Impacts of divergence (to set priorities)

Derived from the purpose (`00-purpose.md`) and its four groups of users.

| ID | Impact | From the purpose | Applies to |
|---|---|---|---|
| **I1** | **Conformance and assurance testing.** Two DTG specs would make a requirement sentence mean different things, so one test cannot check both, or a component can conform to one and break the other. | "requirement sentences can be tested the same way in each specification"; RAHP assessors | Within DTG |
| **I2** | **Component interoperability.** The term names something that crosses an interface between DTG components (a credential field, a Trust Task party, an ACL subject, a VTA's principal), so a mismatch breaks the exchange or the authorisation decision. | "the components interoperate"; implementers building DTG components | Within DTG |
| **I3** | **Responsibility and attribution.** A mismatch changes who is taken to have acted, on whose authority, or who is answerable: a delegate's act attributed to the wrong party, authority widened by a grant, or a harm with no accountable party. This is the impact the slice exists for. | "who is responsible"; "which of them can ... bear responsibility"; RAHP assessors | Both |
| **I4** | **Cross-stack mapping (DTG and KERI).** An implementer working across both stacks would map a KERI term to the wrong DTG term (for example taking KERI `controller` or KERI delegation for DTG's), and build a wrong bridge. | "so that implementers can work across both stacks" | Across scopes |
| **I5** | **One reference for developers.** Readers meet the same idea under different words, or the same word for different ideas, without a conformance effect. | "developers have one reference for what each term means" | Both |

**Scoring (for stage 6, agreed now):** each concept gets 0, 1 or 2 against each impact
(0 = no effect, 1 = possible, 2 = shown by a quoted requirement sentence, field or definition). Also record the count
of requirement sentences (MUST, MUST NOT, REQUIRED, SHALL, SHOULD, SHOULD NOT, RECOMMENDED, MAY, OPTIONAL, in upper
case) in DTG normative sections that use the term.

| Priority | Rule |
|---|---|
| **P1** | 2 on I1, I2 or I3, **and** the term is in at least one DTG requirement sentence; or 2 on I4 for a term at the DTG–KERI interface (identifiers, controllers, delegation) |
| **P2** | Any other 2, or 1 on I1 or I3 |
| **P3** | Everything else (I5 only, or neighbours) |

Anchor terms (stage 5) are listed separately and are not given a priority; they come first in any case.

## 4. Extra columns

The four CSV files keep the columns of `data-model.md`. The run adds these, at the end of each row, so the base
columns stay unchanged. To agree:

| File | Column | Holds | Why |
|---|---|---|---|
| `sources.csv` | `role` | `in-scope`, `across-scope`, `library` or `reference` | The case (section 1) is a property of the source, and the scope name alone does not say it. |
| `sources.csv` | `paths` | The files or folders read in the repo | Several sources are one folder of a larger repo, or exclude old files (`spec_old.md`). |
| `sources.csv` | `derived_from` | The `source_id` a source copies or feeds from | `kerisuite-glossary` `tref`s the ToIP glossary; WOT-terms feeds `kerisuite-glossary`; so agreement between them is not independent evidence. |
| `sources.csv` | `maturity` | For example Working Draft, REC, proposed guidance, concept draft | A Working Draft definition weighs less than an agreed one when choosing a home. (The status is also in `version` now.) |
| `terms.csv` | `kind` | `def`, `tref` (imported), `xref` (linked), `body` (used in text, not defined), `field` (a JSON or YAML property name) | Imports are adoption, not a second definition; body uses need a different check. |
| `terms.csv` | `section` | The heading the term appears under, and `normative` or `informative` | I1 counts only normative text. |
| `terms.csv` | `req_count` | Number of requirement sentences using the term | Priority rule above. |
| `terms.csv` | `theme` | `acting-for`, `entity-model` or `neighbour` | The slice. |
| `concepts.csv` | `theme` | As above | Filters in the map. |
| `concepts.csv` | `impacts` | For example `I1=2;I2=1;I3=2;I4=0;I5=1` | Shows why a priority was given. |
| `concepts.csv` | `dtg_reference` | The `term_id` used as DTG's meaning when recording KERI relations, or `open` | See section 6. |
| `mappings.csv` | `difference` | `none`, `editorial` or `substantive` | Section 5. |
| `mappings.csv` | `confidence` | `high`, `medium` or `low` | Flags the rows owners should check first. |
| `mappings.csv` | `checked_by` | GitHub handle, or `not yet reviewed` | The method's "people decide"; AI-drafted rows stay `not yet reviewed`. |

## 5. Editorial or substantive (when comparing two DTG definitions)

The method defines this only for changes (phase 2). For the crosswalk, compare two quoted definitions of one concept
and call the difference **substantive** if any of these differ:

1. **What it covers.** One includes things the other leaves out (for example persons only, against persons,
   organisations and software agents).
2. **What kind of thing it is.** Entity, role, identifier, credential, relationship or act (for example `delegate` as
   a party, against delegation as a credential, against delegation as an access-control entry).
3. **Conditions.** Who grants, whether consent or acceptance is needed, bounds on scope, time or depth, revocability,
   whether authority is derived from or independent of the principal's.
4. **Attribution.** Whose act it counts as, and who is answerable.
5. **Anything a conformance test could check:** a field, a value, a required step, or the subject of a MUST.

It is **editorial** if only these differ: wording, spelling (British and American), capitals, singular and plural,
abbreviation against full form, examples that do not widen or narrow the meaning, links, and notes that explain
without adding a condition.

If in doubt, substantive (as the method says for changes).

## 6. Alignment labels within DTG: borderline cases

| Case | Label |
|---|---|
| Same term, only editorial differences | *Aligned* (note the editorial ones) |
| A DTG spec imports the term (`tref`, or a link to the ToIP glossary) and its body uses it the same way | *Aligned*, `kind` = `tref` or `xref` |
| A DTG spec imports the term but its body uses it differently | *Same word, different meaning*; quote the body sentence |
| Different terms for one concept, only editorial differences | *Similar, different words* |
| Same term, substantive difference | *Same word, different meaning* |
| One spec's term is an explicit specialisation of another's ("an X that ...") | *Aligned*, note "specialisation of" |
| Both specs use the **unqualified** term, with one narrower than the other | *Same word, different meaning*: a test of "X" would differ |
| Defined in one source only, used in others' body text consistently | *Aligned*, `kind` = `body` for the others |
| Defined in one source only, not used elsewhere | *One source only* |
| A term defined only in a non-normative source (design note, TF paper, HTX, RAHP) that differs from a spec | Recorded; difference noted; counts for I5 and I3, but not for I1 unless a spec relies on it |
| The DTG Glossary (Google Doc, January 2026) differs from a current spec | Recorded as *Same word, different meaning*; `glossary_state` of the concept is *Out of date* if the spec is newer and the WG has not said otherwise |

**Concepts, not spellings.** Split a concept when two sources use one word for two ideas, so that each DTG term
maps to the concept it means. A term may map to two concepts if it really covers both.

## 7. Relations across scopes: borderline cases

Relations are stated from the DTG concept to the other scope's term: "KERI term is *Broader* than the DTG concept".

| Case | Relation |
|---|---|
| Same kind of thing, same coverage, same conditions, and either could replace the other in both scopes' requirement sentences | *Exact match* (rare; needs two reviewers) |
| Same kind of thing and core meaning; conditions or coverage differ in ways that are noted | *Close match* |
| Same kind of thing; one covers strictly more | *Broader* or *Narrower* |
| Different kind of thing that is connected (for example KERI `controller` of an AID's keys, against DTG `principal` represented by a VTA; KERI delegation of an identifier, against DTG delegation to act in another's name) | *Related* |
| Same spelling, different kind of thing | *Related* at most; never a match because the word is the same |
| No KERI term found after searching the KSWG glossary, WOT-terms and the body text of the KSWG specs | *No counterpart*; note where you looked |
| The KERI term is a `tref` of the ToIP glossary | Compare the KERI specs' **body use**, not only the imported definition |

When in doubt choose the weaker relation (*Related* or *Close match*), as the method says.

**Which DTG meaning to compare against.** If DTG's sources agree, the concept's meaning. If they disagree, and the
anchor (stage 5) is not yet agreed, record the KERI relation against each DTG concept the split produced, set
`dtg_reference` to `open`, and mark the row `confidence` = `low`.

## 8. Glossary state and owner (stage 7 only)

Glossary state compares the concept with the DTG Glossary (Google Doc) as the existing DTG glossary, because no
DTG Spec-Up-T glossary exists. **To agree:** is that the right "existing glossary", or should the ToIP Main Glossary
be used for terms DTG imports?

## 9. Open questions for the working group

1. Keep the W3C sources as reference-only, or drop them?
2. Add the vLEI governance framework as a KERI-side source for "acting for a legal entity"?
3. Is the ToIP Main Glossary DTG's own layer (within scope) or a separate scope?
4. Are the impact scores and the P1 rule right, and is I3 (responsibility) to rank with I1?
5. Who checks each DTG source's column in stage 4 (the owners: VTI, Credentials, Trust Tasks, ZKP, HTX, RAHP editors)?
