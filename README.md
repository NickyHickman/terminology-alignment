# Terminology alignment

> **Status:** Draft for review, not yet reviewed by [@NickyHickman](https://github.com/NickyHickman). Nothing here is
> agreed by any working group. The method has not been reviewed or adopted by the ToIP Concepts and Terminology
> Working Group (CTWG).
> **Editor:** [@NickyHickman](https://github.com/NickyHickman)
> **AI assistance:** Drafted with AI assistants (Claude); see each file's header.

A general method for comparing the terms that different groups use. It helps people identify what they need to talk
about, and where problems could arise from misunderstanding. For each term it shows:
- where groups use the same word with different meanings (false friends);
- where they use different words for the same meaning (synonyms);
- which words and meanings they share (agreed);
- which belong to one group only (unique).

The method supports the CTWG's tooling and approach: each group keeps its own glossary, and the method compares them.
The examples come from the ToIP Decentralized Trust Graph Working Group (DTGWG). This repository is a place to look at
the method and try it before anyone decides whether to adopt it. Nothing here changes any working group's repository.

## Pages

- [The method at a glance](https://nickyhickman.github.io/terminology-alignment/pages/method.html)
- [Alignment map](https://nickyhickman.github.io/terminology-alignment/pages/alignment-map.html), with the test run as
  the example
- [How to use it](https://nickyhickman.github.io/terminology-alignment/pages/use.html): by hand, with any AI assistant,
  or with Claude

## Files

| File | What it holds |
|---|---|
| [method.md](method.md) | The method, with a one-page summary at the top |
| [data-model.md](data-model.md) | The linked CSV files behind the term library and an alignment run |
| [map-data-schema.md](map-data-schema.md) | The data file that the alignment map reads |
| [pages/generic-prompts.md](pages/generic-prompts.md) | Prompts for each stage, for use with any AI assistant |
| [Issue forms](../../issues/new/choose) | **Add a term**, **Amend a term**, **Retire a term** and **Add a source**. Issues in this repository change nothing elsewhere. The forms are set up for DTG, as an example |
| [examples/dtg-keri-test-run](examples/dtg-keri-test-run) | A test of the method on part of the DTG vocabulary (acting for others, and the entity model) and the KERI suite |
| [pages/_source](pages/_source) | The source of the three pages |
| [skill/terminology-alignment](skill/terminology-alignment) | A Claude skill that carries out the method, with one script (`ta.py`) for the repeatable parts. [terminology-alignment.zip](skill/terminology-alignment.zip) is the same, packaged for claude.ai |

## The test run

An AI agent ran method v0.1 without seeing the earlier DTG work. A pilot then compared three concepts (principal,
delegation and controller) on word and meaning, as in method v0.2. **All judgements in it are AI-drafted and not yet
reviewed.** It shows what the method produces. It is not a statement of what any group means.

- [Test report](examples/dtg-keri-test-run/notes/99-test-report.md) and [method log](examples/dtg-keri-test-run/notes/method-log.md)
- [Comparison with the earlier DTG register](examples/dtg-keri-test-run/notes/comparison.md)
- [Two-axis pilot](examples/dtg-keri-test-run/pilot/pilot-report.md)
- The method as it was for the test: [method-v0.1](examples/dtg-keri-test-run/method-v0.1)

The test run uses the v0.1 data model. Its concept IDs (`TA-001` and so on) differ from the IDs in the DTG register in
`trustoverip/dtgwg-general`.

To rebuild the map and pages, in `examples/dtg-keri-test-run`:

```
python3 scripts/pilot_characteristics.py
python3 scripts/build_map_data.py
python3 ../../pages/_source/build.py out/map-data.json ../../pages
```

Re-extracting the terms needs the source repositories, pinned as in `data/sources.csv`.

## How to comment

- Open an issue here, or comment in the DTGWG [Terminology Discussions](https://github.com/trustoverip/dtgwg-general/discussions/categories/terminology).
- Or try the issue forms, as if proposing a real term.

If the working group wants to adopt the method, it can move into [`trustoverip/vti-glossary`](https://github.com/trustoverip/vti-glossary)
by pull request.

## Licence

- **Documents and data** (Markdown, CSV, the pages, the map data and the SKOS export): [CC BY 4.0](LICENSE).
- **Scripts** (`*.py`): [Apache 2.0](LICENSE-CODE).
- **Quotes from sources** in the data files stay under their own licences, which are listed in each run's
  `data/sources.csv`. They are short, attributed and linked to the source.
