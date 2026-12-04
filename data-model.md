# Terminology alignment: data model

> **Version:** Draft v0.2, not yet reviewed by [@NickyHickman](https://github.com/NickyHickman)
> **Created:** 2026-12-04 (v0.1); revised 2026-12-04 after a blind test run and a pilot
> **Editor:** [@NickyHickman](https://github.com/NickyHickman)
> **Authority:** Informative. Goes with [method.md](method.md).
> **AI assistance:** Drafted with an AI assistant (Claude).

The term library and each alignment run are kept as linked CSV files. CSV opens in Excel and Google Sheets, GitHub
shows it as a table, and each line changes on its own, so pull requests are easy to review.

| File | Part of | One row per |
|---|---|---|
| `sources.csv` | The term library, shared between groups | source |
| `terms.csv` | The term library, shared between groups | term in a source |
| `concepts.csv` | One group's alignment run | concept |
| `characteristics.csv` | One group's alignment run | term, as read for a concept |
| `mappings.csv` | One group's alignment run | link from a term to a concept |

Two groups can align against the same library, each with its own run files.

## sources.csv

| Column | Holds | Allowed values or example |
|---|---|---|
| `source_id` | A short, stable ID | `w3c-vcdm-2.0` |
| `title` | The source's title | Verifiable Credentials Data Model v2.0 |
| `scope` | The terminology scope it belongs to | a short name, such as `dtg`, `keri`, `toip`, `w3c` |
| `role` | Its role in this run | `own-scope`, `other-scope`, `library`, `reference` |
| `community` | Who maintains it | W3C Verifiable Credentials WG |
| `link` | The repository or published page | |
| `paths` | The files or folders read, if not the whole source | `spec/terms-definitions/` |
| `version` | What was read | a commit (what `main` pointed to at the cut-off), a version number, or a date |
| `hash` | For a web page or a supplied copy: a hash of the copy read | |
| `date_read` | YYYY-MM-DD | `2026-12-04` |
| `maturity` | How settled it is | for example Working Draft, Recommendation, guidance, white paper |
| `licence` | Its licence | CC BY 4.0, W3C Document License |
| `extraction` | How its terms are taken | `spec-up-t`, `respec`, `markdown`, `body-text`, `manual` |
| `derived_from` | Another source this one copies from, if any | a `source_id` |

## terms.csv

| Column | Holds |
|---|---|
| `term_id` | `<source_id>:<term>`, for example `w3c-vcdm-2.0:holder` |
| `source_id` | The source it comes from |
| `term` | The term, as the source writes it |
| `entry` | `def` (defined), `tref` (imported), `xref` (linked), `body` (used in the text) or `field` (a data field name) |
| `definition` | The source's words, quoted exactly. Keep it short; the link gives the rest |
| `link` | A link to the exact place, at the version read |
| `normative` | `yes` or `no` |
| `req_count` | Sentences in normative text that use the term with a requirement keyword in capitals |
| `notes` | Anything else |

When a source is read again at a new version, update its rows and its `version` and `date_read`. Git keeps the history.

## concepts.csv

| Column | Holds |
|---|---|
| `concept_id` | `<run>-<number>`, for example `DTG-001` or `DTGKERI-012`. The run prefix stops IDs from two runs clashing |
| `label` | A short name for the concept |
| `cluster` | The group of related concepts it belongs to |
| `theme` | The slice it belongs to |
| `anchor` | `no`, `agreed-by-sources` or `agreed-by-group` (with a link to the decision in `notes`) |
| `kind_values`, `coverage_values`, `condition_flags`, `attribution_values` | The allowed values for each characteristic, separated by semicolons |
| `reference` | The `term_id` whose characteristics are your scope's reference meaning, or `open` |
| `impacts` | Scores, for example `I1=2;I2=1;I3=2` |
| `priority` | P1, P2 or P3, and `raised` if the group raised it |
| `glossary_state` | Within your own scope: *Current*, *Out of date*, *Missing* or *Retire* |
| `term_status` | Within your own scope: `proposed`, `draft`, `agreed`, `deprecated` or `retired` |
| `owner` | Within your own scope: the owning group |
| `action` | The draft action |
| `issue` | A link to the tracking issue |
| `notes` | Anything else |

## characteristics.csv

One row for each term, as read for a concept.

| Column | Holds |
|---|---|
| `concept_id` | The concept |
| `term_id` | The term |
| `kind` | One of the concept's kind values, or `?` |
| `coverage` | One or more coverage values, separated by semicolons, or `?`. From definitions only, not examples |
| `conditions` | Condition flags, separated by semicolons, or `?`. A flag can belong to a group, written `group:value` (for example `mech:credential`, `hops:single`); two flags in the same group with different values are a difference |
| `attribution` | One of the attribution values, or `?` |
| `evidence` | The number of characteristics that are not `?` (0 to 4) |

## mappings.csv

| Column | Holds |
|---|---|
| `concept_id` | The concept |
| `term_id` | The term. For a search that found nothing, `<source_id>:` with an empty term |
| `word` | `same`, `variant` or `different`, compared with the reference term |
| `relation` | Derived: *Exact match*, *Close match*, *Broader*, *Narrower*, *Related*, *Consistent (partial evidence)*, *Differs (kind unknown)*, *Insufficient evidence* or *No counterpart* |
| `deviation` | The number of characteristics that differ |
| `differs_on` | Which ones, for example `kind;conditions(mech)` |
| `answer` | `agreed`, `false-friend`, `synonym`, `unique`, `unrelated` or `unknown` |
| `severity` | For a false friend: `high`, `medium` or `low` |
| `override` | A relation set by a person, if different from the derived one |
| `override_reason` | Why |
| `note` | Where the difference matters |
| `checked_by` | A GitHub handle, or `not yet reviewed` |

A term can map to more than one concept, for example when one word covers two ideas.

### How the derived columns are worked out

The build script derives `word`, `relation`, `deviation`, `differs_on`, `answer` and `severity`; nobody types them.

**Relation**, comparing a term's characteristics with the reference's (or with any other term's):
1. kind differs → *Related*;
2. otherwise, kind unknown on either side → *Differs (kind unknown)* if anything else differs, else *Insufficient
   evidence*;
3. otherwise, coverage differs → *Broader* or *Narrower* (from which coverage contains the other), or *Related* if
   neither contains the other;
4. otherwise, conditions or attribution differ → *Close match*;
5. otherwise → *Exact match* if three or more characteristics are known, else *Consistent (partial evidence)*.

**Answer:**

| word | relation | answer |
|---|---|---|
| same or variant | Exact, Close or Consistent | `agreed` |
| same or variant | Broader, Narrower, Related or Differs (kind unknown) | `false-friend` |
| different | Exact, Close or Consistent | `synonym` |
| different | Broader, Narrower or Related | `unrelated` |
| any | No counterpart | `unique` |
| any | Insufficient evidence | `unknown` |

**Severity** of a false friend:
- `high` if the kind differs or the deviation is 3 or more;
- `medium` if coverage differs;
- `low` otherwise.

An `override` replaces the derived relation, and the answer and severity follow it.

## Conventions

- UTF-8, comma-separated, with a header row. Quote any value that holds a comma, a quote or a line break. Write the
  files with a CSV library, not by hand.
- Dates as YYYY-MM-DD.
- IDs never change once used, and are never reused. A retired concept keeps its row.
- Extra columns go after the standard ones.
- GitHub handles, not names, in any column.

## What is built from the files

These are generated by a script kept with the files, and never edited by hand:

| Output | What it is |
|---|---|
| `register.csv` | The wide view: one row per concept, one column per source |
| The alignment map | The web page described in [method.md](method.md), with the "Do we understand each other?" view |
| A SKOS export | The mappings for other tools: *Exact match* becomes `skos:exactMatch`, *Close match* `skos:closeMatch`, *Broader* `skos:broadMatch`, *Narrower* `skos:narrowMatch` and *Related* `skos:relatedMatch`. Other relations, the answer, severity and characteristics are written as properties in the run's own namespace |

The DTG [register.csv](https://github.com/trustoverip/dtgwg-general/blob/main/terminology/register.csv) in this folder was made before this data model. It can be converted once the
library is set up.
