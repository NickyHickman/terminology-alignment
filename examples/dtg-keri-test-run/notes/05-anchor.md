# Stage 5: Anchor

> AI-assisted (Claude), 2026-12-04. AI-drafted and not yet reviewed by
> [@NickyHickman](https://github.com/NickyHickman). "Agreed-by-sources" means the DTG sources in this run do not
> contradict each other; it does not mean the working group has agreed.

The anchor is the few terms the rest of the slice is defined with. Eight concepts qualify: every other slice concept
uses at least one of them in its DTG definition.

| # | Anchor | Concept | State | Why it is the anchor, and what is open |
|---|---|---|---|---|
| 1 | entity | TA-001 | **open** | DTG's only definitions are circular: Credentials "entity: a party that can participate in trust relationships"; Trust Tasks "party: an entity that participates in a Trust Task". Everything in the DTG imports ToIP's much wider "someone or something that is known to exist". DTG must choose: adopt the ToIP sense (and use *party* for participants) or define its own. |
| 2 | party | TA-002 | **open** | DTG uses *party* for any participant, including devices and agents. ToIP and eSSIF-Lab (imported by every DTG spec) say a thing "cannot be a party". Requirements about parties change scope depending on which is read. |
| 3 | principal | TA-011 | **open** | Four readings inside DTG (VTI: whoever a VTA represents, including a software agent; white paper: ultimate controller who bears responsibility; VSC registry: the data subject; Trust Tasks registry: the authenticated caller). 100+ VTI requirement sentences rest on it. |
| 4 | delegation (delegate, delegator) | TA-012 | **open** | VTI: only through an access control entry, under an authority ceiling. Credentials: a VDC, the act attributed to the delegator, "delegation, not authority". KERI's delegation is a different thing (identifier delegation). |
| 5 | authority | TA-013 | **open** | Not defined anywhere in DTG; used in two senses (a power held in an entry or conferred by a VAC; a party whose decisions count). |
| 6 | acting under granted authority (client, agent) | TA-010 | **agreed-by-sources** | VTI's *client* ("anything acting under granted authority rather than its own") and the registry's "Client acting for the principal" agree; ToIP's *agent* is a close match. Depends on 3 and 5 being settled. |
| 7 | controller (of an identifier) | TA-018 | **agreed-by-sources** | DTG does not define it and uses W3C CID's sense consistently; one baseline use (controller of a node) is a different sense. KERI's controller is a close match. |
| 8 | verifiable trust agent (VTA) | TA-026 | **agreed-by-sources** | VTI ("key, credential and authority root for a principal") and Credentials ("digital agent that represents a DTG node") differ in emphasis only. Depends on 3. |

Five of eight anchors are open. In this run, the open anchors are the stage 6 P1 concepts with the most
*Same word, different meaning* rows: they are where the work is.

## Dependency order (proposal)

1. entity and party together (one decision: adopt ToIP's split or define DTG's own);
2. authority (the power sense as the defined term; name the party sense differently, for example *granting party*);
3. principal (built on party and authority);
4. delegation (built on principal and authority; choose between the VTI and Credentials models or name both);
5. then the agreed-by-sources anchors can be confirmed, and the crosswalk's `open` references replaced.

## How the stage 4/5 ordering was handled

The crosswalk (stage 4) needs a DTG meaning to relate KERI, ToIP and W3C terms to, but the anchor (stage 5) comes
after it. In this run:

- Where the DTG sources agree, the crosswalk names a provisional `dtg_reference` (a term_id) and states relations
  against it.
- Where they disagree, or define each other in a circle (13 concepts), `dtg_reference` is `open`; within-DTG labels are given against the reading
  most DTG sources share, and the note says which; across-scope relations are stated against that same reading with
  the weaker relation chosen when in doubt, and the note says so.
- After stage 5, the open concepts are exactly the ones the anchor marks open, so nothing in stage 4 needs
  re-doing now; but every relation on an open concept must be re-checked once the working group settles the anchor.
