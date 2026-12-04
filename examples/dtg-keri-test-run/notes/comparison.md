# Comparison: blind test run against the original DTG register (slice only)

> 4 Dec 2026. AI-drafted (Claude, the session that did the original work), not yet reviewed by Nicky.
> Original: `dtgwg-general/terminology/register.csv` (71 rows, 1 Dec). Test: `data/concepts.csv` (43 concepts).

## Coverage

About 22 original rows fall in the slice (cluster A, the foundation rows, and the identity, membership and community
rows that the entity model touches). The test found a concept for almost all of them:

| Original | Test |
|---|---|
| TA-001 Delegation and authority | TA-012 Delegation and TA-013 Authority: already split, as the original's draft action proposed |
| TA-002 Principal | TA-011 |
| TA-003 Guardian | TA-040 (P2, was P1) |
| TA-004 Agent and trust agent | TA-009 AI agent, TA-010 Acting under granted authority, TA-026 VTA |
| TA-005 Consent | TA-042 |
| TA-055 Party and entity | TA-001 Entity and TA-002 Party |
| TA-056 Node and node type | TA-003 (P2, was P1) |
| TA-058 Member | TA-034 |
| TA-061 Control and controller | TA-018 |
| TA-066 DID class and correlation scope | TA-031 Persona DID and TA-032 Relationship DID; correlation scope not mapped |
| TA-067 Where authority is held | Within TA-012 ("by no other means" against the VDC) |
| TA-069 Role and key role | TA-017 |
| TA-070 Subject | TA-019 and TA-020, split |
| TA-008, TA-009, TA-015 Trust anchor, founder, community | TA-035 and TA-037 |
| TA-031 Issuer and producer; TA-044 Credential roles | TA-020 to TA-023 |
| TA-033 Persona; TA-036 Verifiable identifier | TA-030; TA-033 |
| TA-052 Fiduciary trust agent | TA-041 |

**Missed as concepts** (terms extracted, no concept made): policy enforcement point, governing body (the original's
"a role, not a party" finding), natural thing, correlation scope.

**The headline findings were reproduced:** delegation against authority; VTI's "by no other means" against the
Credentials VDC; principal; persona DID; delegatee; guardian.

## New in the test

- About 20 concepts the original did not have: operator, capability, scope of a grant (act and approve scope),
  administrator, owner, custodial control, recovery custodian, representative, device, service, organisation and legal
  entity, person, DTG presence, personal and community VTA, VTSP, VTN, Trust Task recipient. The registry's
  "security principal" sense of principal.
- More sources: Trust Tasks registry, ZKP TF guide, VSC registry, architecture baseline.
- The whole KERI half (the original had none): KERI controller is a close match to identifier controller and unrelated
  to principal; KERI delegation is a false friend for DTG delegation; ACDC chain of authority is a close match to VAC
  authority; the AID is narrower than the VID; KERI's operator is a false friend for VTI's.

## Differences in priority

Guardian and node type drop from P1 to P2. The agreed rule needs requirement sentences for P1, and VTI's many
requirement sentences pull VTI-heavy concepts up. Guardian matters for harm (I3) but sits in few MUST sentences.

## What this says about the method

- Stage 1 works: RAHP and VTI were found first time.
- Writing impacts and scoring rules first makes priorities explainable, but a rule based on requirement counts
  under-weights harm. Consider letting I3 = 2 reach P1 on its own.
- Concept IDs clash: the test used `TA-` because data-model.md's example does, with different numbers. Concept IDs
  need a run prefix.
- Body-text quote selection is the slowest, least repeatable step. It needs a rule.
- The labels need "false friend" across scopes, and "different word, different meaning" within one.
- The test log has 47 items with suggested fixes (`99-test-report.md`). Revise the method once, from that log and this
  comparison.
- Caveat: this comparison is a quick reading by the session that made the original register.
