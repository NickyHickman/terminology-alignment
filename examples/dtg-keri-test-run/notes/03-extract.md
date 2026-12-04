# Stage 3: Extract

> AI-assisted (Claude), 2026-12-04. Extraction is mechanical plus 19 quotes chosen by hand; the choice of body-text
> quotes is AI-drafted and not yet reviewed by [@NickyHickman](https://github.com/NickyHickman).

Output: `data/terms.csv`, **455 rows** from 25 sources (base columns of `data-model.md`, then `kind`, `section`,
`req_count`, `theme`). Every row quotes the source at its pinned version and links to the exact file and line (or the
W3C fragment). The white paper copy has no anchors, so its rows link to the white paper page only.

## How (scripts in `scripts/`, run `python3 scripts/extract_all.py`)

| Script | Sources | What it reads |
|---|---|---|
| `extract_specupt.py` | DTG specs, ToIP glossaries, KSWG specs and glossary | `specs.json` → term files; `[[def:]]` and `[[tref:]]` lines and their `~` paragraphs; one hop of `[[ref:]]` links for DTG specs (theme `neighbour`) |
| `extract_respec.py` | W3C DID 1.0, VCDM 2.0, CID 1.0 | `<dt><dfn>` / `<dd>` pairs; data-model properties as `field` |
| `extract_markdown.py` | eSSIF-Lab, WOT-terms, DTG Glossary Google Doc, RAHP | Docusaurus `glossaryText`; WOT `## Definition`; text export pairs; RAHP YAML `persona_type` values |
| `extract_bodytext.py` | Sources with no glossary, and slice words not defined in the others | Defining sentence, else first RFC 2119 requirement sentence, else first use (core words only); Trust Tasks registry party roles |
| `extract_manual.py` | White paper, architecture baseline, two KSWG specs | 19 hand-picked quotes, each checked verbatim against the pinned file |
| `extract_lib.py` | all | slice word lists, `req_count` (requirement sentences in normative sections that use the term) |

Slice: theme `acting-for` or `entity-model` if the name (or an alias) is in the curated word list; for DTG
definitions, also if the definition uses an acting-for phrase (on behalf of, acts for, delegat-, principal,
guardian, custodian, responsib-, accountab-, granted authority).

## Counts (entries seen → kept)

| Source | Seen | Defined kept | Body kept | Kinds |
|---|---|---|---|---|
| dtg-vti-spec | 48 | 35 | 15 | def 35, body 15 |
| dtg-cred-spec | 51 | 41 | 16 | def 41, body 16 |
| dtg-trust-tasks-spec | 23 | 4 | 12 | |
| dtg-trust-tasks-registry | 104 party roles | 63 | | field 63 |
| dtg-zkp-spec | 27 | 1 | 7 | |
| dtg-zkp-tf / vsc-registry / htx-taxonomy | (no glossary) | | 12 / 3 / 2 | body |
| dtg-rahp-toolkit | 4 | 4 | 2 | |
| dtg-architecture-baseline | (no glossary) | 6 manual | 8 | |
| dtg-glossary-gdoc | 50 | 22 | | |
| dtg-fpp-white-paper | (no glossary) | 5 manual (+ node table) | 16 | |
| toip-main-glossary | 543 | 58 | | |
| toip-general-glossary | 215 | 6 | | |
| essif-lab-framework | 152 | 28 | | |
| keri-suite-glossary | 333 | 21 | | def 17, tref 4 |
| keri-wot-terms | 561 | 24 | | |
| keri-spec / acdc / cesr / did-webs / dossier | 56 / 39 / 25 / 38 / 29 | 2 / 5 / 1 / 4 / 4 | 6 / 5 / 0 / 2 / 3 | mostly tref |
| w3c-did-1.0 / vcdm-2.0 / cid-1.0 | 58 / 29 / 20 | 4 / 4 / 4 | | |

By kind: def 262, body 109, field 68, tref 16. By theme: entity-model 227, acting-for 208, neighbour 20.

## Judgements made in extraction

- **Exclusions.** 48 body-text hits were dropped by eye, each with a reason in `EXCLUDE` in `extract_all.py`
  (ordinary English, table headers, sentences naming people, duplicates of another row).
- **Manual quotes.** Where the automatic sentence missed the definition (white paper node table, the baseline's
  modes of control, KSWG "delegate (delegatee)", ACDC "chain of authority").
- **Spec-Up-T fixes.** Wrapped `~` lines are joined; a first paragraph under 120 characters is joined to the next
  (ToIP `delegation` has two senses); trefs are kept with an empty definition and their body use is quoted
  separately where it differs.
- **Truncation.** Definitions over 600 characters are cut at a sentence boundary and marked ` […]`.
- **Neighbours.** Extracted (20 rows) but only mapped at stage 4 where they bear on a slice concept.
- **Public safety.** Rows whose quote named a person were excluded; RAHP persona narratives were not quoted.
