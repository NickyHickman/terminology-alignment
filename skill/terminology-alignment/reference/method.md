# Terminology alignment: a method

> **Version:** Draft v0.2, not yet reviewed by [@NickyHickman](https://github.com/NickyHickman)
> **Created:** 2026-12-04 (v0.1); revised 2026-12-04 after a blind test run and a pilot
> **Editor:** [@NickyHickman](https://github.com/NickyHickman)
> **Authority:** Informative. A general method that any group can adapt, not a ToIP process. The examples come from the
> ToIP Decentralized Trust Graph Working Group (DTGWG). The method has not been reviewed or adopted by the ToIP Concepts
> and Terminology Working Group (CTWG).
> **AI assistance:** Drafted with an AI assistant (Claude), from the DTG terminology work of 30 Nov to 2 Dec 2026, a
> blind test run on part of the DTG terms and the KERI suite, and a pilot of the two-axis mapping.

## Summary

**Purpose.** The method helps people identify what they need to talk about, and where problems could arise from
misunderstanding. When groups need to work together, the basic question is: *do we understand each other?* The method
answers it in four parts:
- **a) False friends:** where do we use the same word but mean something different? This matters most for trust
  assurance, conformance testing and interoperability.
- **b) Synonyms:** where do we use different words for the same meaning?
- **c) Agreed:** which words and meanings do we share?
- **d) Unique:** which words or concepts are only yours, and so need to be learned?

**Scopes.** Each terminology belongs to a scope, and scopes may legitimately differ. The aim is to
let groups integrate, interwork or interoperate, not to make everyone use the same language. Within your own scope, a
false friend is a conflict to resolve. Across scopes, it is a fact to record accurately.

**How terms are compared.** Every term is compared on its **word** (same, variant, different) and its **meaning**. Meaning is compared
on named **characteristics** (kind, coverage, conditions, attribution). The relation (exact, close, broader, narrower,
related, no counterpart) and a **deviation** count (how many characteristics differ) are derived from them, not
asserted. A person can override a derived relation, with a reason.

**What the method produces:**
- **The alignment map:** a web page that shows each concept with every group's definition side by side, quoted and
  linked, and how they relate. Its **"Do we understand each other?"** view takes any two groups and lists their false
  friends, synonyms, agreed terms and unique terms.
- **The term library:** a shared index of terms other scopes have already defined, so that people reuse before they
  invent. Its home is an open question for the ToIP Concepts and Terminology WG.
- **Linked CSV files** that everything is built from ([data-model.md](data-model.md)).
- **A change process** for terms in your own scope.

**Phase 1, Baseline** (once, or once per slice), with a human check after each stage:

| Stage | In one line |
|---|---|
| 0. Purpose and slice | What the alignment is for, which scopes, which part of the vocabulary, who will use the map |
| 1. Sources | Every relevant source, each pinned to an exact version |
| 2. Rules | Impacts, priority rules and quoting rules, agreed before anything is scored |
| 3. Extract | Each source's terms, quoted, with location and version |
| 4. Crosswalk | Group terms by concept; record the word axis and each term's characteristics |
| 5. Anchor | For the key concepts, agree the characteristics, their values and your own reference meaning; derive the relations |
| 6. Prioritise | Score concepts against the impacts; false friends at interfaces and in requirements first |
| 7. Propose homes | One owning group per term, within your own scope |
| 8. Publish | Build the map, the register and a SKOS export, and share them through the group's own process |

**Phase 2, Maintain** (ongoing): four issue forms (**Add**, **Amend** and **Retire** a term; **Add a source**); terms
move through `proposed`, `draft`, `agreed`, `deprecated` and `retired`; the owning group decides, with a 14-day
objection period for substantive changes; sources are re-checked at each milestone and the map is rebuilt.

**Read next:** [Purpose](#purpose) · [Why compare terms](#why-compare-terms-interoperability-interworking-and-alignment) ·
[The CTWG](#how-the-method-supports-the-ctwgs-tooling-and-approach) · [Two axes](#the-two-axes) ·
[Phase 1](#phase-1-baseline) · [Phase 2](#phase-2-maintain) · [Data model](data-model.md)

---

## Purpose

Groups that work together, on specifications in one stack or across stacks, use the same words with different meanings
and different words for the same meanings. Readers, implementers and assessors then build, test and judge different
things while believing they agree.

The method helps people identify what they need to talk about, and where problems could arise from misunderstanding.
It does not ask groups to use the same words. As in the CTWG's approach, each terminology belongs to a **scope**,
curated by its own community, and different scopes may define the same word differently.

The comparison is the same in every case. What to do with the result depends on the scope:

| | Within your own scope | Across scopes |
|---|---|---|
| Example | Specifications that reference each other normatively | DTG and the KERI suite; DTG and W3C DID and VC |
| A false friend is | A conflict to resolve, because it breaks conformance between the specifications | A fact to record, so that implementers can map between the stacks |
| What the work produces | Change proposals, through the change process (phase 2) | Mappings in the map. Questions for the other community go through that community's own process |

## Why compare terms: interoperability, interworking and alignment

Groups depend on each other's terms in three ways. Each one fails if a term is read differently on the two sides.

| | Between | What fails if a term is read differently |
|---|---|---|
| **Interoperability** | Systems | Two implementations exchange data and act on it. If a field or a requirement uses a term with two meanings, the systems behave differently, or a conformance test passes something it should fail |
| **Interworking** | Groups | People in one group read, review and build on another group's documents. If they read a term with their own meaning, decisions and reviews rest on a misreading |
| **Alignment** | Specifications in one stack | Specifications that refer to each other normatively need each shared term to have one meaning and one owner. Otherwise a requirement in one specification means something else in the next |

The method records what each group means, shows how the meanings relate, and marks the differences that affect
interoperability, interworking or alignment. Those differences are the list of things to discuss.

## How the method supports the CTWG's tooling and approach

The [ToIP Concepts and Terminology Working Group (CTWG)](https://lf-toip.atlassian.net/wiki/spaces/HOME/pages/22978063/Concepts+Terminology+Working+Group)
helps ToIP groups develop the terms and concepts they need, and provides glossaries and glossary tooling to deal with
misunderstandings between them. Its deliverables include the [ToIP Main Glossary](https://trustoverip.github.io/ctwg-main-glossary/)
and the Spec-Up-T glossary tooling, described in the [ToIP Concepts and Terminology Guide](https://trustoverip.github.io/ctwg-terminology-governance-guide).
This method builds on both, and adds a way to compare what the glossaries say.

| CTWG tooling or approach | How the method supports it |
|---|---|
| Each group may keep its own glossary, alongside the Main Glossary | The method treats each glossary as a scope with its own owner. It compares scopes. It does not merge them |
| Spec-Up-T: terms defined once, and referenced or imported elsewhere | The method reads Spec-Up-T term files directly, and records whether a term is defined, imported or linked. Its proposals for a group's own terms are "one home for each term", which is what Spec-Up-T references need |
| The ToIP Main Glossary | It is a source in every ToIP alignment. Groups check it before defining a new term. A term that belongs in it is proposed to the CTWG |
| Mapping ToIP terms onto terms used in other domains and contexts | The alignment map is that mapping, for one slice of vocabulary at a time, with every source quoted and linked. It can be exported in W3C SKOS for other tools |
| Decisions about shared terminology | The method leaves them with the owning group and the CTWG. Where the shared term library should live, and who curates it, is an open question for the CTWG |

This describes how the method fits the CTWG's published tooling and scope. The method has not been reviewed or adopted
by the CTWG.

## The two axes

### The word

How the term's word compares with the other term's word: `same`, `variant` (inflection, compound, abbreviation, spelling,
such as VTA and verifiable trust agent) or `different`. A script can fill in most of it.

### The meaning

Meanings are compared on named **characteristics**, as ISO 704 recommends. Four general characteristics fitted every
concept in the pilot:

| Characteristic | Asks | Example values for delegation |
|---|---|---|
| **Kind** | What sort of thing is it, or what is passed? | the power to act in someone's name; permissions; control of an identifier; a namespace |
| **Coverage** | Who or what does it apply to? (from definitions only, not examples) | persons and organisations; also agents and devices; identifiers |
| **Conditions** | Under what conditions? Grouped flags; flags in the same group that disagree count as a difference | `mech:credential` against `mech:access-control-entry`; `hops:single` against `hops:multi`; `revocable` |
| **Attribution** | Whose act does it count as, and who answers for it? | the delegator; the delegatee |

Each concept has its own list of allowed values for each characteristic. A value is `?` when the source does not say.
The number of characteristics known is the term's **evidence** (0 to 4). Low evidence means the relation is a guess, and
the map says so.

### Deriving the relation

Compare each term with the concept's **reference meaning** (your own scope's, once agreed), or compare any two terms
directly:

| What differs | Relation |
|---|---|
| Kind | *Related* |
| Coverage (and perhaps conditions or attribution) | *Broader* or *Narrower*, from the direction of coverage |
| Conditions or attribution only | *Close match* |
| Nothing, with at least three characteristics known | *Exact match* |
| Nothing, with fewer known | *Consistent (partial evidence)* |
| Kind unknown, but something else differs | *Differs (kind unknown)*: treat as a possible false friend |
| No term in the source, after searching | *No counterpart* |

The relations follow W3C SKOS. The **deviation** is the number of characteristics that differ, and which they are. Do
not merge direction and distance into one number: a term can be narrower and almost identical, or narrower and far
apart.

A person may **override** a derived relation, giving a reason. Overrides are shown on the map.

### The four answers

| | Same meaning (exact, close, consistent) | Different meaning (broader, narrower, related) | No counterpart |
|---|---|---|---|
| **Same word or variant** | **c) Agreed** | **a) False friend** | **d) Unique** |
| **Different word** | **b) Synonym** | Unrelated (usually not shown) | |

**How serious a false friend is:**
- **high** if the kind differs, or three or more characteristics differ;
- **medium** if coverage differs;
- **low** if only conditions or attribution differ.

Comparing any two groups pair by pair from their characteristics needs no new judgement. In the pilot, this showed
that KERI's ACDC delegated authority is close to VTI's delegate rather than to the Credentials VDC.

## Principles

1. **Respect scopes.** Within a scope, each term has one home and one owning group, and only the owner defines it;
   everyone else links to it or copies it unchanged and adds a usage note ([proposal.md](https://github.com/trustoverip/dtgwg-general/blob/main/terminology/proposal.md)). Across scopes,
   record how terms relate; don't ask another community to change its words.
2. **Reuse before inventing.** Check the term library first.
3. **Quote, don't paraphrase.** Every statement about a source gives its exact words, where they are and which
   version. Then anyone can check it, and a re-check is a comparison, not a re-read.
4. **Derive, don't assert.** Relations come from recorded characteristics, so they can be explained and checked.
   Show the evidence; let people override, with a reason.
5. **The data files are the master copy.** The register, the map, slides and glossary pages are built from them by a
   script kept with them. Nothing is edited only in a view.
6. **Safe to publish from the start.** GitHub handles, not names; no local paths or private material; say where AI
   assistance was used.
7. **People decide.** An assistant can extract, compare and draft. Each stage ends with a named person's check, and
   AI-drafted rows stay marked `not yet reviewed` until then.

## The term library and the data files

The **term library** is a shared index of terms other scopes have already defined. For each term in each source it
holds a short quote, a link to the exact place in the version read, and the date read. It does not copy whole
glossaries; the source remains the authority. Candidate sources: the ToIP Main Glossary, ToIP specifications and
working group glossaries; eSSIF-Lab's glossaries and patterns; Decentralized Identity Foundation specifications; W3C
DID Core and the VC Data Model; the KERI suite.

- **Generate it, don't type it.** Most sources can be read by a program (Spec-Up-T term files, ReSpec definitions,
  Markdown). Keep one extractor script for each kind of source.
- **Let it grow with use.** Each alignment run adds the sources it reads.
- **Respect licences.** Quote briefly, attribute, link back.

**Open question for the ToIP Concepts and Terminology WG:** where should the library live, and who curates it? Until
that is decided, a group keeps the library files with its own alignment work.

The library and each run are kept as linked CSV files: `sources.csv` and `terms.csv` (the library), and
`concepts.csv`, `characteristics.csv` and `mappings.csv` (one group's run). See [data-model.md](data-model.md).

## Phase 1: Baseline

Each stage ends with a check by a named person (the **term steward**, or whoever the group names). Record who checked
and when.

### 0. Purpose and slice

Write down:
- what the alignment is for (integration, interworking, interoperability, or consistency within a stack);
- which scopes are involved, and which one is your own;
- the **slice**: the part of the vocabulary to work on, described by theme (for example "acting for others" or "the
  entity model"), not by a list of words, which would prejudge the answer;
- who will use the map;
- the version cut-off date.

A large vocabulary is best done one slice at a time.

### 1. Sources

Find every source relevant to the purpose and slice. Use this checklist:
- every specification in your own scope, **including the umbrella specification**;
- your group's own papers, tools, registries and task-force outputs;
- existing glossaries, at every level (group, organisation, ToIP);
- for work across scopes, the other community's specifications **and** glossaries;
- documents your sources build on (for example W3C DID and VC), as reference sources.

**What counts as a source:** a document or repository its community maintains as a statement of meaning or of
requirements. Not: templates, generated copies, or discussions (cite those in notes). Where one glossary copies from
another, record the dependency, because two copies agreeing are not independent evidence.

**Pinning:** for a git repository, the commit that `main` pointed to at the cut-off. Check merge times as well as commit
dates, because a commit can be merged later than it was made. For a web page or document, the version or date, plus
a hash of the copy read. A copy supplied by a reviewer is acceptable; record who supplied it and its hash.

Record anything you know of but cannot reach (private documents, files in a format you cannot read), and anything you
chose to leave out, with the reason.

### 2. Rules

Agree these before anything is scored:
- **Impacts of divergence**, from the purpose. For DTG: conformance and assurance testing; interoperability between
  components; responsibility and attribution; mapping to other stacks; one reference for developers.
- **Scoring:** each concept scores 0 (no effect), 1 (possible) or 2 (shown by a quoted requirement, field or
  definition) on each impact.
- **Priority rules:**
  - **P1:** a high or medium false friend that scores 2 on any impact, at an interface or in a requirement sentence;
  - **P2:** any other score of 2, or a low false friend;
  - **P3:** everything else.

  The group may raise a concept by a recorded decision, for example where harm is possible but rarely written as a
  requirement.
- **Quoting order** for terms with no definition: the defining sentence, then a requirement sentence, then the first
  use. Not more than one or two quotes per term per source.
- **Any extra columns** the run needs (add them after the standard columns).
- **Who checks** each stage.

### 3. Extract

For each source, take its defined terms and, where definitions are missing or thin, how the slice's words are used in
the body. Record each as a row in `terms.csv`:
- the quote, the link to the exact place, and the kind of entry: `def` (defined), `tref` (imported), `xref`
  (linked), `body` (used in the text) or `field` (a data field name);
- whether the text is normative;
- the **requirement count**: the number of sentences in normative sections that use the term with MUST, MUST NOT,
  REQUIRED, SHALL, SHOULD, SHOULD NOT, RECOMMENDED, MAY or OPTIONAL, in capitals.

Terms that a slice term's definition depends on (one hop) can be extracted as **neighbours**, for context only.

Skip any source the library already holds at the same version. Check quotes for anything unsafe to publish before
moving on.

### 4. Crosswalk

1. **Group by concept, not by spelling:** one concept per meaning. One word with two meanings belongs to two concepts.
2. Record the **word axis** for each term (by script, then checked).
3. Record each term's **characteristics**, from its quote only. Use `?` where the quote does not say.
4. Set a **provisional reference meaning** for each concept (the most-used definition in your scope) or mark it
   `open`. Relations derived now are provisional until stage 5.
5. Record terms searched for but not found as *No counterpart*, naming the sources searched.

### 5. Anchor

Find the few concepts everything else rests on (for DTG: entity, party, principal, delegation, authority). For each,
agree:
- its characteristics and their allowed values;
- your scope's **reference values**, or mark them `open` with the options set out.

Mark each anchor `agreed-by-sources` (the sources already agree) or `agreed-by-group` (a decision, with a link to the
record). Then derive the relations again for every concept that depends on an anchor.

### 6. Prioritise

Score each concept against the impacts and apply the priority rules. Group concepts into **clusters** of related
concepts, which can be worked on together. Write a short `priorities.md`: what the high-priority concepts are, and why.

### 7. Propose homes

Within your own scope only. For each concept: the **owning group** (always a group, never a person), the term's scope
(group-wide, one layer, or a wider glossary such as ToIP's), and a draft action. Each owner accepts or rejects.

### 8. Publish

Run the build script. It produces:
- `register.csv`, the wide view: one row per concept, one column per source;
- **the alignment map**, a single web page with:
  - each concept with every source's quote, link, characteristics and evidence, side by side;
  - the relation, deviation and any override;
  - filters by cluster, priority, scope, source and answer (false friend, synonym, agreed, unique);
  - the **"Do we understand each other?"** view for any two groups or sources;
- a **SKOS export**, so that other tools can read the mappings.

Share through the group's own process: a Discussion first, then a pull request. Label anything not yet reviewed.

## Phase 2: Maintain

The change process below is for terms in **your own scope**. For other scopes, keep the mappings up to date (see
"Adding a source" and "Re-checking the sources"). Raise questions with the owning community through its own process.

### Three kinds of change

| Change | Use it to | The proposer gives |
|---|---|---|
| **Add** | Define a new term | Term, scope, proposed owner, definition, why it is needed, the library and register searched for clashes, related terms in other scopes |
| **Amend** | Change a definition, a usage note or an example | Current and proposed text, editorial or substantive, why, and where the term is used, especially in requirement sentences |
| **Retire** | Stop using a term | The term to use instead (or why none is needed), why, the documents to update, and a proposed retirement date |

A rename, split or merge is a retirement plus one or more additions, linked to each other.

**Editorial or substantive?** A change is substantive if it changes any of the concept's characteristics, or anything
a conformance test could check. Wording, typos, links and examples that change no characteristic are editorial. If in
doubt, treat the change as substantive. The same test tells a real difference from a difference in wording when
comparing two definitions in stage 4.

### Term status

| Status | Meaning |
|---|---|
| `proposed` | An Add issue is open |
| `draft` | Accepted for work; the definition may still change |
| `agreed` | Approved by its owner; specifications may rely on it |
| `deprecated` | Still defined, marked "use X instead", with a retirement date |
| `retired` | No longer used. Its page stays as a pointer to the replacement, so that links keep working and the word is not reused with a new meaning by accident |

### Ways in

Every change ends up as one GitHub issue, made with one of four forms: **Add a term**, **Amend a term**, **Retire a
term** and **Add a source**. Other routes lead to the same place:
- **Not sure yet?** Start a Discussion. When it is concrete, open an issue.
- **No GitHub account, or prefer Google Docs?** Comment on the review-round Google Doc, or use a web form. The term
  steward opens the issue and records who raised it.
- **Decided in a meeting?** The chair or the steward opens an issue that records the decision.

### Who decides

| Kind of term | Decided by |
|---|---|
| A term owned by one group | That group, through CODEOWNERS review |
| A shared term or usage note | The glossary editors, with every group that uses the term |
| A term that belongs in the ToIP Main Glossary | Proposed to the ToIP Concepts and Terminology WG |

- **Editorial:** one approval from the owner.
- **Substantive, and every retirement:** notice to every group that uses the term, then a **14-day** objection
  period. Silence counts as agreement.
- **Disputed:** taken to a working group meeting.

### The steps for each change

1. **Propose:** someone opens an issue with a form.
2. **Check:** within 7 days the steward checks the fields are complete, looks for duplicates, adds the owner's label,
   and links the concept.
3. **Decide:** the owner decides, as above, and records the decision on the issue.
4. **Record:** a pull request changes the term file and the data files (term status, characteristics, linked issue),
   rebuilds the map, and adds a changelog line.
5. **Notify:** for a substantive change or a retirement, open a tracking issue in each specification or document that
   uses the term.

Automated checks, once the glossary repository is set up:
- a term defined in more than one place;
- a reference to a deprecated or retired term;
- a retirement with no replacement and no reason.

### Adding a source

New sources keep arriving: a new specification in your own scope, or a new community to interoperate with. Anyone can
ask with the **Add a source** form.

1. Add it to `sources.csv`, pinned as in stage 1.
2. Extract its terms, unless the library already has them at that version.
3. Map each term to an existing concept, adding a concept only where none fits. Record its word axis and
   characteristics.
4. Within your own scope, raise false friends as Add or Amend issues. Across scopes, record the relations.
5. Rebuild the map, and announce the change.

**Specifications still being written.** Aligning while a specification is drafted costs least. Its authors should check the library and the map
as they draft, and use the Add form for each new term, so that clashes are prevented rather than found later.

### Re-checking the sources

At each milestone, or every two months, compare each source with its pinned version, update the quotes and
characteristics that have changed, and rebuild the map. Changes in your own scope go through the steps above.

## Adapting this for another group

Decide these at stage 0, and write them down:

| Setting | What to decide |
|---|---|
| Purpose and slice | What the alignment is for; which part of the vocabulary first |
| Scopes | Which is your own, and which are other communities' |
| Sources | Using the stage 1 checklist |
| Impacts and priority rules | From the purpose (stage 2) |
| Characteristics | The four general ones, or others that suit your concepts |
| Owners | Which group owns which kind of term |
| Objection period and steward's check | For example 14 days and 7 days |
| Ways in | Issue forms, Discussions, review rounds through a term steward |
| Where things live | The glossary repository, the data files, the map |
| Re-check interval | For example each milestone, or every two months |

The DTG working group's settings are in [proposal.md](https://github.com/trustoverip/dtgwg-general/blob/main/terminology/proposal.md) and [sources.md](https://github.com/trustoverip/dtgwg-general/blob/main/terminology/sources.md).

## Lessons from the DTG work

From the first DTG baseline (30 Nov to 2 Dec 2026):
- Two important sources, including the umbrella specification, were missed at first. Hence the source checklist.
- The impacts and labels were settled part-way through. Hence stage 2.
- The data started inside the map, and the map's build script was lost. Keep the data files and the script together.
- Retired terms came back into new documents because nothing recorded their retirement. Hence the `retired` status.

From the blind test run and pilot (4 Dec 2026):
- With the checklist, a fresh team found the umbrella specification and the group's own tools on the first pass.
- Single labels hid direction (broader or narrower) and were given even where the quote said nothing about meaning.
  Hence the characteristics and the evidence count.
- Comparing pairs from characteristics found relations that nobody had judged directly.
- Pinning by commit date let in a commit merged after the cut-off. Hence the pinning rule.
- A priority rule based only on requirement sentences under-weighted harm. Hence the group's power to raise a concept.

## Prior work

- ISO 1087, *Terminology work and terminology science: vocabulary*: the distinction between a designation (the
  word) and a concept (the meaning).
- ISO 704, *Terminology work: principles and methods*: comparing concepts by their characteristics.
- eSSIF-Lab's [Terminology pattern](https://essif-lab.github.io/framework/docs/terms/pattern-terminology): scopes,
  terms-communities, and one definition for each (scope, term) pair.
- W3C [SKOS](https://www.w3.org/TR/skos-reference/#mapping) mapping relations.
- ToIP's Spec-Up-T, with `[[def]]`, `[[tref]]` and `[[xref]]`.
