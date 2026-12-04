# Method log: where the method was unclear, missing a step, or wrong

> Test run of `method/method.md` (Draft v0.1) and `method/data-model.md` (Draft v0.1), stages 1 and 2.
> AI-assisted (Claude), 2026-12-04. Each entry: the section, what happened, and a suggested fix.
> Severity: **H** = blocked or forced a guess that changes results; **M** = had to invent a rule; **L** = wording.

## Stage 1: Sources

1. **H. Phase 1 table, stage 1; "Adapting this for another group".** No rule for *what counts as a source*. I had to
   decide alone: normatively referenced upstream specs whose scope the purpose does not name (W3C DID, VC, CID);
   discussions (dtgwg-cred-tf #40 on delegation); wiki concept pages; meeting notes; unfilled spec templates
   (`dtgwg-agent-names-spec`, `dtgwg-vds-spec`); empty repos; and generated copies (`dtgwg-trust-tasks-tf/SPEC.md` is
   generated from `dtgwg-trust-tasks-spec`). *Fix:* add inclusion and exclusion criteria, and say that the "considered
   and left out" list is a required output, so the stage 1 check ("nothing obvious is missing") has something to check.
2. **H. Stage 0 purpose vs stage 1.** The purpose names a **slice** (two themes); the method has no notion of a slice.
   Stage 1 says "list every source", with no rule for relevance to a slice. *Fix:* add "slice" to stage 0 and a
   relevance test to stage 1 (I used keyword hits plus definitions read).
3. **H. Stage 1, "Pin a version or commit".** No rule for *how* to pin each kind of source: default branch vs
   GitHub Pages vs releases; repos pushed after the pin on another branch (`kswg-keri-specification`); documents with
   no revision ID (the DTG Glossary Google Doc, pinned by its in-document date and a SHA-256 hash); W3C dated URLs;
   a repo with no commit before the cut-off. *Fix:* a pinning table per source type.
4. **M. Stage 1, "Start from the term library".** There is no term library yet (its home is an open question), so the
   first step cannot be done. *Fix:* say what to do when no library exists: start the library files with this run.
5. **M. Stage 1, discovery.** No guidance on *where to look*. What worked: the org repo list, the umbrella README's
   task-force table, spec reference sections, Spec-Up-T `external_specs`, discussion titles, and the wiki page tree
   (this found the DTG Glossary, which is only linked from a discussion and the wiki). *Fix:* a discovery checklist.
6. **M. Stage 1, granularity.** One repo can hold one spec, several documents (`dtgwg-zkp-tf`: guide, requirements,
   drafting rules), or 1,717 specifications (the Trust Tasks registry). The data model has no field for which files
   were read. *Fix:* a `paths` column, or a rule for splitting a repo into several sources.
7. **M. Stage 1, dependencies between sources.** Glossaries copy each other: the KERI suite glossary `tref`s the
   ToIP glossary (for example `delegation`); WOT-terms feeds the KERI glossary; the ToIP glossary credits
   eSSIF-Lab. Agreement between them is not independent. *Fix:* a `derived_from` column, and a note in stage 4.
8. **M. Stage 1, access.** Nothing on sources behind websites, Google Docs, the wiki, binaries (`.pptx`, `.docx`),
   or pending citations (VTI `[STATUS]`, `[TSP]`, `[PCS]`). *Fix:* say to list them as "not reached", and how to pin
   one that can be reached but not versioned.
9. **L. Stage 0 and 1 outputs.** The table puts the purpose "at the top of `sources.md`" and the stage 2 rules "in
   `sources.md` and `priorities.md`"; but `priorities.md` is also the stage 6 output, and the test asked for separate
   notes files. *Fix:* one file per stage, or say which section of which file.
10. **M. Method refers to the earlier DTG run.** `register.csv`, the alignment map, `priorities.md`, `proposal.md` and
    `sources.md` "in this folder" are linked as the worked example, and "Adapting" gives DTG's default impacts.
    A team in another group cannot follow those links from a copied method, and in a blind run they leak the answer
    (I did not open them; I did see DTG's default impacts in the "Adapting" table before deriving mine). *Fix:* make
    the method self-contained, with short inline examples; keep DTG's run as a separate, linked case study.

## Data model (`data-model.md`) as used in stage 1

11. **M. `scope`.** No list of values and no rule for what a scope is. Is DTG one scope, or is each task force one?
    Is the ToIP Main Glossary, which every DTG spec imports, DTG's own layer or another scope? The answer decides
    within-scope vs across-scope treatment. *Fix:* define scope, and add a `role` column (in-scope, across-scope,
    library, reference).
12. **M. `extraction`.** The five values do not cover YAML and JSON-LD (RAHP vocabularies, the VSC registry),
    Docusaurus Markdown with front matter (eSSIF-Lab, WOT-terms), or a text export (Google Doc). Used `manual` or
    `markdown`. Nor does it cover Spec-Up-T's `tref` (an imported definition) as different from `def`. *Fix:* add
    values, and a `kind` column in `terms.csv`.
13. **L. `version`.** Both a document status (Working Draft 0.7.0) and a commit matter. Recorded both in one cell.
    *Fix:* say so in the example.
14. **L. `link`.** "The repository or published version": the published version (GitHub Pages) shows the latest, not
    the pinned commit. Used `tree/<sha>` links. *Fix:* say to link the pinned commit.
15. **L. `licence`.** Mixed licences in one source (ZKP TF: CC BY 4.0 guide, Apache 2.0 repo). *Fix:* allow a list.
16. **L. `date_read`.** Means the day it was read, which may be days after the cut-off; fine, but say the cut-off
    goes in `version`.

## Stage 2: Agree the rules

17. **M. Stage 2, "Agree the labels".** The labels and relations are already fixed in the method, so it is unclear
    what is agreed. In practice what needs agreeing is how to apply them in borderline cases. *Fix:* say "agree how
    to apply the labels", and give the borderline table as a template.
18. **H. Stage 2, impacts.** No guidance on how to derive impacts from the purpose, on a scoring scale, or on how
    impacts become P1–P3 (stage 6 says "score rows against the agreed impacts" only). *Fix:* a short recipe (one
    impact per purpose clause and user group; 0/1/2 scale; P1 rule) as in `02-rules.md`.
19. **M. Editorial vs substantive.** Defined only for phase 2 changes, but stage 2 needs it to compare existing
    definitions in the crosswalk. *Fix:* move the test into phase 1 and extend it (coverage, kind of thing,
    conditions, attribution, testable) as in `02-rules.md` section 5.
20. **H. Order of stages 4 and 5.** Across-scope relations are "relative to the concept as your own scope defines
    it", but within DTG the definitions may disagree, and the anchor (stage 5) comes after the crosswalk (stage 4).
    So which DTG meaning do KERI terms relate to? *Fix:* allow a provisional reference per concept, or anchor first
    for runs that are across scopes.
21. **M. Alignment is per mapping, but read as per concept.** `alignment` sits in `mappings.csv` (one per term), yet
    the labels describe a relation among several sources ("each row's alignment"). A concept with three DTG terms,
    two aligned and one not, has no clear place for that. *Fix:* say whether the label is relative to the concept's
    agreed meaning (per mapping) or summarises the concept (per concept, in `concepts.csv`).
22. **M. Within-scope labels have no broader/narrower.** A DTG term that is a narrower version of another DTG term
    (for example delegation only through an access-control entry, against delegation by credential) has no label;
    I proposed rules in `02-rules.md` section 6. *Fix:* add a note field or a label for specialisation.
23. **L. Glossary state.** "Within your own scope: *Current*, *Out of date*, *Missing*, *Retire*", against which
    glossary? DTG has no Spec-Up-T glossary, only a January 2026 Google Doc. *Fix:* say that stage 1 names the
    reference glossary.
24. **L. "Extra columns".** The method allows extra columns but the data model gives no place for them or rule for
    where they go. *Fix:* say "append after the base columns; list them in the stage 2 note".
25. **L. Who checks.** Stage 1 and 2 checks name "the working group", but not who in it, or the criteria. *Fix:*
    name a reviewer role (term steward) and a checklist.

## Stage 1, revisited after the review

26. **H. Pinning by commit date lets in late merges.** `git log --until=<cut-off>` on `main` uses committer dates,
    so a commit written before the cut-off but merged after it (RAHP `e1c8035`, PR #66, merged 2026-12-02) passed.
    *Fix:* pin to "the commit `main` pointed to at the cut-off" (first-parent history, or the PR merge time), and run
    a check such as `scripts/check_pins_merged.sh`.
27. **L. Sources supplied by the reviewer.** The white paper arrived as a text copy with no anchors, no licence and
    7.7 MB of inline images. The method has no row for "copy supplied by a reviewer". *Fix:* allow it, record who
    supplied it and its hash, and link to the publisher's page.

## Stage 3: Extract

28. **H. No rule for sources without a glossary.** Half the DTG sources (task-force outputs, registry, baseline,
    white paper) have no definitions, only use. The method says "extract terms" but not how to choose a quote from
    body text. I used: defining sentence, else first requirement sentence, else first use, then hand review.
    *Fix:* add this order, and say that hand-picked quotes are allowed if each is checked against the pin.
29. **M. Extraction kinds are missing.** Spec-Up-T, ReSpec and Markdown are covered; YAML (RAHP), front matter
    (Trust Tasks registry party roles: 63 rows) and plain-text exports (Google Doc) are not. *Fix:* list `field`
    and `body` kinds and say what a row from a data file quotes.
30. **M. Spec-Up-T quirks.** Wrapped `~` lines; a first paragraph in another sense (ToIP `delegation`); trefs leave
    the KERI specs with no local text. *Fix:* a note in the method on parsing, and "for a tref, quote the body use".
31. **M. Public safety in quotes.** Body search returned sentences naming people (acknowledgements, personas).
    *Fix:* a public-safety check at stage 3, not only at publication.
32. **M. One-hop neighbours.** The method asks for neighbours but not whether they are crosswalked. 20 extracted;
    most were left unmapped (66 terms unmapped in all, listed in `notes/04-unmapped-terms.txt`). *Fix:* say that
    neighbours are context, mapped only where they bear on a slice concept.
33. **L. Long definitions.** No length rule; I cut at 600 characters at a sentence boundary with ` […]`. *Fix:* set
    a limit, and require the link to carry the full text.
34. **L. Normative sections.** `req_count` needs to know which sections are normative; Spec-Up-T has no marker, so
    I used "This section is informative". *Fix:* define the count in the method.

## Stage 4: Crosswalk

35. **H. Stage 4 before stage 5 (follows item 20).** Handled by a provisional `dtg_reference` per concept, `open`
    where DTG's sources disagree or define each other in a circle (13 of 43 concepts). Within-DTG labels are then
    given against the reading most sources share; across-scope relations against the same reading, weaker relation
    when in doubt; confidence low or medium. *Fix:* make "provisional reference" part of stage 4, and add a stage 5
    step "re-check every relation on a concept whose anchor changed".
36. **H. No label for "different words and a substantive difference".** The four within-scope labels cover same
    word/different meaning and different words/same meaning, not different words/different meaning (for example
    Credentials' `vtc-member` against VTI's `member`; RAHP's `machine agent` against the baseline's `AI agent`).
    I used *Similar, different words* with `difference` = substantive. *Fix:* add a label, or make `difference`
    a base column.
37. **M. One term, several concepts.** A term can map to more than one concept with different labels (VTI
    `approver`; KERI `issuee`). The data model allows it but the HTML and SKOS views must show it per mapping.
    *Fix:* say so in `data-model.md`.
38. **M. "No counterpart" needs a row.** To record "searched, none found" I used a mapping with an empty term
    (`keri-suite-glossary:`). The data model has no way to say a scope was searched. *Fix:* allow a term_id of
    `<source_id>:` or a `searched_scopes` column on concepts.
39. **M. False friends.** KERI `operator` and KERI `delegation` share a word with DTG but are not related. The
    relations have no "false friend"; *No counterpart* on a named term is my workaround. *Fix:* a note value
    `false friend`, exported to SKOS as nothing.
40. **M. Direction of Broader/Narrower.** The method does not say which way the relation reads. I read it from
    the DTG concept to the other term (as SKOS `broadMatch`: the other is broader). *Fix:* state the direction.
41. **L. Concept granularity.** Nothing says when two DTG terms are one concept with a conflict, or two concepts
    (ACE `subject` against credential `subject`: I made two). *Fix:* "one concept per meaning; one word with two
    meanings is two concepts, cross-referenced".

## Stage 5: Anchor

42. **M. "Agreed" has no owner.** Stage 5 asks for terms "agreed" or "open", but in a blind run only the sources
    can agree. I marked "agreed-by-sources". *Fix:* two states: agreed-by-sources and agreed-by-WG.

## Stage 6: Prioritise

43. **M. Requirement-sentence count is lopsided.** VTI has far more requirement sentences than other specs, so the
    P1 test ("in at least one requirement sentence") is almost always met and P1 is large (19 of 43). *Fix:* use
    conflicts (*Same word, different meaning*) as a second key, or cap P1.
44. **M. Responsibility edge cases drop to P2.** Guardian and custodial control score 2 on I3 but have no
    requirement sentence yet, so the agreed rule makes them P2. *Fix:* let the working group raise a concept by
    decision, recorded in `notes`.

## Stage 7 and 8

45. **L. Owner is a person or a group?** Public safety rules out names; I used group names. *Fix:* say "group".
46. **L. Pipeline order.** `crosswalk.py` rewrites `concepts.csv`, so `prioritise.py` and `homes.py` must run after
    it. *Fix:* keep judgements (impacts, owner, action) in one place, or document the order.
47. **L. SKOS has no place for within-scope labels.** Exported as a local property `x:alignment`; the namespace is
    a placeholder. *Fix:* name the namespace and properties in the method.
