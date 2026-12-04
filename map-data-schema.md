# Alignment map: the shape of map-data.json

> **Version:** Draft v0.1, not yet reviewed by [@NickyHickman](https://github.com/NickyHickman)
> **Created:** 2026-12-04
> **Editor:** [@NickyHickman](https://github.com/NickyHickman)
> **Goes with:** `alignment-map.html`, [method.md](method.md) v0.2 and [data-model.md](data-model.md) v0.2
> **AI assistance:** Drafted by an AI system, Claude Fable 5.2 (Anthropic), as author of the draft; @NickyHickman is the
> author of record.

`alignment-map.html` is a template. It reads one JSON object, embedded in the page in
`<script type="application/json" id="map-data">`. A reader can also load another file with the page's "Use your own
data" control; that file stays on their computer.

To build a map: replace the contents of that script element with your JSON. Inside the element, write `</` as `<\/`.

## What changed from the test run's map-data.json

**Nothing has to change.** The page reads the test run's file as it is. Everything below marked *optional, new* is an
addition. `map-data.sample.json` is the test run's file with those additions filled in.

| Addition | Why |
|---|---|
| `about.headline`, `about.lede`, `about.findings` | So that the page opens with an argument and the findings, in plain words |
| `about.scope_labels`, `theme_labels`, `impact_labels`, `value_labels` | Plain labels in place of codes |
| `about.default_pair` | Which two sides the "Do we understand each other?" view opens on |
| `sources[].short` | A short name for each source |
| `concepts[].provisional_reference` | The term compared against, when `reference` is `open` |
| `two_axis.answer`, `severity`, `override`, `override_reason` | The data model's v0.2 columns. The page still accepts `cell` |

## The object

```
{ "about": {...}, "sources": [...], "concepts": [...] }
```

### about

| Field | Holds |
|---|---|
| `title` | The run's title |
| `status` | The review status, in words. Shown first, on every view. For example "AI draft, not yet reviewed by @handle" |
| `date` | YYYY-MM-DD |
| `own_scope` | The `scope` value of the group whose run this is |
| `headline` | *Optional, new.* One sentence that states the main finding as an argument. If absent, the title is used |
| `lede` | *Optional, new.* Two or three sentences: what was compared, and what the map is and is not |
| `findings` | *Optional, new.* Up to about five: `{ "title", "text", "concept_id" }`. Plain words. `concept_id` links to the evidence |
| `scope_labels` | *Optional, new.* `{ "dtg": "DTG", "keri": "KERI suite" }`. Default: the scope in capitals |
| `theme_labels` | *Optional, new.* `{ "acting-for": "Acting for others" }`. Default: the theme with hyphens removed |
| `impact_labels` | *Optional, new.* `{ "I1": "Conformance and assurance testing" }`. Default: the code |
| `value_labels` | *Optional, new.* Plain labels for characteristic values, such as `{ "act-in-name": "the power to act in someone's name" }`. Default: hyphens removed, `mech:` shown as "mechanism:" |
| `default_pair` | *Optional, new.* Two selections, each `scope:<scope>` or `source:<source_id>` |
| `cells` | Ignored by the page (it has its own labels) |

### sources[]

As `sources.csv`: `source_id`, `title`, `scope`, `role`, `community`, `link`, `version`, `maturity`.

- `short` is *optional, new*: a short name, such as "VTI specification". Default: the title.
- `role`: the page shows `in-scope` and `own-scope` as "Own scope", and `across-scope` and `other-scope` as "Other
  scope". The data model's v0.2 values are `own-scope`, `other-scope`, `library`, `reference`.
- The order of the list is the order of sources on the page. The own scope is always shown first.

### concepts[]

| Field | Holds |
|---|---|
| `concept_id` | The ID. Hidden on the page, behind "codes" |
| `label` | "Short name: longer description". The part before the first colon is the concept's name on the page |
| `theme`, `cluster`, `priority`, `impacts`, `owner`, `action` | As `concepts.csv`. `impacts` as `I1=2;I2=1` |
| `reference` | A `term_id`, or `open` |
| `provisional_reference` | *Optional, new.* A `term_id`. Used when `reference` is `open` and the terms were still compared against something |
| `pilot` | Ignored. The page looks for `two_axis` on the mappings |
| `mappings` | The list below |

### concepts[].mappings[]

| Field | Holds |
|---|---|
| `term_id`, `source_id`, `term` | The term. An empty `term` means "searched, none found" |
| `quote` | The source's exact words |
| `link` | The exact place. Only `http` and `https` links are shown |
| `entry` | `def`, `tref`, `xref`, `body` or `field` |
| `note` | Where the difference matters |
| `checked_by` | A GitHub handle, or `not yet reviewed` |
| `characteristics` | `{ "kind", "coverage", "conditions", "attribution" }`. Values separated by semicolons; `?` where not stated |
| `two_axis` | See below. If present, the mapping is shown as compared on characteristics |
| `v01_label` | The single label from method v0.1. Used only when `two_axis` is absent, and marked "v0.1 label" on the page |

### two_axis

| Field | Holds |
|---|---|
| `word` | `same`, `variant`, `different` or `none` |
| `relation` | The derived relation, in the data model's words |
| `deviation` | A number, or a number as text |
| `differs_on` | For example `kind;coverage;conditions(mech)` |
| `evidence` | `3/4`, or a number from 0 to 4 |
| `answer` | *New.* `agreed`, `false-friend`, `synonym`, `unique`, `unrelated` or `unknown` |
| `cell` | Accepted in place of `answer`: `a` false friend, `b` synonym, `c` agreed, `d` unique, `e` unrelated, `?` unknown, `a?` possible false friend |
| `severity` | *New.* `high`, `medium` or `low`. If absent, the page works it out from `differs_on` and `deviation` |
| `override`, `override_reason` | *New.* A relation set by a person, and why. The page shows both, and the derived relation |

## What the page works out for itself

The build script stays the authority. The page derives only what the file cannot hold:

1. **Any two sides, pair by pair.** For the "Do we understand each other?" view, where both terms have
   `characteristics`, the page applies the data model's derivation rule to the pair directly. The JavaScript function
   `derive` mirrors `pilot_characteristics.py`; if the rule changes, change both.
2. **The word axis for a pair.** A simple comparison of the two terms' words: equal or plural gives `same`; one
   containing the other, a shared stem of five letters or more, or an abbreviation gives `variant`; otherwise
   `different`. It is a heuristic. A better word axis from the build script could be added to the file later.
3. **An answer for v0.1 labels.** Where a mapping has no `two_axis`, the page turns its `v01_label` into one of the four
   answers, using the word comparison. In the pair view, two v0.1 terms are compared only through the reference
   meaning (both agree with it, or one differs). These rows are marked "estimate from v0.1 labels". They need checking
   and will disappear as concepts are compared on characteristics.

## Things noticed in the sample data, for the build script

- `about.status` named three concept IDs. The sample replaces them with the concepts' names.
- `keri-suite-glossary:delegation` has characteristics but an empty quote. A term with no quote should have `?` for all
  four.
- The impact labels (I1 to I5) in the sample are taken from the order in method.md's stage 2 example. Please confirm
  the order.
- Some quotes carry Markdown from the source (`**VTI-ACL-071**`, backticks). The page shows them as they are.
