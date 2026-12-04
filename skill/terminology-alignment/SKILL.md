---
name: terminology-alignment
description: Run or maintain a terminology alignment between groups, specifications or stacks, to answer "do we understand each other?" (false friends, synonyms, agreed terms, unique terms). Use when someone asks to compare, align, map or reconcile the terms or glossaries of two or more groups, to find which terms are unique to a scope, to build or update an alignment map, or to add, amend or retire a term in an aligned glossary.
---

<!--
Version 0.1, 2026-12-04. Not yet reviewed by @NickyHickman. Tested by Claude in WSL on the DTG and KERI test run
(see "How it was tested" in README.md); not yet used by a second group.
Instructions drafted by Claude Fable 5.2 (Anthropic); scripts by Claude Opus 5.5 (Anthropic). @NickyHickman is the editor
and author of record. Goes with method.md v0.2 and data-model.md v0.2 in https://github.com/NickyHickman/terminology-alignment
-->

# Terminology alignment

## What this skill does

It helps a group answer one question about the groups it works with: **do we understand each other?**

- **False friend:** same word, different meaning. The one that matters most for assurance, conformance testing and
  interoperability.
- **Synonym:** different word, same meaning.
- **Agreed:** same word, same meaning.
- **Unique:** only one group has it.

It follows the method in `reference/method.md` and the files in `reference/data-model.md`. Read both before the first
run. The output is five linked CSV files, and an alignment map built from them.

**The scripts.** Everything repeatable is done by one script, `scripts/ta.py` (Python 3.9 or later, standard library
only; `git` for pinning and re-checking). Run `python3 scripts/ta.py --help` for the commands. Below, `RUN` is the
run's folder, and `ta` means `python3 <this skill's folder>/scripts/ta.py`. Start a run with:

```
ta init RUN --prefix <SHORT-NAME>
```

It creates `data/` (the five CSV files with their headers), `notes/` (with `00-purpose.md` and `checks.md`), `out/`
and `map-overlay.json`. Concept IDs take the prefix, for example `DTG-001`.

The aim is alignment, not uniformity. Within the person's own scope, a false friend is a conflict to resolve. Across
scopes, it is a fact to record. Never propose changes to another community's terms.

## When to use it

- "Compare our terms with theirs", "align our glossary", "map our terminology to X".
- "Which terms are unique to our scope?" or "which of these should we reuse?"
- "Build (or rebuild) the alignment map."
- "Add this source", "re-check the sources", or a proposal to add, amend or retire a term.

Do not use it to write a glossary from nothing, or to decide what a term should mean. The group decides.

## Rules that hold at every stage

1. **Quote, don't paraphrase.** Every statement about a source gives its exact words, the link to the exact place, and
   the version read. Never tidy or shorten a quote in the middle.
2. **`?` where a source says nothing.** Do not fill gaps from general knowledge. A quote that only uses a word, and
   says nothing about its meaning, gets `?` for all four characteristics.
3. **Derive, don't assert.** Record characteristics; let the script work out the relation, answer and severity. Do
   not type them, and do not judge them by feel.
4. **Everything you write is `not yet reviewed`.** Only the person changes `checked_by`, to their GitHub handle.
5. **Handles, not names.** No local paths, no private material, in any file or page.
6. **The CSV files are the master copy.** Never edit the map, the register or the export by hand. Change the data and
   rebuild.
7. **Stop for a human check at the end of every stage.** Do not start the next stage until the person says so.
8. **Say where AI was used**, in each file's header and on the map.

## How to work with the person

At the end of each stage:

1. Say in two or three plain sentences what you did and what you found.
2. Show what to check, as a short list. Point to the rows that most need a person's eye: thin evidence, body-text
   quotes, anything you were unsure of.
3. Ask for their check. Wait.
4. Record who checked, and when, in the run's `notes/checks.md`.

Use plain labels with the person, not codes: "Delegation", not `TA-012`. Keep IDs for the files.

If the person asks you to skip a check, tell them once what the check protects against, then do as they ask and record
that the stage was not checked.

## Phase 1: Baseline

Work through the stages in order. One slice of the vocabulary at a time.

### Stage 0. Purpose and slice

Ask the person, then write `notes/00-purpose.md`: what the alignment is for; the scopes, and which is their own; the
slice, described by theme and not by a list of words; who will use the map; the version cut-off date.

**Check:** the purpose, the slice and the own scope.

### Stage 1. Sources

Find every relevant source, using the checklist in the method: every specification in the own scope, **including the
umbrella specification**; the group's own papers, tools and registries; glossaries at every level; the other
community's specifications and glossaries; documents the sources build on.

Pin each one: for a git repository, the commit that `main` pointed to at the cut-off (check merge times as well as
commit dates); for a page or document, the version or date and a hash of the copy read. Record what you could not
reach and what you left out, with reasons.

Add each source's row to `data/sources.csv` yourself (ID, title, scope, role, community, link, licence, extraction).
Then pin it:

```
ta pin RUN --source-id ID --repo-dir <local clone> --cutoff 2026-12-01T12:00:00Z   # git: fetches, then the commit main pointed to
ta pin RUN --source-id ID --file <downloaded copy>                                  # a page or document: a sha256 hash
```

The script reports any commit written before the cut-off but merged after it. If the person has no local clone, ask
them to clone the repository, or record the version by hand and say it was not checked.

Write `data/sources.csv`.

**Check:** nothing important is missing; every version is exact.

### Stage 2. Rules

Draft `notes/02-rules.md` with the person: the impacts of divergence, the 0/1/2 scoring, the priority rules, the
quoting order, any extra columns, and who checks each stage. Use the method's defaults unless the person changes them.

**Check:** the group agrees the rules before anything is scored.

### Stage 3. Extract

For each source, take the slice's terms into `data/terms.csv`. Use an extractor where the source is machine-readable;
read the rest yourself, following the quoting order (defining sentence, then requirement sentence, then first use).

```
ta extract RUN --source-id ID --kind spec-up-t --path <repo>/spec/terms-definitions --root <repo> \
   --link-base https://github.com/<owner>/<repo>/blob/<pinned commit> [--words a,b,c]
ta extract RUN --source-id ID --kind respec --path <saved page>.html --link-base <published URL>/ [--words a,b]
ta extract RUN --source-id ID --kind markdown --path <glossary folder> [--root ... --link-base ...] [--words ...]
ta extract RUN --source-id ID --kind body-text --path <folder or file> --words "word one,word two" [--root ... --link-base ...]
```

- `spec-up-t` reads `[[def: …]]`, `[[tref: …]]` and `[[xref: …]]` and the first `~` paragraph.
- `respec` reads `<dfn>` terms and the text of the `<dd>` or paragraph that holds them.
- `markdown` reads front matter (`term`, `glossaryText`) or the first heading and paragraph (eSSIF-Lab style).
- `body-text` follows the quoting order and keeps at most two quotes per word, with a note saying which kind each is.
  **Read every body-text quote yourself** and replace any that is unfair.
- `--words` limits extraction to the slice. Without it, every defined term is taken.
- For a source with no extractor (a PDF, a slide deck, a Google Doc export), add rows to `data/terms.csv` by hand, with
  the same columns, and say so in `notes`.

Skip any source the library already holds at the same version. Check the quotes for anything unsafe to publish.

**Check:** a sample of quotes against the sources, word for word; the fairness of body-text quotes.

### Stage 4. Crosswalk

1. Group the terms by concept, not by spelling. One word with two meanings is two concepts.
2. Record each term's four characteristics, from its quote only: kind, coverage (from definitions, not examples),
   conditions (flags, grouped as `group:value` where they can disagree), attribution. `?` where the quote does not say.
3. Set a provisional reference for each concept, or mark it `open`.
4. Record terms searched for and not found as *No counterpart*, naming the sources searched.

Fill the word axis, then check the `variant` rows by eye:

```
ta word RUN
```

Write `data/concepts.csv`, `data/characteristics.csv` and `data/mappings.csv`.

**Check:** the grouping is by meaning; no characteristic was read into a quote that does not state it. This is where
you are most likely to guess. Show the person every row where the evidence is 0 or 1.

### Stage 5. Anchor

Name the few concepts everything else rests on. For each, set out the options for the group's reference meaning as a
table of characteristic values. **Do not choose.** The group decides, and you record the decision with a link.
Mark each anchor `agreed-by-sources` or `agreed-by-group`.

Then derive the relations.

```
ta derive RUN                                       # every mapping against its concept's reference
ta compare RUN TERM_ID TERM_ID --concept ID         # any two terms, for example two groups' terms directly
ta check RUN                                        # the files against the data model, and anything unsafe
```

`derive` also fills `evidence` in `characteristics.csv`. Concepts whose reference is `open` are skipped and listed; use
`compare` for them until the group decides. `check` lists the rows with thin evidence, which are the ones to show the
person.

Only the person sets an `override`, with a reason.

**Check:** the anchor decisions; a sample of derived relations against the rules.

### Stage 6. Prioritise

Score each concept 0, 1 or 2 against each impact. Give a 2 only where you can point to a quoted requirement, field or
definition. Apply the priority rules. Group concepts into clusters. Write `notes/priorities.md`, with a list headed
"Possible harm, low score" for the group to consider raising.

```
ta prioritise RUN
```

It applies the method's default rules, keeps any `raised` marker, and lists "possible harm, low score" (I3 = 2 but not
P1). If the group agreed different rules at stage 2, apply theirs by hand and say so.

**Check:** whether harm is under-weighted; any concept the group wants to raise.

### Stage 7. Propose homes

For the own scope only. For each concept, propose the owning group (never a person), the term's scope and a draft
action. Each owner accepts or rejects.

**Check:** each proposed owner's answer.

### Stage 8. Publish

Build the outputs. Do not publish, post or push anything: the person shares through the group's own process.

Write the headline, lede and findings into `map-overlay.json` (`about.headline`, `about.lede`, `about.findings`,
each finding with `title`, `text` and `concept_id`), with plain labels if useful (`scope_labels`, `theme_labels`,
`impact_labels`, `source_short`). Then:

```
ta check RUN
ta build RUN
```

This writes `out/map-data.json`, `out/register.csv`, `out/skos.ttl` and `out/alignment-map.html` (the template in
`assets/` with the run's data inside). The page needs no internet connection. The shape of `map-data.json` is in
`reference/map-data-schema.md`.

Draft the map's headline and up to five findings in plain words, each traceable to rows in the data. Mark them as a
draft for the person to rewrite. Open the map and read the top as a newcomer would.

**Check:** the headline findings are true to the data; everything unreviewed is labelled in words; nothing private.

## Phase 2: Maintain

- **Add, amend or retire a term** (own scope only): help the person fill in the right issue form. Search the library
  and the register for clashes first. Say whether a change looks editorial or substantive (substantive if it changes
  a characteristic, or anything a conformance test could check); if in doubt, substantive. The owning group decides.
- **Add a source:** pin it, extract its terms, map them to existing concepts (a new concept only where none fits),
  record characteristics, derive, rebuild. Within the own scope, raise false friends as Add or Amend issues.
- **Re-check the sources:** compare each source with its pinned version, list what changed with old and new quotes
  side by side, update, rebuild.

```
ta recheck RUN --source-id ID --repo-dir <local clone> --to origin/main
```

It lists each quote that has changed or gone. Show the old and new text side by side, update the rows, pin the new
version, then `derive`, `check` and `build` again.

Each of these ends with the same human check as the baseline stages.

## Files in this skill

```
SKILL.md                       these instructions
scripts/ta.py                  init, pin, extract, word, derive, compare, prioritise, check, build, recheck
reference/method.md            the method (v0.2)
reference/data-model.md        the CSV files and the derivation rules
reference/map-data-schema.md   the JSON shape the map page reads
assets/alignment-map.html      the map template
```


## What to tell the person at the end

Where the files are; what was checked, and by whom; what is still marked `not yet reviewed`; the questions the group
still has to decide (open reference meanings, concepts to raise, owners who have not answered). Do not describe the
work as agreed, reviewed or final unless the person has said so.
