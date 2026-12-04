# The terminology-alignment skill

A Claude skill that carries out the [terminology alignment method](../../method.md). `SKILL.md` holds the instructions
Claude follows; `scripts/ta.py` does the repeatable parts. The skill stops for a person's check at the end of every
stage, and marks everything it writes "not yet reviewed".

## Install

- **Claude Code:** copy this folder (`terminology-alignment`) into `~/.claude/skills/` (for yourself) or into
  `.claude/skills/` in a project (for everyone working on it).
- **claude.ai:** download `terminology-alignment.zip` from the repository's `skill/` folder and upload it in your
  skill settings (Settings, Capabilities, Skills). Code execution must be turned on.

It needs Python 3.9 or later. Pinning and re-checking git sources also need `git` and a local clone of each source.

A first prompt:

```
Use the terminology-alignment skill. We are [your group]. We need to work with [the other groups, specifications or
stacks]. We want to know [your question]. Start at stage 0, and stop for my check at the end of each stage.
```

## How it was tested

On 4 December 2026, by Claude in WSL, on the DTG and KERI test run in `examples/dtg-keri-test-run`:

- **Derivation:** the pilot's three concepts (principal, delegation, controller; 93 mappings) were rebuilt as a v0.2
  run. `derive` gave the same relation as the pilot for all 93. The word axis differed on 4 rows, each an improvement
  (for example "control" against "controller" is now *variant*).
- **Pinning:** `pin` on the VTI specification, with a cut-off of 1 December 2026 12:00 UTC, gave `8e6b017`, the same
  commit as the original DTG run. Without fetching first, a stale clone gave an older commit; `pin` now fetches.
- **Extraction:** `spec-up-t` on the VTI specification's terms, `respec` on the VC Data Model 2.0, `markdown` on
  eSSIF-Lab's terms and `body-text` on the RAHP method files all produced quoted, linked rows.
- **Re-checking:** `recheck` found a quote that had been changed.
- **Checking:** `check` found three imported KERI terms with characteristics but no text of their own.
- **Building:** `build` produced the map, register and SKOS export. The SKOS file parses (620 triples), and the map
  renders with no script errors in a headless browser.

**Not yet tested:** a whole run by Claude following `SKILL.md` from stage 0, or any use by a second group.

## Licence

Instructions and reference documents: CC BY 4.0. `scripts/ta.py`: Apache 2.0.
