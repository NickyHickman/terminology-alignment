# Terminology alignment

> **Status:** Draft for review, not yet reviewed by [@NickyHickman](https://github.com/NickyHickman). Nothing here is
> agreed by any working group.
> **Editor:** [@NickyHickman](https://github.com/NickyHickman)
> **AI assistance:** Drafted with an AI assistant (Claude); see each file's header.

A method for answering one question between groups that need to work together: **do we understand each other?**
- Where do we use the same word but mean something different?
- Where do we use different words for the same meaning?
- Which words and meanings do we share?
- Which are unique to one group, and so need to be learned?

It came out of terminology work in the ToIP Decentralized Trust Graph Working Group (DTGWG). This repository is a place
to look at it and try it before anyone decides whether to adopt it. Nothing here changes any working group's
repository.

## What is here

| | What it is |
|---|---|
| [method.md](method.md) | The method, with a one-page summary at the top |
| [data-model.md](data-model.md) | The linked CSV files behind the term library and an alignment run |
| [Issue forms](../../issues/new/choose) | **Add a term**, **Amend a term**, **Retire a term** and **Add a source**. Try them here: issues in this repository change nothing elsewhere. They are set up for DTG as an example |
| [examples/dtg-keri-test-run](examples/dtg-keri-test-run) | A test of the method on part of the DTG terminology (acting for others, and the entity model) and the KERI suite |

## The test run

A fresh AI agent ran method v0.1 without seeing the earlier DTG work. A pilot then tried the two-axis mapping (word and
meaning) on three concepts. **All judgements in it are AI-drafted and not yet reviewed.** It is an example of what the
method produces, not a statement of what any group means.

- [The alignment map](https://nickyhickman.github.io/terminology-alignment/examples/dtg-keri-test-run/out/alignment-map.html)
  (on GitHub Pages, once enabled)
- [Test report](examples/dtg-keri-test-run/notes/99-test-report.md) and [method log](examples/dtg-keri-test-run/notes/method-log.md)
- [Comparison with the earlier DTG register](examples/dtg-keri-test-run/notes/comparison.md)
- [Two-axis pilot](examples/dtg-keri-test-run/pilot/pilot-report.md)
- The method as it was for the test: [method-v0.1](examples/dtg-keri-test-run/method-v0.1)

The test run uses the v0.1 data model. Its concept IDs (`TA-001` and so on) are not the same as the IDs in the DTG
register in `trustoverip/dtgwg-general`. To rebuild its outputs: `python3 scripts/build.py` in the example's folder.
Re-extracting needs the source repositories, pinned as in `data/sources.csv`.

## How to comment

- Open an issue here, or comment in the DTGWG [Terminology Discussions](https://github.com/trustoverip/dtgwg-general/discussions/categories/terminology).
- Or try the forms, as if proposing a real term.

If the working group wants to adopt the method, it can move into [`trustoverip/vti-glossary`](https://github.com/trustoverip/vti-glossary)
by pull request.

## Licence

- **Documents and data** (Markdown, CSV, the map and the SKOS export): [CC BY 4.0](LICENSE).
- **Scripts** (`*.py`): [Apache 2.0](LICENSE-CODE).
- **Quotes from sources** in the data files stay under their own licences, which are listed in each run's
  `data/sources.csv`. They are short, attributed and linked to the source.
