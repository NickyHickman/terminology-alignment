# Terminology alignment: a method

> **Version:** Draft v0.1, not yet reviewed by [@NickyHickman](https://github.com/NickyHickman)
> **Created:** 2026-12-04
> **Editor:** [@NickyHickman](https://github.com/NickyHickman)
> **Authority:** Informative. A pattern that a working group can adapt, not a ToIP process.
> **AI assistance:** First drafted with an AI assistant (Claude), from the DTG terminology work of 30 Nov to 2 Dec 2026.

## Summary

**What it is for.** Groups that need to work together often use the same words with different meanings. This method
shows what each group means by each term and how the meanings relate. It does this so the groups can integrate,
interwork or interoperate, not to make everyone use the same language. Each terminology belongs to a scope, and scopes
may legitimately differ.

**Two cases:**
- **Within one scope**, such as specifications that reference each other: a difference in meaning is a conflict to
  resolve, through a change process.
- **Across scopes**, such as DTG and KERI, or DTG and W3C DID and VC: a difference is a fact to record, as a relation
  (exact match, close match, broader, narrower, related, no counterpart).

**What you get:**
- **The alignment map**: a web page that shows, for each term, every group's definition side by side, quoted and
  linked, with how they relate. A Rosetta stone for the terms that cross a boundary.
- **The term library**: a shared index of terms other scopes have already defined, so that people reuse before they
  invent. Its home is an open question for the ToIP Concepts and Terminology WG.
- **Four linked CSV files** that everything else is built from ([data-model.md](data-model.md)).
- **A change process** for terms in your own scope.

**Phase 1, Baseline** (once), with a human check after each stage:

| Stage | In one line |
|---|---|
| 0. Purpose | What the alignment is for, within or across scopes, and who will use the map |
| 1. Sources | Every source, including the umbrella specification and your own work, each with a pinned version |
| 2. Agree the rules | Labels, relations and the impacts used to set priorities, before scoring anything |
| 3. Extract | Each source's terms, quoted, with location and version |
| 4. Crosswalk | Group terms by concept and mark how they align or relate |
| 5. Anchor | Agree the few terms everything else rests on |
| 6. Prioritise | Interface terms and terms in requirement sentences first |
| 7. Propose homes | One owner per term, within your own scope |
| 8. Publish | Build the map and share it through the group's own process |

**Phase 2, Maintain** (ongoing):
- Four issue forms: **Add**, **Amend** and **Retire** a term, and **Add a source**. People without GitHub go through
  a term steward.
- Terms move through `proposed`, `draft`, `agreed`, `deprecated` and `retired`. A retired term keeps a page that
  points to its replacement.
- The owning group decides. Substantive changes and retirements have a 14-day objection period after the groups that
  use the term are notified.
- New sources are added as they arrive. A specification still being written should align as it is drafted.
- Sources are re-checked at each milestone, and the map is rebuilt.

**Before you start, decide:** the purpose, the sources, the impacts that set priorities, who owns what, and the
objection period. See [Adapting this for another group](#adapting-this-for-another-group).

**Read next:** [Purpose](#purpose-alignment-not-uniformity) ·
[Term library](#the-term-library-and-the-data-files) · [Phase 1](#phase-1-baseline) ·
[Phase 2](#phase-2-maintain) · [Data model](data-model.md)

---

This method is for groups whose specifications, papers and task forces use the same words with different meanings,
or different words for the same things, and who need to work together.

## Purpose: alignment, not uniformity

Alignment is not about making everyone use the same language. As in the ToIP Concepts and Terminology WG's approach,
each terminology belongs to a **scope**, curated by its own community, and different scopes may legitimately define the
same word differently.

The purpose of alignment is to let groups work together: to integrate, interwork or interoperate across
specifications, or within a stack. To do that, people need to see what each group means by a term, how the meanings
relate, and where a difference matters. The **alignment map** gives them that: a Rosetta stone for the terms that
cross a boundary.

Alignment has two cases, and a piece of work may include both:

| | Within one scope | Across scopes |
|---|---|---|
| Example | The DTG specifications, which reference each other normatively | DTG and the KERI suite; DTG and the W3C DID and VC specifications |
| A difference in meaning is | A conflict to resolve, because it breaks conformance between the specifications | A fact to record accurately, so that implementers can map between the stacks |
| What the work produces | Change proposals, through the change process (phase 2) | Mappings in the alignment map. Questions for the other community go through that community's own process |

The method has two phases:

- **Baseline:** a one-off crosswalk that shows what each source means by each term, how the meanings relate, and,
  within your own scope, who should own each term.
- **Maintain:** a standing process to add, amend and retire terms in your own scope, and to keep the mappings to other
  scopes up to date, so that the crosswalk does not have to be done again.

The DTG run of the baseline is in this folder: [register.csv](register.csv), the
[alignment map](https://trustoverip.github.io/dtgwg-general/terminology/alignment-map.html),
[priorities.md](priorities.md), [proposal.md](proposal.md) and [sources.md](sources.md). It is a within-scope run, and it predates the four data
files in [data-model.md](data-model.md): its register is one wide table.

## Principles

1. **Respect scopes.** Within a scope, each term has one home and one owner, and only the owner defines it; everyone
   else links to it or copies it unchanged and adds a usage note (see [proposal.md](proposal.md)). Across scopes,
   record how the terms relate; don't ask another community to change its words to match yours.
2. **Reuse before inventing.** Check the term library (below) first: the ToIP Main Glossary, eSSIF-Lab's stable
   patterns, and the specifications that other communities have already written.
3. **Quote, don't paraphrase.** Every claim about what a source says gives the exact words, where they are and which
   version they come from. Then anyone can check it, and a re-check is a comparison, not a re-read.
4. **The data files are the master copy.** The register, the alignment map, slides and glossary pages are built
   from them by a script that is kept with them. Nothing is edited only in a view.
5. **Safe to publish from the start.** Use GitHub handles, not names. Leave out local paths and private material. Say
   where AI assistance was used.
6. **People decide.** An assistant can extract, compare and draft. Owners and the working group decide meanings, and
   each stage has a human check before the next one starts.

## The term library and the data files

### The term library

The term library is a shared index of terms that other scopes have already defined, so that anyone using this method
can find them before inventing a new one. It holds, for each term in each source, a short quote, a link to the exact
place in the version read, and the date it was read. It does not copy whole glossaries: the source remains the
authority, and the library points to it.

Candidate sources include:
- the ToIP Main Glossary, ToIP specifications and working group glossaries;
- eSSIF-Lab's glossaries and patterns;
- the Decentralized Identity Foundation's specifications;
- W3C DID Core and the Verifiable Credentials Data Model;
- the KERI suite (KERI, ACDC, CESR).

Guidance:
- **Generate it, don't type it.** Most sources can be read by a program: Spec-Up-T term files, ReSpec definitions in
  W3C specifications, and Markdown. A script for each kind of source keeps the library current and pinned to versions.
- **Let it grow with use.** Each alignment run adds the sources it reads. Nobody needs to catalogue everything first.
- **Respect licences.** Quote briefly, attribute, and link back. ToIP publishes under CC BY 4.0; W3C and the
  Decentralized Identity Foundation have their own terms.

**Open question for the ToIP Concepts and Terminology WG:** where should the library live, and who curates it? It
covers more than one working group, so a ToIP-wide home is likely. Until that is decided, a group can keep the
library files with its own alignment work.

### The data files

The library and each alignment run are kept as four linked CSV files: two for the library, shared between groups, and
two for one group's run. The register, the alignment map and a SKOS export are built from them. The columns and rules
are in [data-model.md](data-model.md).

## Phase 1: Baseline

| Stage | What to do | What it produces | Check before moving on |
|---|---|---|---|
| 0. Purpose | Say what the alignment is for (integration, interworking, interoperability, or consistency within a stack), whether it is within one scope, across scopes, or both, and who will use the map | A purpose statement at the top of `sources.md` | The groups involved agree it |
| 1. Sources | Start from the term library. List every source: each specification (including the umbrella one), the group's own papers and tools, existing glossaries and, for work across scopes, the other communities' specifications and glossaries. Pin a version or commit for each, and name each source's scope | `sources.csv`; `sources.md` | The working group agrees the list. Nothing obvious is missing |
| 2. Agree the rules | Agree the labels (below), the impacts of divergence used to set priorities, and any extra columns | A short section in `sources.md` and `priorities.md` | The working group agrees them before any term is scored |
| 3. Extract | For each source, take its defined terms, and how terms are used in the body where definitions are missing or thin. Quote, with location and version. Skip sources already in the library at the same version | `terms.csv` | A sample is checked against the sources |
| 4. Crosswalk | Group by concept, not spelling: one concept per meaning, with each source's term linked to it. Within a scope, mark each row's alignment and its state in the existing glossary. Across scopes, mark how each pair of terms relates | `concepts.csv`; `mappings.csv`; the register built from them | Owners of each source check their column |
| 5. Anchor | Find the few terms everything else rests on (for DTG: entity, party, actor, thing, role). Agree them first, or mark them as open | A "common ground" section | Marked agreed or open by the working group |
| 6. Prioritise | Score rows against the agreed impacts. For interoperability, the terms at the interfaces between stacks come first. Count how often each term appears in requirement sentences (MUST, SHOULD, MAY), as a rough measure of what conformance testing rests on. Group rows into clusters | `priorities.md`; priority and cluster columns | The working group accepts the order |
| 7. Propose homes | Within your own scope only. For each term: the owner, the scope (group-wide, one layer, or a wider glossary such as ToIP's), and a draft action | Owner and action columns; `proposal.md` | Each owner accepts or rejects its terms |
| 8. Publish | Build the register and the alignment map from the data files. Share through the group's own process: a Discussion first, then a pull request | This folder; the alignment map on GitHub Pages | Reviewed and merged by the group's maintainers |

**Within a scope, alignment labels:** *Aligned*; *Similar, different words*; *Same word, different meaning*; *One
source only*.

**Within a scope, glossary state:** *Current*; *Out of date*; *Missing*; *Retire*.

**Across scopes, relations** (from SKOS mapping relations), recorded for each pair of sources:

| Relation | Meaning |
|---|---|
| *Exact match* | Can be used interchangeably |
| *Close match* | Near enough for most purposes; the differences are noted |
| *Broader* / *Narrower* | One covers more than the other |
| *Related* | Connected, but not the same thing |
| *No counterpart* | The other scope has no equivalent |

Use *Related* or *Close match* when in doubt. A relation that is too strong does more harm than one that is too weak.

### The alignment map

The map is the output people use most. It is a web page built from the data files, and it shows:
- the scopes and layers involved, and any common ground the groups have agreed;
- for each term, every source's definition side by side, quoted and linked to the version read;
- how the meanings relate, with notes on where the difference matters;
- filters by cluster, priority, scope and source.

Rebuild it whenever the data files change, and publish it next to the register, for example on GitHub Pages.

## Phase 2: Maintain

The change process below is for terms in **your own scope**. For terms in other scopes, keep the mappings up to date
(see "Adding a source" and "Re-checking the sources") and raise any questions with the owning community through its
own process.

### Three kinds of change

| Change | Use it to | The proposer gives |
|---|---|---|
| **Add** | Define a new term | Term, scope, proposed owner, definition, why it is needed, the term library and register searched for clashes, related ToIP or eSSIF-Lab terms |
| **Amend** | Change a definition, a usage note or an example | Current and proposed text, editorial or substantive, why, and where the term is used, especially in requirement sentences |
| **Retire** | Stop using a term | The term to use instead (or why none is needed), why, the documents to update, and a proposed retirement date |

A rename, split or merge is a retirement plus one or more additions, linked to each other. Splitting "delegation" into
delegation and authority is an example.

**Editorial or substantive?** A change is substantive if it changes what the term covers, or anything a conformance
test could check. Wording, typos, links and examples that do not change the meaning are editorial. If in doubt, treat
the change as substantive.

### Term status

| Status | Meaning |
|---|---|
| `proposed` | An Add issue is open |
| `draft` | Accepted for work; the definition may still change |
| `agreed` | Approved by its owner; specifications may rely on it |
| `deprecated` | Still defined, marked "use X instead", with a retirement date |
| `retired` | No longer used. Its page stays as a pointer to the replacement, so links keep working and the term is not reused with a new meaning by accident |

### Ways in

Every change ends up as one GitHub issue, made with one of four forms: **Add a term**, **Amend a term**, **Retire a
term** and **Add a source**. Other routes lead to the same place:

- **Not sure yet?** Start a Discussion in the Terminology category. When it is concrete, open an issue.
- **No GitHub account, or prefer Google Docs?** Comment on the review-round Google Doc, or use the web form. The
  **term steward** opens the issue and records who raised it.
- **Decided in a meeting?** The chair or the steward opens an issue that records the decision.

### Who decides

| Kind of term | Decided by |
|---|---|
| A term owned by one task force | That task force, through CODEOWNERS review |
| A shared term or usage note | The glossary editors, with every group that uses the term |
| A term that belongs in the ToIP Main Glossary | Proposed to the ToIP Concepts and Terminology WG |

- **Editorial:** one approval from the owner.
- **Substantive, and every retirement:** notice to every group that uses the term, then a **14-day** objection
  period. Silence counts as agreement.
- **Disputed:** taken to a working group meeting.

### The steps for each change

1. **Propose:** someone opens an issue with a form.
2. **Check:** within 7 days the steward checks the fields are complete, looks for duplicates, adds the owner's label,
   and links the concept row.
3. **Decide:** the owner decides, as above. The decision is recorded on the issue.
4. **Record:** a pull request changes the term file and the data files (term status, linked issue), rebuilds the
   map, and adds a changelog line.
5. **Notify:** for a substantive change or a retirement, open a tracking issue in each specification or document that
   uses the term.

Automated checks, once the glossary repository exists:
- a term defined in more than one place;
- a reference to a deprecated or retired term;
- a retirement with no replacement and no reason.

### Adding a source

New sources keep arriving: a new specification in your own scope, such as the DTG core Trust Tasks specification, or a
new community to interoperate with, such as the KERI suite. Anyone can ask for one with the **Add a source** form.

1. Add it to `sources.csv`, with its scope, version and licence.
2. Extract its terms into `terms.csv`, unless the library already has them at that version.
3. Map each term to an existing concept. Add a new concept only where none fits.
4. Within your own scope, raise clashes as Add or Amend issues. Across scopes, record the relations.
5. Rebuild the register and the map, and announce the change where the group discusses terminology.

**A specification still being written** is the best time to align. Its authors should check the library and the map
as they draft, and use the Add form for each new term, so that clashes are prevented rather than found by the next
crosswalk.

### Re-checking the sources

Specifications move every week. At each milestone, or every two months, compare each source with the version pinned in
`sources.csv`, update the terms and relations that have changed, and rebuild the map. Changes in your own scope go
through the steps above.

## Adapting this for another group

Decide these before stage 1:

| Setting | DTG default |
|---|---|
| Purpose | Consistency within the DTG stack; interoperability with KERI and W3C DID and VC is a candidate for an across-scope run |
| Sources and versions | [sources.md](sources.md) |
| Term library | Kept with this folder until the ToIP Concepts and Terminology WG decides its home |
| Impacts of divergence | Conformance and assurance testing; interoperability; a "Rosetta stone" for developers |
| Owners and scopes | The table in [proposal.md](proposal.md) |
| Objection period | 14 days |
| Steward's check | Within 7 days |
| Ways in | Issue forms; Terminology Discussions; Google Doc review rounds through a term steward |
| Where the forms live | `dtgwg-general` until `dtgwg-glossary` exists |
| Re-check interval | Each milestone, or every two months |

## What the DTG baseline taught us

- Two important sources, including the umbrella specification, were missed at first. Agree the source list before
  extracting anything.
- The impacts and alignment labels were settled part-way through. Agree them first.
- The map was what people found most useful, but its build script was lost. Keep the script with the data files.
- The data started inside the visual map and was exported later. Start from the data files.
- One wide register, with one column per source, is hard to extend. The four linked files grow by adding rows.
- Some cells were paraphrased. Quote, so that reviewers can check.
- Retired terms came back into new documents because nothing recorded their retirement. Hence the `retired` status
  and the pointer pages.

## Prior work

- ISO 704, *Terminology work: principles and methods*, and ISO 1087, *Terminology work and terminology science:
  vocabulary*.
- eSSIF-Lab's [Terminology pattern](https://essif-lab.github.io/framework/docs/terms/pattern-terminology): scopes,
  terms-communities, and one definition for each (scope, term) pair.
- ToIP's Spec-Up-T, with `[[def]]`, `[[tref]]` and `[[xref]]`.
- W3C's [SKOS](https://www.w3.org/TR/skos-reference/#mapping) mapping relations, for relating terms across scopes.
