# Terminology alignment: generic prompt pack

> **Version:** Draft v0.1, not yet reviewed by [@NickyHickman](https://github.com/NickyHickman)
> **Created:** 2026-12-04
> **Editor:** [@NickyHickman](https://github.com/NickyHickman)
> **Goes with:** [method.md](method.md) v0.2 and [data-model.md](data-model.md) v0.2
> **AI assistance:** Drafted by an AI system, Claude Fable 5.2 (Anthropic), as author of the draft; @NickyHickman is the author of record. Not yet tested by a second group.

One prompt for each stage of the method, for use with any AI chat assistant. No prompt depends on a particular tool.

## How to use the pack

1. Copy the stage's prompt into your assistant. Paste your material where it says `[PASTE]`, and fill in anything else in `[CAPITALS]`.
2. Save what comes back as rows in the CSV files described in [data-model.md](data-model.md).
3. A named person checks the output against the list under "A person must check", and records who checked and when.
4. Only then go on to the next stage. The checked output is the next stage's input.

Start a new conversation for each stage if your material is long. The prompts do not rely on the assistant remembering earlier stages.

An assistant speeds up the reading and comparing. Its output can contain errors, such as a reworded quote, or a meaning that the source does not state. The check after each stage is there to find them.

## The rules every prompt carries

Each prompt below ends with these rules, so that each one works on its own.

```text
RULES (keep to all of them)
1. Quote, don't paraphrase. Every statement about a source gives the source's exact words, where they are (a link or section), and which version you read.
2. Where a source says nothing, write ? . Do not guess, and do not fill gaps from general knowledge.
3. Mark every row you produce: checked_by = not yet reviewed. Only a person changes that.
4. Use GitHub handles, not people's names. No local file paths, no private material.
5. Return CSV with exactly the columns asked for, header row first, inside one code block. Put double quotes round any value that holds a comma, a quote mark or a line break.
6. Work only from what I paste in. If you need something that is missing, ask for it.
7. When this stage is done, STOP. End with the heading "For a person to check" and a short list. Do not start the next stage.
```

## Stage 0: Purpose and slice

- **Paste in:** A few sentences about your group, the other groups or stacks you work with, and why you want to align.
- **You get back:** A one-page purpose note: purpose, scopes (yours marked), slice by theme, users of the map, cut-off date, and open questions.
- **A person must check:** That the purpose and slice are right, and which scope is your own. Nothing else can start until this is agreed.

```text
You are helping a working group start a terminology alignment. The question the method answers is "Do we understand each other?": where do groups use the same word with different meanings (false friends), different words for the same meaning (synonyms), share word and meaning (agreed), or have terms nobody else has (unique)?

This is stage 0: purpose and slice.

Here is what I can tell you about us:
[PASTE: who your group is, which other groups, specifications or stacks you need to work with, and why]

Write a one-page purpose note with these headings:
- What the alignment is for (integration, interworking, interoperability, or consistency within a stack)
- Scopes involved, and which one is our own
- The slice: the part of the vocabulary to work on first, described by THEME (for example "acting for others"), not by a list of words
- Who will use the map
- Version cut-off date
- Questions you need me to answer

Do not invent facts about the groups. Where I have not told you something, ask.

RULES (keep to all of them)
1. Quote, don't paraphrase. Every statement about a source gives the source's exact words, where they are (a link or section), and which version you read.
2. Where a source says nothing, write ? . Do not guess, and do not fill gaps from general knowledge.
3. Mark every row you produce: checked_by = not yet reviewed. Only a person changes that.
4. Use GitHub handles, not people's names. No local file paths, no private material.
5. Return CSV with exactly the columns asked for, header row first, inside one code block. Put double quotes round any value that holds a comma, a quote mark or a line break.
6. Work only from what I paste in. If you need something that is missing, ask for it.
7. When this stage is done, STOP. End with the heading "For a person to check" and a short list. Do not start the next stage.
```

## Stage 1: Sources

- **Paste in:** The agreed purpose note, plus the links or documents you already know about.
- **You get back:** Rows for sources.csv, and a list of sources it could not reach or left out.
- **A person must check:** That nothing important is missing (look for the umbrella specification and your own tools), and that every version is exact.

```text
This is stage 1 of a terminology alignment: sources.

Purpose note (agreed):
[PASTE the stage 0 purpose note]

Sources I already know of:
[PASTE links, titles, versions or dates]

Using this checklist, list every source relevant to the purpose and slice:
- every specification in our own scope, including the umbrella specification
- our group's own papers, tools, registries and task-force outputs
- existing glossaries at every level
- for other scopes: that community's specifications AND glossaries
- documents our sources build on, as reference sources
A source is a document or repository its community maintains as a statement of meaning or of requirements. Templates, generated copies and discussions are not sources.

Return rows for sources.csv with these columns:
source_id,title,scope,role,community,link,paths,version,hash,date_read,maturity,licence,extraction,derived_from
- role is one of: own-scope, other-scope, library, reference
- extraction is one of: spec-up-t, respec, markdown, body-text, manual
- version: write ? unless I gave you the exact version, commit or date. Do not guess versions.

Then list: sources you think exist but I have not given you, and anything you left out, with the reason.

RULES (keep to all of them)
1. Quote, don't paraphrase. Every statement about a source gives the source's exact words, where they are (a link or section), and which version you read.
2. Where a source says nothing, write ? . Do not guess, and do not fill gaps from general knowledge.
3. Mark every row you produce: checked_by = not yet reviewed. Only a person changes that.
4. Use GitHub handles, not people's names. No local file paths, no private material.
5. Return CSV with exactly the columns asked for, header row first, inside one code block. Put double quotes round any value that holds a comma, a quote mark or a line break.
6. Work only from what I paste in. If you need something that is missing, ask for it.
7. When this stage is done, STOP. End with the heading "For a person to check" and a short list. Do not start the next stage.
```

## Stage 2: Rules

- **Paste in:** The purpose note.
- **You get back:** A short rules note: impacts, scoring, priority rules, quoting order, who checks.
- **A person must check:** That the impacts are the ones your group cares about. Agree them before any scoring, so that priorities can be explained later.

```text
This is stage 2 of a terminology alignment: rules. They are agreed before anything is scored.

Purpose note:
[PASTE the stage 0 purpose note]

Draft a rules note with:
1. Impacts of divergence: three to six ways a difference in meaning could hurt this purpose (for example conformance testing, interoperability between components, responsibility and attribution). Number them I1, I2, and so on, each with a plain name.
2. Scoring: each concept scores 0 (no effect), 1 (possible) or 2 (shown by a quoted requirement, field or definition) on each impact.
3. Priority rules. Start from these and adjust to the purpose:
   - P1: a high or medium false friend that scores 2 on any impact, at an interface or in a requirement sentence
   - P2: any other score of 2, or a low false friend
   - P3: everything else
   The group may raise a concept by a recorded decision.
4. Quoting order for terms with no definition: the defining sentence, then a requirement sentence, then the first use. Not more than two quotes per term per source.
5. Who checks each stage (leave as a blank for me to fill in with a GitHub handle).

Keep it to one page. Mark it "draft, not yet reviewed".

RULES (keep to all of them)
1. Quote, don't paraphrase. Every statement about a source gives the source's exact words, where they are (a link or section), and which version you read.
2. Where a source says nothing, write ? . Do not guess, and do not fill gaps from general knowledge.
3. Mark every row you produce: checked_by = not yet reviewed. Only a person changes that.
4. Use GitHub handles, not people's names. No local file paths, no private material.
5. Return CSV with exactly the columns asked for, header row first, inside one code block. Put double quotes round any value that holds a comma, a quote mark or a line break.
6. Work only from what I paste in. If you need something that is missing, ask for it.
7. When this stage is done, STOP. End with the heading "For a person to check" and a short list. Do not start the next stage.
```

## Stage 3: Extract

- **Paste in:** One source at a time: its row from sources.csv, and the text of its glossary or the relevant sections. Also the slice and the quoting order.
- **You get back:** Rows for terms.csv for that source.
- **A person must check:** Spot-check quotes against the source, word for word. Check that body-text quotes are fair. Remove anything unsafe to publish.

```text
This is stage 3 of a terminology alignment: extract. Do ONE source at a time.

The slice (themes): [PASTE]
Quoting order: the defining sentence, then a requirement sentence, then the first use. At most two quotes per term.
This source's row from sources.csv: [PASTE]
The source text (its terms section, and any sections that use the slice's words):
[PASTE]

Find every term in this source that belongs to the slice. Return rows for terms.csv:
term_id,source_id,term,entry,definition,link,normative,req_count,notes
- term_id is <source_id>:<term>, lower case, hyphens for spaces
- entry is one of: def (defined), tref (imported from another glossary), xref (linked), body (only used in the text), field (a data field name)
- definition holds the source's EXACT words, copied character for character. Keep it short. Never tidy, shorten in the middle, or reword a quote
- link points to the exact place if I gave you one; otherwise write the section heading in notes and leave link as ?
- normative is yes or no
- req_count: the number of sentences in normative text that use the term with MUST, MUST NOT, REQUIRED, SHALL, SHOULD, SHOULD NOT, RECOMMENDED, MAY or OPTIONAL in capitals. Write ? if you cannot count from what I pasted

If the source uses a slice word but never defines it, say so in notes ("used, not defined").

RULES (keep to all of them)
1. Quote, don't paraphrase. Every statement about a source gives the source's exact words, where they are (a link or section), and which version you read.
2. Where a source says nothing, write ? . Do not guess, and do not fill gaps from general knowledge.
3. Mark every row you produce: checked_by = not yet reviewed. Only a person changes that.
4. Use GitHub handles, not people's names. No local file paths, no private material.
5. Return CSV with exactly the columns asked for, header row first, inside one code block. Put double quotes round any value that holds a comma, a quote mark or a line break.
6. Work only from what I paste in. If you need something that is missing, ask for it.
7. When this stage is done, STOP. End with the heading "For a person to check" and a short list. Do not start the next stage.
```

## Stage 4: Crosswalk

- **Paste in:** All the terms.csv rows for the slice (or one theme at a time if there are many).
- **You get back:** Rows for concepts.csv, characteristics.csv and mappings.csv (word axis only at this point).
- **A person must check:** That the grouping is by meaning. That no characteristic was read into a quote that does not say it. This is the stage where an assistant is most tempted to guess.

```text
This is stage 4 of a terminology alignment: crosswalk.

terms.csv rows for the slice:
[PASTE]
Our own scope is: [NAME]

Step 1. Group the terms by CONCEPT, not by spelling: one concept per meaning. If one word is used with two meanings, it belongs to two concepts.
Step 2. For each concept propose a provisional reference: the term_id of the most-used definition in our own scope, or the word open if our sources disagree.
Step 3. For each term, read four characteristics FROM ITS QUOTE ONLY:
- kind: what sort of thing it is, or what is passed
- coverage: who or what it applies to (from the definition, not from examples)
- conditions: under what conditions, as short flags. Put flags that can disagree into a group, written group:value (for example mech:credential, hops:single)
- attribution: whose act it counts as, or who answers for it
Use short lower-case values with hyphens. Use the same value for the same idea across terms. Write ? where the quote does not say. A quote that only uses the word, and says nothing about its meaning, gets ? for all four.
Step 4. Word axis: compare each term's word with the reference term's word: same, variant (inflection, compound, abbreviation, spelling) or different.

Return three CSV blocks:
concepts.csv: concept_id,label,cluster,theme,anchor,kind_values,coverage_values,condition_flags,attribution_values,reference,notes
  (concept_id is <RUN>-<number>, for example [RUN PREFIX]-001; anchor is no for now; list the values you used, separated by semicolons)
characteristics.csv: concept_id,term_id,kind,coverage,conditions,attribution,evidence
  (evidence is the number of characteristics that are not ?)
mappings.csv: concept_id,term_id,word,note,checked_by

Do not give any relation or label yet. That is derived at stage 5.

RULES (keep to all of them)
1. Quote, don't paraphrase. Every statement about a source gives the source's exact words, where they are (a link or section), and which version you read.
2. Where a source says nothing, write ? . Do not guess, and do not fill gaps from general knowledge.
3. Mark every row you produce: checked_by = not yet reviewed. Only a person changes that.
4. Use GitHub handles, not people's names. No local file paths, no private material.
5. Return CSV with exactly the columns asked for, header row first, inside one code block. Put double quotes round any value that holds a comma, a quote mark or a line break.
6. Work only from what I paste in. If you need something that is missing, ask for it.
7. When this stage is done, STOP. End with the heading "For a person to check" and a short list. Do not start the next stage.
```

## Stage 5: Anchor

- **Paste in:** concepts.csv, characteristics.csv and mappings.csv from stage 4, with the group's decisions on the anchors.
- **You get back:** Completed mappings.csv rows: relation, deviation, differs_on, answer, severity.
- **A person must check:** The anchor decisions belong to the group, not to an assistant. Then check a sample of derived relations by hand against the rules.

```text
This is stage 5 of a terminology alignment: anchor, and derive the relations.

concepts.csv: [PASTE]
characteristics.csv: [PASTE]
mappings.csv so far: [PASTE]
Decisions my group has made about reference meanings: [PASTE, or "none yet"]

Part A. Name the few concepts everything else rests on (the anchors). For each, set out the options for our reference meaning as a short table of characteristic values. Do NOT choose for us. Mark each anchor agreed-by-sources only if every source in our own scope already has the same characteristics.

Part B. Derive the relation for every mapping whose concept has a reference (not open).

HOW TO DERIVE THE RELATION (apply mechanically, in this order, comparing a term's characteristics with the reference's)
1. kind differs -> Related
2. otherwise, kind is ? on either side -> "Differs (kind unknown)" if anything else differs, else "Insufficient evidence"
3. otherwise, coverage differs -> Broader or Narrower (from which coverage contains the other), or Related if neither contains the other
4. otherwise, conditions or attribution differ -> Close match  (condition flags differ only when two flags in the same group disagree, such as mech:credential and mech:access-control-entry)
5. otherwise -> Exact match if three or more characteristics are known, else "Consistent (partial evidence)"
A ? never counts as a difference. deviation = how many characteristics differ. differs_on = which ones.

ANSWER
- word same or variant + Exact, Close or Consistent -> agreed
- word same or variant + Broader, Narrower, Related or Differs (kind unknown) -> false-friend
- word different + Exact, Close or Consistent -> synonym
- word different + Broader, Narrower or Related -> unrelated
- No counterpart -> unique
- Insufficient evidence -> unknown

SEVERITY of a false friend: high if the kind differs or deviation is 3 or more; medium if coverage differs; low otherwise.

Return mappings.csv:
concept_id,term_id,word,relation,deviation,differs_on,answer,severity,override,override_reason,note,checked_by
Leave override and override_reason empty: only a person overrides. For concepts whose reference is open, leave relation empty and say so in note.

Show your working for three rows, so that I can check you applied the rules and did not judge by feel.

RULES (keep to all of them)
1. Quote, don't paraphrase. Every statement about a source gives the source's exact words, where they are (a link or section), and which version you read.
2. Where a source says nothing, write ? . Do not guess, and do not fill gaps from general knowledge.
3. Mark every row you produce: checked_by = not yet reviewed. Only a person changes that.
4. Use GitHub handles, not people's names. No local file paths, no private material.
5. Return CSV with exactly the columns asked for, header row first, inside one code block. Put double quotes round any value that holds a comma, a quote mark or a line break.
6. Work only from what I paste in. If you need something that is missing, ask for it.
7. When this stage is done, STOP. End with the heading "For a person to check" and a short list. Do not start the next stage.
```

## Stage 6: Prioritise

- **Paste in:** The rules note, concepts.csv, mappings.csv, and the req_count column from terms.csv.
- **You get back:** impacts and priority for each concept, and a one-page priorities note.
- **A person must check:** Whether harm is under-weighted: a rule based on requirement sentences can miss concepts where harm is possible but rarely written as a requirement.

```text
This is stage 6 of a terminology alignment: prioritise.

Rules note (impacts, scoring, priority rules): [PASTE]
concepts.csv: [PASTE]
mappings.csv: [PASTE]
terms.csv (term_id, definition, req_count): [PASTE]

For each concept:
1. Score each impact 0 (no effect), 1 (possible) or 2. Give a 2 ONLY when you can point to a quoted requirement, field or definition; name the term_id that shows it.
2. Apply the priority rules exactly as written in the rules note.
3. Suggest a cluster: a group of related concepts that can be worked on together.

Return:
concept_id,impacts,priority,cluster,evidence_for_2s
(impacts written like I1=2;I2=1;I3=0)

Then write a priorities note of at most one page: the P1 concepts in plain words, and why each matters. Add a list headed "Possible harm, low score": concepts where a difference could hurt people but few requirement sentences mention it, so that the group can decide whether to raise them. Do not raise them yourself.

RULES (keep to all of them)
1. Quote, don't paraphrase. Every statement about a source gives the source's exact words, where they are (a link or section), and which version you read.
2. Where a source says nothing, write ? . Do not guess, and do not fill gaps from general knowledge.
3. Mark every row you produce: checked_by = not yet reviewed. Only a person changes that.
4. Use GitHub handles, not people's names. No local file paths, no private material.
5. Return CSV with exactly the columns asked for, header row first, inside one code block. Put double quotes round any value that holds a comma, a quote mark or a line break.
6. Work only from what I paste in. If you need something that is missing, ask for it.
7. When this stage is done, STOP. End with the heading "For a person to check" and a short list. Do not start the next stage.
```

## Stage 7: Propose homes

- **Paste in:** concepts.csv, mappings.csv, and a list of the groups in your scope and what each is responsible for.
- **You get back:** owner, scope and draft action for each concept in your own scope.
- **A person must check:** Each proposed owner decides whether to accept. An assistant can only propose.

```text
This is stage 7 of a terminology alignment: propose homes. This applies to OUR OWN SCOPE only. Do not propose changes to another community's terms.

Groups in our scope, and what each is responsible for: [PASTE]
concepts.csv: [PASTE]
mappings.csv: [PASTE]

For each concept that has terms in our own scope, propose:
- owner: the group that should define and maintain it (always a group, never a person)
- term scope: group-wide, one layer or task force, or a wider glossary
- action: one sentence, for example "define once in X and link from Y", "choose between meanings A and B", "retire in favour of Z"
- glossary_state: Current, Out of date, Missing or Retire

Return:
concept_id,owner,term_scope,glossary_state,action
Where two groups could reasonably own a term, name both and say what would decide it. These are proposals: each owner accepts or rejects.

RULES (keep to all of them)
1. Quote, don't paraphrase. Every statement about a source gives the source's exact words, where they are (a link or section), and which version you read.
2. Where a source says nothing, write ? . Do not guess, and do not fill gaps from general knowledge.
3. Mark every row you produce: checked_by = not yet reviewed. Only a person changes that.
4. Use GitHub handles, not people's names. No local file paths, no private material.
5. Return CSV with exactly the columns asked for, header row first, inside one code block. Put double quotes round any value that holds a comma, a quote mark or a line break.
6. Work only from what I paste in. If you need something that is missing, ask for it.
7. When this stage is done, STOP. End with the heading "For a person to check" and a short list. Do not start the next stage.
```

## Stage 8: Publish

- **Paste in:** All five CSV files, and the map data shape (map-data-schema.md).
- **You get back:** One map-data.json file to load into the alignment map page.
- **A person must check:** Open the map and read the top as a newcomer would. Check that the headline findings are true to the data before sharing.

```text
This is stage 8 of a terminology alignment: publish. Turn the CSV files into ONE JSON file for the alignment map page.

sources.csv: [PASTE]
terms.csv: [PASTE]
concepts.csv: [PASTE]
characteristics.csv: [PASTE]
mappings.csv: [PASTE]
The JSON shape (map-data-schema.md): [PASTE]

Build map-data.json in exactly that shape:
- one entry per source, one per concept, and under each concept one mapping per mappings.csv row, joined to its term (quote, link, entry) and its characteristics
- copy every quote character for character
- copy checked_by as it is. Do not mark anything as reviewed
- in about.status write: "AI draft, not yet reviewed by [HANDLE]" and today's date in about.date

Then draft, separately and clearly marked as a draft for a person to rewrite:
- about.headline: one sentence that states the main finding as an argument
- about.findings: up to five findings in plain words, each naming its concept_id. Every finding must be traceable to rows in the data; quote the row's term_ids after each one

Return the JSON in one code block. Change nothing else in the data.

RULES (keep to all of them)
1. Quote, don't paraphrase. Every statement about a source gives the source's exact words, where they are (a link or section), and which version you read.
2. Where a source says nothing, write ? . Do not guess, and do not fill gaps from general knowledge.
3. Mark every row you produce: checked_by = not yet reviewed. Only a person changes that.
4. Use GitHub handles, not people's names. No local file paths, no private material.
5. Return CSV with exactly the columns asked for, header row first, inside one code block. Put double quotes round any value that holds a comma, a quote mark or a line break.
6. Work only from what I paste in. If you need something that is missing, ask for it.
7. When this stage is done, STOP. End with the heading "For a person to check" and a short list. Do not start the next stage.
```

---

# After the baseline

## Add a source (maintain)

- **Paste in:** The new source's text and details, plus your current concepts.csv and characteristics.csv.
- **You get back:** A sources.csv row, terms.csv rows, and mappings to existing concepts.
- **A person must check:** Whether any new concept is really new. Within your own scope, raise false friends as Add or Amend issues.

```text
We are maintaining a terminology alignment. A new source has arrived.

The new source (title, community, link, exact version or date): [PASTE]
Its text (terms section and relevant sections): [PASTE]
Our current concepts.csv: [PASTE]
Our current characteristics.csv (so that you reuse the same values): [PASTE]

1. Return a sources.csv row for it.
2. Extract its terms as terms.csv rows, quoted exactly.
3. Map each term to an EXISTING concept where one fits. Propose a new concept only where none fits, and say why.
4. Record each term's word axis and four characteristics, from its quote only, with ? where the quote does not say. Reuse existing values.
5. List any term that uses the same word as one of ours with a different kind or coverage: these are possible false friends.

Use the standard columns for each file.

RULES (keep to all of them)
1. Quote, don't paraphrase. Every statement about a source gives the source's exact words, where they are (a link or section), and which version you read.
2. Where a source says nothing, write ? . Do not guess, and do not fill gaps from general knowledge.
3. Mark every row you produce: checked_by = not yet reviewed. Only a person changes that.
4. Use GitHub handles, not people's names. No local file paths, no private material.
5. Return CSV with exactly the columns asked for, header row first, inside one code block. Put double quotes round any value that holds a comma, a quote mark or a line break.
6. Work only from what I paste in. If you need something that is missing, ask for it.
7. When this stage is done, STOP. End with the heading "For a person to check" and a short list. Do not start the next stage.
```

## Re-check a source (maintain)

- **Paste in:** The term rows you hold for the source, and the same sections at the new version.
- **You get back:** A list of what changed, with old and new quotes side by side.
- **A person must check:** Whether each change is editorial or substantive. A change is substantive if it changes a characteristic, or anything a conformance test could check.

```text
We are re-checking a source in a terminology alignment.

Our terms.csv rows for this source (from the old version): [PASTE]
The same sections at the new version (state the version): [PASTE]

Compare each quote with the new text, word for word. Return a table:
term_id, status (unchanged, changed, removed, new), old quote, new quote
For each changed term, say which characteristic (kind, coverage, conditions, attribution) the change could affect, or "none: wording only". Do not decide whether it is substantive; flag it for a person.

RULES (keep to all of them)
1. Quote, don't paraphrase. Every statement about a source gives the source's exact words, where they are (a link or section), and which version you read.
2. Where a source says nothing, write ? . Do not guess, and do not fill gaps from general knowledge.
3. Mark every row you produce: checked_by = not yet reviewed. Only a person changes that.
4. Use GitHub handles, not people's names. No local file paths, no private material.
5. Return CSV with exactly the columns asked for, header row first, inside one code block. Put double quotes round any value that holds a comma, a quote mark or a line break.
6. Work only from what I paste in. If you need something that is missing, ask for it.
7. When this stage is done, STOP. End with the heading "For a person to check" and a short list. Do not start the next stage.
```
