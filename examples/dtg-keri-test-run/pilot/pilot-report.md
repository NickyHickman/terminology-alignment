# Pilot: mapping on two axes (word and meaning), with characteristics

> 4 Dec 2026. AI-drafted (Claude). The characteristic values are Claude's readings of the quotes, not yet reviewed by
> Nicky. Concepts: TA-012 delegation, TA-011 principal, TA-018 controller (93 mappings, DTG and KERI, plus the library).
> Files: `characteristics.csv`, `mappings-two-axis.csv`; script `../scripts/pilot_characteristics.py`.

## What was tried

- **Word axis:** `same`, `variant` (compound, inflection, abbreviation) or `different`, worked out by script.
- **Meaning axis:** for each term, four characteristics, read from its quote:
  - **kind:** what it is, or what is passed;
  - **coverage:** who or what it applies to, taken from definitions only, not examples;
  - **conditions:** flags such as `mech:credential` or `hops:single`; flags in the same group that disagree count as a
    difference;
  - **attribution:** whose act it counts as.
- **Relation, derived:**
  - kind differs → *Related*;
  - otherwise coverage differs → *Broader* or *Narrower*;
  - otherwise conditions or attribution differ → *Close match*;
  - otherwise → *Exact match* (or *Consistent* if fewer than three characteristics are known).
- **Deviation:** the number of characteristics that differ, and which ones.
- **Cell:**
  - *a*: same word, different meaning;
  - *b*: different word, same meaning;
  - *c*: same word, same meaning;
  - *d*: no counterpart;
  - *e*: different word, different meaning.

## Results

| | Delegation | Principal | Controller |
|---|---|---|---|
| a: same word, different meaning | 26 | 8 | 13 |
| b: different word, same meaning | 2 | 0 | 2 |
| c: same word, same meaning | 8 | 7 | 11 |
| d: no counterpart | 0 | 1 | 0 |
| e: different word, different meaning | 2 | 1 | 2 |
| not enough evidence | 9 | 1 | 0 |

- **The cells agree with the test agent's labels in 72 of 83 rows that have evidence (87%).**
  - 8 of the 11 disagreements are one pattern. The agent said *Close match* where the characteristics show a
    coverage difference, so *Broader* or *Narrower*. Examples: ToIP delegation covers parties only, while the
    Credentials VDC also covers agents and devices; the KERI controller can be a group (multi-sig). The
    characteristics keep the direction, which the agent's label lost.
  - 1 is a real difference of reading: is "account controller" the same kind as an identifier controller?
  - 1 is thin evidence.
- **10 of 93 rows (11%) give no basis for any label.** These are uses in the body text with nothing said about meaning.
  The agent labelled them anyway. (One is a KERI glossary entry imported from ToIP with no text of its own.) The `evidence` column (characteristics known, out of 4) makes this visible.

## What comparing pairs found

Any two terms can be compared directly from their characteristics, with no new judgement:

- **KERI ACDC delegated authority is close to VTI's delegate** (both are bounded permissions; they differ only on the
  mechanism). It is **related, not close, to the Credentials VDC** (different kind). For KERI interoperability, ACDC
  authority chains map to VTI's access model, not to the VDC.
- **The white paper's principal agrees with ToIP's** (a party only). Both are narrower than VTI's, which lets a
  software agent be a principal.
- **A possible clash within DTG that the agent marked Aligned:** the Credentials design note says a delegation is
  "single-hop", while the ZKP TF describes a "delegation chain" with nested hops. This needs a person to check.
- VTI's delegate against the Credentials VDC: deviation 3 (kind, coverage, mechanism). ToIP's delegation against the
  VDC: deviation 1 (coverage). Both are cell *a*, but they differ greatly in severity.

## Findings for the method and data model

1. **Two axes work.** The four cells answer the four questions, the same way within and across scopes.
2. **Keep the relation in categories (as SKOS does), and add the deviation as a count.** Don't use a single scale from
   −1 to +1: direction (broader or narrower) and distance are different things. Cell *a* plus the deviation gives the
   severity of a false friend: 1 is overlapping, 3 or more is a different thing altogether.
3. **The four general characteristics fitted all three concepts,** but each concept needs its own list of values
   (kinds of delegation, kinds of controller). That list should be agreed at stage 5 (Anchor). Stage 5 then becomes
   "agree the characteristics and the reference values", which also fixes the ordering problem between stages 4 and
   5 that the test found.
4. **Rules needed:** take coverage from definitions only; put condition flags in groups (`mech:`, `hops:`); report a
   contradiction even when the kind is unknown. The first version of the derivation rule was wrong (any coverage
   difference plus another became *Related*); this was fixed in the pilot.
5. **People must be able to override the derived relation,** with a reason. The account-controller case shows why.
6. **Cost:** characteristics take longer than one label per row (not measured in this pilot). They pay for
   themselves in pairwise comparison, in showing thin evidence, and in explaining every relation.

## Proposed changes to the data model

- New `characteristics.csv`: concept ID, term ID, kind, coverage, conditions, attribution, evidence.
- `concepts.csv`: add the allowed values for each characteristic, and the reference values (which may be `open`).
- `mappings.csv`: word, relation (derived), deviation, differs on, evidence, cell, override, override reason, checked by.
- The map gets a **"Do we understand each other?"** view: pick two groups and see the four lists.
