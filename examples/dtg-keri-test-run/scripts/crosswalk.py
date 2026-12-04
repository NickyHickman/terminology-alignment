#!/usr/bin/env python3
"""Stage 4: the crosswalk. Writes data/concepts.csv and data/mappings.csv.

The judgements are data in this file, so they can be reviewed line by line in a pull
request. Every judgement is AI-drafted and stays `not yet reviewed` until a person checks it.

Conventions (notes/02-rules.md, agreed at stage 2):
- Within DTG, `alignment` is stated relative to the concept's DTG reference term
  (`dtg_reference`). Where that is `open`, it is stated relative to the reading most DTG
  sources share, and the note says which reading that is.
- Across scopes (keri, toip, essif-lab, w3c), `relation` is stated from the DTG concept to
  the other scope's term: "Broader" means the other term covers more than the DTG concept.
- "No counterpart" with an empty term (term_id "<source_id>:") records that the source was
  searched and has no term for the concept. With a term, it marks a false friend: a term
  with the same spelling that is not a counterpart.
- Stage 2 has no label for "different words AND a substantive difference". Such rows are
  labelled "Similar, different words" with `difference` = substantive (logged in method-log).
"""
import csv
import pathlib

WS = pathlib.Path(__file__).resolve().parent.parent
DATA = WS / "data"

CONCEPT_COLUMNS = ["concept_id", "label", "cluster", "priority", "glossary_state", "term_status", "owner",
                   "action", "issue", "notes"]
CONCEPT_EXTRA = ["theme", "impacts", "dtg_reference"]
MAPPING_COLUMNS = ["concept_id", "term_id", "alignment", "relation", "note"]
MAPPING_EXTRA = ["difference", "confidence", "checked_by"]

LABEL = {"A": "Aligned", "S": "Similar, different words", "W": "Same word, different meaning",
         "O": "One source only"}
REL = {"EX": "Exact match", "CL": "Close match", "BR": "Broader", "NA": "Narrower", "RE": "Related",
       "NC": "No counterpart"}
DIFF = {"n": "none", "e": "editorial", "s": "substantive", "": ""}
CONF = {"h": "high", "m": "medium", "l": "low"}

KERI_SEARCHED = "Searched the KSWG glossary, WOT-terms and the KSWG specifications' body text."


def concept(cid, label, cluster, theme, gstate, dtg_ref, impacts, interface, notes, maps):
    return dict(cid=cid, label=label, cluster=cluster, theme=theme, gstate=gstate, dtg_ref=dtg_ref,
                impacts=impacts, interface=interface, notes=notes, maps=maps)


C = [
    # ------------------------------------------------------------------ entity model
    concept("TA-001", "Entity: who or what takes part (also 'actor')", "Entities and parties", "entity-model",
            "Missing", "open", (1, 1, 1, 1, 2), False,
            "DTG defines entity only in Credentials, and as 'a party that can participate'; Trust Tasks defines "
            "party as 'an entity that participates'. The architecture baseline says 'actor' for the same set "
            "(people, communities, devices, agents). ToIP, eSSIF-Lab and W3C define entity far more broadly "
            "(anything known to exist). The DTG Glossary (January 2026) has no entry.", [
        ("dtg-cred-spec:entity", "A", "n", "h", "Proposed reference; open because entity and party are defined in terms of each other (see 05-anchor.md)."),
        ("dtg-architecture-baseline:actor", "S", "e", "m",
         "Baseline's 'actor' is the real-world participant behind a DTG presence; its actor types (people, "
         "communities, devices, agents) match the kinds of entity Credentials lists."),
        ("dtg-architecture-baseline:entity", "A", "n", "l", "Used as 'Actor / Entity', not defined."),
        ("dtg-trust-tasks-spec:entity", "A", "n", "m", "Used, not defined: the entity a proof's key resolves to."),
        ("dtg-vti-spec:actor", "S", "e", "l", "Used in VTI-CMP-032 for one who acts, not defined."),
        ("dtg-cred-spec:actor", "S", "e", "l", "Used, not defined."),
        ("dtg-trust-tasks-spec:actor", "S", "e", "l", "Used, not defined."),
        ("dtg-zkp-tf:entity", "A", "n", "l", "'A node or legal entity': used, not defined."),
        ("dtg-fpp-white-paper:entity", "A", "n", "l", "Used for a governing body; not defined."),
        ("toip-main-glossary:entity", "BR", "s", "h",
         "'Someone or something that is known to exist': covers things that cannot take part."),
        ("essif-lab-framework:entity", "BR", "s", "h", "Same wording as ToIP, which credits eSSIF-Lab."),
        ("toip-general-glossary:entity", "BR", "s", "m", "A pointer to the eSSIF-Lab glossary."),
        ("w3c-vcdm-2.0:entity", "BR", "s", "h", "Anything that can be referenced in statements."),
        ("toip-main-glossary:actor", "NA", "s", "h",
         "ToIP: 'an entity that can act ... but not organizations'. DTG's actors include communities."),
        ("essif-lab-framework:actor", "NA", "s", "h", "As ToIP: excludes organizations."),
        ("essif-lab-framework:peer-actor", "NA", "e", "m", "An actor in a communication session."),
        ("keri-acdc-spec:entity", "BR", "e", "l", "Ordinary English: 'any entity then MAY verify'."),
        ("keri-did-webs:entity", "RE", "e", "l", "'controlling entity': the entity behind a controller."),
    ]),
    concept("TA-002", "Party: a participant in an exchange or relationship", "Entities and parties", "entity-model",
            "Missing", "open", (2, 2, 1, 1, 2), False,
            "DTG uses party for any participant, including devices, services and agents (Credentials makes every "
            "entity a party). ToIP and eSSIF-Lab reserve party for autonomous entities (natural persons and "
            "organizations) and say a thing 'cannot be a party'. A DTG requirement about 'parties' therefore "
            "covers more than the same sentence would under ToIP's glossary, which every DTG spec imports.", [
        ("dtg-trust-tasks-spec:party", "A", "n", "h", "Proposed reference; open until DTG decides whether a device or agent can be a party (see 05-anchor.md)."),
        ("dtg-cred-spec:party", "A", "n", "m", "Used, not defined; 'third party' in the ordinary sense."),
        ("dtg-vti-spec:party", "A", "n", "l", "Used as a table heading for privacy roles."),
        ("dtg-vsc-registry:party", "A", "n", "m", "A VTN 'may list a party without asking it'."),
        ("dtg-zkp-spec:party", "A", "n", "m", "Used, not defined."),
        ("dtg-zkp-tf:party", "A", "n", "l", "Used, not defined."),
        ("dtg-fpp-white-paper:party", "A", "n", "l", "Used, not defined."),
        ("dtg-architecture-baseline:party", "A", "e", "l",
         "Umbrella README: 'Every party controls their own portable subgraph ... through their own digital "
         "agents' reads party as a principal (a person or organization), narrower than Trust Tasks' party."),
        ("toip-main-glossary:party", "NA", "s", "h",
         "Autonomous entities only (natural persons and organizations); excludes devices and agents."),
        ("essif-lab-framework:party", "NA", "s", "h", "As ToIP."),
        ("essif-lab-framework:peer-party", "NA", "e", "m", "A party in the same business transaction."),
        ("toip-main-glossary:thing", "RE", "s", "h",
         "ToIP: a thing 'cannot be a party'. DTG has no 'thing' and treats devices as parties."),
        ("toip-main-glossary:natural-thing", "RE", "e", "m", "Kind of thing; see thing."),
        ("toip-main-glossary:man-made-thing", "RE", "e", "m", "Kind of thing; see thing."),
        ("toip-main-glossary:counterparty", "NA", "e", "m", "Relative position of a party."),
        ("toip-main-glossary:first-party", "NA", "e", "m", "Relative position of a party."),
        ("toip-main-glossary:second-party", "NA", "e", "m", "Relative position of a party."),
        ("toip-main-glossary:third-party", "NA", "e", "m", "Relative position of a party."),
        ("toip-main-glossary:relying-party", "NA", "e", "m", "A party in a specific role."),
        ("keri-wot-terms:party", "CL", "e", "m", "'An entity who participates or is concerned in an action'."),
        ("keri-dossier-spec:bridging-party", "NA", "e", "m", "A party in a specific bridging role."),
    ]),
    concept("TA-003", "DTG node and the kinds of node", "Entities and parties", "entity-model",
            "Out of date", "dtg-cred-spec:dtg-node", (1, 1, 0, 0, 2), False,
            "The kinds of node differ: the DTG Glossary lists four (persons, devices, AI agents, VTCs); "
            "Credentials adds VTNs and services; the white paper lists six (person, device, service, agent, VTC, "
            "VTN) with 'agent' wider than AI agents. The baseline separates the real-world actor, its 'DTG "
            "presence' and the 'DTG node view'.", [
        ("dtg-cred-spec:dtg-node", "A", "n", "h", "DTG reference."),
        ("dtg-glossary-gdoc:dtg-node", "W", "s", "h",
         "Four node types; no VTNs or services. Out of date against Credentials."),
        ("dtg-architecture-baseline:dtg-node-view", "S", "e", "m",
         "Baseline insists a node view is not the actor nor its VTA; consistent with 'represents an entity'."),
        ("toip-main-glossary:node", "RE", "s", "h", "Telecommunications node: a different kind of thing."),
        ("keri-suite-glossary:", "NC", "", "m", KERI_SEARCHED),
    ]),
    concept("TA-004", "DTG presence (the actor's operational presence in the graph)", "Entities and parties",
            "entity-model", "Missing", "dtg-architecture-baseline:dtg-presence", (0, 0, 0, 0, 1), False,
            "The baseline says it is an 'explanatory architecture term, not a formal glossary term'.", [
        ("dtg-architecture-baseline:dtg-presence", "O", "", "h", "Only the baseline uses it."),
    ]),
    concept("TA-005", "Person (natural person)", "Entities and parties", "entity-model", "Missing",
            "dtg-fpp-white-paper:person-dtg-node-type", (1, 0, 1, 0, 1), False,
            "No DTG specification defines person; the white paper's node table does. VTI uses 'person' in "
            "personhood requirements (VTI-APV-023).", [
        ("dtg-fpp-white-paper:person-dtg-node-type", "A", "n", "h", "DTG reference: 'A natural person'."),
        ("dtg-vti-spec:person", "A", "n", "m", "Used, not defined."),
        ("toip-main-glossary:natural-person", "CL", "e", "h", "Legal-personality wording; same set."),
        ("toip-main-glossary:person", "CL", "e", "h", "'See natural person'."),
        ("essif-lab-framework:human-being", "CL", "e", "m", "Also classed as party, actor and jurisdiction."),
        ("keri-suite-glossary:", "NC", "", "m", KERI_SEARCHED),
    ]),
    concept("TA-006", "Organisation and legal entity", "Entities and parties", "entity-model", "Missing", "open",
            (0, 0, 1, 1, 1), False,
            "DTG uses 'organisation' (VTI principal: 'The person, organisation or software agent') without "
            "defining it; communities (VTCs) are DTG's model of a group. KERI's vLEI terms rest on 'Legal Entity'.", [
        ("dtg-vti-spec:organisation", "A", "n", "m", "Used, not defined."),
        ("dtg-trust-tasks-spec:organization", "A", "e", "m", "Used, not defined; American spelling."),
        ("dtg-zkp-tf:legal-entity", "S", "e", "l", "'A node or legal entity': used, not defined."),
        ("toip-main-glossary:organization", "CL", "e", "m", "A party made of a group of parties."),
        ("essif-lab-framework:organization", "CL", "e", "m", "As ToIP."),
        ("toip-main-glossary:legal-entity", "NA", "e", "m", "Recognised as having legal rights and duties."),
        ("toip-main-glossary:legal-person", "RE", "e", "m", "Legal personality, includes natural persons."),
        ("toip-general-glossary:legal-entity", "NA", "e", "m", "Legally or financially responsible parties."),
        ("essif-lab-framework:legal-entity", "NA", "e", "m", "Registered in a jurisdiction."),
        ("keri-wot-terms:legal-entity", "NA", "e", "m",
         "Same wording as the ToIP General glossary; the vLEI ecosystem's Legal Entity."),
    ]),
    concept("TA-007", "Device", "Entities and parties", "entity-model", "Missing",
            "dtg-fpp-white-paper:device-dtg-node-type", (0, 1, 0, 0, 1), False,
            "Credentials lists devices among node types without defining them.", [
        ("dtg-fpp-white-paper:device-dtg-node-type", "A", "n", "h", "DTG reference."),
        ("dtg-vti-spec:device", "A", "n", "m", "Used for a principal's or approver's devices."),
        ("dtg-cred-spec:device", "A", "n", "m", "Used, not defined."),
        ("toip-main-glossary:man-made-thing", "BR", "s", "m",
         "A device is a man-made thing in ToIP, and so cannot be a party there."),
        ("keri-suite-glossary:", "NC", "", "m", KERI_SEARCHED),
    ]),
    concept("TA-008", "Service (as a kind of node)", "Entities and parties", "entity-model", "Missing",
            "dtg-fpp-white-paper:service-dtg-node-type", (0, 1, 0, 0, 1), False,
            "Credentials and the white paper make a service a node; VTI's 'host service' is infrastructure a "
            "node 'does not embody'.", [
        ("dtg-fpp-white-paper:service-dtg-node-type", "A", "n", "h", "DTG reference."),
        ("dtg-cred-spec:dtg-node", "A", "n", "m", "Lists services, 'an operated endpoint that holds its own identifier'."),
        ("dtg-vti-spec:host-service", "W", "s", "m",
         "A host service is not a node; a reader may take 'service' in a node list to include it."),
    ]),
    concept("TA-009", "AI agent and software agent (as a kind of entity)", "Agents and representation",
            "entity-model", "Missing", "dtg-architecture-baseline:ai-agent", (1, 1, 2, 0, 2), False,
            "Whether an agent always acts for someone differs: the baseline says an AI agent 'may be actor, "
            "delegate, or tool' and may have its own standing; RAHP's machine agent is always 'operating under "
            "delegated authority'; the white paper's agent node 'can accept delegated authority'. This decides who "
            "is answerable for an agent's acts.", [
        ("dtg-architecture-baseline:ai-agent", "A", "n", "h", "DTG reference."),
        ("dtg-fpp-white-paper:agent-dtg-node-type", "S", "e", "m",
         "'Agent' node type includes AI agents and 'can accept delegated authority'; consistent."),
        ("dtg-fpp-white-paper:software-agent", "S", "e", "l", "Cites the Wikipedia definition."),
        ("dtg-rahp-toolkit:machine-agent", "S", "s", "m",
         "Always 'operating under delegated authority': excludes an agent with its own standing."),
        ("dtg-vti-spec:software-agent", "S", "e", "m",
         "VTI-VTA-040: a software agent acting for the principal MUST have its own identifier and entry."),
        ("dtg-cred-spec:ai-agent", "A", "n", "m", "Used, not defined."),
        ("dtg-zkp-spec:ai-agent", "A", "n", "l", "Used, not defined."),
        ("toip-main-glossary:software-agent", "CL", "e", "m", "Acts 'for a user or other program in a relationship of agency'."),
        ("keri-suite-glossary:", "NC", "", "m", KERI_SEARCHED + " (KERI 'agent' is a key-hosting service; see TA-013.)"),
    ]),
    # ------------------------------------------------------------------ agents and acting for
    concept("TA-010", "Acting under granted authority (agent, client)", "Agents and representation", "acting-for",
            "Missing", "dtg-vti-spec:client", (2, 2, 2, 1, 1), False,
            "VTI's client is DTG's general term for 'anything acting under granted authority rather than its "
            "own'. The Trust Tasks registry names parties 'Client acting for the principal'. ToIP's 'agent' is "
            "the same idea in the term library.", [
        ("dtg-vti-spec:client", "A", "n", "h", "DTG reference."),
        ("dtg-vti-spec:on-behalf-of", "A", "n", "m", "VTI-VTA-002: a VTA performs key operations on behalf of an authorized caller."),
        ("dtg-trust-tasks-registry:role-client-acting-for-the-principal", "A", "n", "h", "Declared in 69 specification files."),
        ("dtg-trust-tasks-registry:role-management-client-hcp-acting-for-the-context-subject-or-a-delegate", "A", "n", "m", ""),
        ("dtg-trust-tasks-registry:role-management-client-hcp-acting-for-the-authorizing-principal", "A", "n", "m", ""),
        ("dtg-trust-tasks-registry:role-agent", "A", "e", "l", "Party role 'Agent' in 78 files; no definition."),
        ("dtg-rahp-toolkit:on-behalf-of", "A", "n", "m", "Persona goal: act 'within explicitly authorised credential scopes'."),
        ("dtg-fpp-white-paper:on-behalf-of", "A", "n", "l", "'AI agents can also work on behalf of a community'."),
        ("dtg-zkp-tf:on-behalf-of", "A", "n", "m", ""),
        ("dtg-zkp-tf:acting-for", "A", "n", "m", ""),
        ("dtg-zkp-spec:acting-for", "A", "n", "l", ""),
        ("toip-main-glossary:agent", "CL", "e", "h", "'An actor that is executing an action on behalf of a party'."),
        ("essif-lab-framework:agent", "CL", "e", "h", "Same wording; ToIP credits eSSIF-Lab."),
        ("essif-lab-framework:peer-agent", "RE", "e", "m", ""),
        ("toip-main-glossary:capability", "RE", "e", "m", "'ability ... to perform a specific action on behalf of party'."),
        ("keri-suite-glossary:agent", "CL", "e", "m", "A tref of the ToIP 'agent'."),
        ("keri-suite-glossary:end-role", "RE", "s", "m", "'an authorization for one AID to serve in a role for another AID'."),
        ("keri-wot-terms:end-role", "RE", "s", "m", "As the KSWG glossary."),
        ("keri-spec:on-behalf-of", "RE", "e", "m", "A remote software agent 'that runs on behalf of the controller' of an AID."),
        ("keri-dossier-spec:on-behalf-of", "RE", "e", "m", "A service provider signing on behalf of many clients."),
    ]),
    concept("TA-011", "Principal: the party an agent or VTA acts for", "Agents and representation", "acting-for",
            "Missing", "open", (2, 2, 2, 2, 2), True,
            "Four readings. VTI: 'The person, organisation or software agent that a VTA exists to represent'. "
            "White paper: 'the ultimate controller of a DTG node' and 'the party bearing responsibility for the "
            "actions of the VTA' (a software agent cannot bear legal responsibility). VSC purposes: the person "
            "the data is about and who asked for the task. Trust Tasks registry: also the authenticated caller "
            "('Principal (the DID the connection is authenticated as)') and once the delegate ('Principal (each "
            "grant's delegate)'). Used in 100 VTI requirement sentences. No KERI counterpart: KERI's nearest "
            "term is controller.", [
        ("dtg-vti-spec:principal", "A", "n", "h", "Most-used reading; proposed reference once agreed."),
        ("dtg-fpp-white-paper:principal", "W", "s", "h",
         "Adds 'ultimate controller' and legal responsibility; VTI lets a software agent be a principal."),
        ("dtg-vsc-registry:principal", "W", "s", "m", "The person the data is about, who asked for the task."),
        ("dtg-trust-tasks-registry:role-principal-the-did-the-connection-is-authenticated-as", "W", "s", "h",
         "Security-principal sense: whoever the connection is authenticated as."),
        ("dtg-trust-tasks-registry:role-caller-any-authenticated-principal", "W", "s", "h", "Security-principal sense."),
        ("dtg-trust-tasks-registry:role-principal-each-grants-delegate", "W", "s", "h", "Names the delegate 'principal'."),
        ("dtg-trust-tasks-registry:role-requester-a-principal-or-a-member-did-or-a-principal-holding-a-session-attach-of-it", "W", "s", "m", "Security-principal sense."),
        ("dtg-trust-tasks-registry:role-the-principals-vta", "A", "n", "h", ""),
        ("dtg-trust-tasks-registry:role-vta-principal", "A", "n", "m", ""),
        ("dtg-trust-tasks-registry:role-principal", "A", "e", "l", "Bare 'Principal'; reading not stated."),
        ("dtg-trust-tasks-spec:principal", "A", "n", "m", "'a supervising principal'."),
        ("dtg-cred-spec:principal", "A", "n", "m", "Design note (non-normative)."),
        ("dtg-zkp-spec:principal", "A", "n", "m", "Root of a delegation chain."),
        ("dtg-zkp-tf:principal", "A", "n", "m", "'an agent acts for a human principal'."),
        ("toip-main-glossary:principal", "NA", "s", "h",
         "A party (natural persons and organizations) for whom an actor acts; excludes a software agent as principal."),
        ("essif-lab-framework:principal", "NA", "s", "h", "As ToIP; a role held only while an action is executed."),
        ("keri-suite-glossary:controller", "RE", "s", "h",
         "Not a counterpart: the KERI controller controls an AID's keys and KEL; DTG's principal is represented "
         "by a VTA. An implementer must not map one to the other."),
        ("keri-suite-glossary:", "NC", "", "h", KERI_SEARCHED + " KERI has no 'principal'."),
    ]),
    concept("TA-012", "Delegation: appointing another to act in one's name", "Delegation and authority",
            "acting-for", "Missing", "open", (2, 2, 2, 2, 2), True,
            "Two DTG models conflict. VTI: 'Delegation is expressed as an access control entry and by no other "
            "means, and a delegate never holds authority its delegator lacks'. Credentials: a VDC appoints a "
            "delegate 'to act in the delegator's name ... what the delegate does is attributed to the delegator', "
            "and 'A VDC expresses delegation, not authority'. HTX's pattern treats delegation as granting "
            "authority. The white paper also uses delegation for a hierarchy of trust registries. KERI's "
            "delegation is a different thing: delegation of an identifier's establishment events (a delegated AID), "
            "a false friend for implementers. eSSIF-Lab's 'delegate' moves accountability to the delegatee; "
            "Credentials attributes the act to the delegator.", [
        ("dtg-cred-spec:verifiable-delegation-credential", "A", "n", "h",
         "Credentials' model; candidate reference (it is the only DTG definition of delegation itself)."),
        ("dtg-cred-spec:delegator", "A", "n", "h", "The VDC issuer: person, device, agent, VTC or persona."),
        ("dtg-cred-spec:delegation", "A", "n", "m", "Design note: 'a short-lived, single-hop appointment' (non-normative)."),
        ("dtg-cred-spec:on-behalf-of", "A", "n", "m", "A VSC 'does not authorize acting on behalf of another party'."),
        ("dtg-cred-spec:acting-for", "A", "n", "m", ""),
        ("dtg-vti-spec:delegate", "W", "s", "h",
         "'by no other means' excludes a VDC; authority-ceiling model rather than attribution to the delegator."),
        ("dtg-vti-spec:delegator", "W", "s", "h", "VTI-ACL-071, the authority-ceiling rule."),
        ("dtg-vti-spec:delegation", "W", "s", "m", "A delegation held by a VTA in a trust context (an entry)."),
        ("dtg-vti-spec:acting-for", "W", "s", "m", "A key 'acting for the approver ... or any other delegation'."),
        ("dtg-trust-tasks-spec:delegation", "A", "e", "l", "Listed among conditions; not defined."),
        ("dtg-trust-tasks-registry:role-subject-or-delegate", "W", "s", "m", "VTI's ACE model."),
        ("dtg-trust-tasks-registry:role-identity-or-a-key-delegated-to-act-for-it", "W", "s", "m", "Delegation to a key."),
        ("dtg-zkp-spec:delegator", "A", "n", "m", "Follows Credentials' privacy considerations."),
        ("dtg-zkp-tf:delegation", "A", "e", "l", "'each hop's grant nests inside its parent's': attenuation wording."),
        ("dtg-zkp-tf:delegate", "A", "e", "l", "Bullet 'delegate/agent'."),
        ("dtg-htx-taxonomy:delegation", "W", "s", "m", "'Grant limited authority': delegation as an authority grant."),
        ("dtg-architecture-baseline:delegated-control", "S", "e", "m", "'act on their behalf, within explicitly granted permissions'."),
        ("dtg-architecture-baseline:delegate", "A", "e", "l", "Used as a verb."),
        ("dtg-architecture-baseline:delegation", "A", "e", "l", "'act under delegation'."),
        ("dtg-fpp-white-paper:delegator", "S", "e", "m", "Calls the receiving party the 'delegatee', Credentials says 'delegate'."),
        ("dtg-fpp-white-paper:verifiable-delegation-credential", "A", "n", "m", ""),
        ("dtg-fpp-white-paper:delegation", "W", "s", "m", "Delegation between trust registries, as in DNS."),
        ("toip-main-glossary:delegation", "CL", "s", "h",
         "Second sense: authorizing a second party to act for or on behalf of the first, by a delegation "
         "credential that 'gives a certain set of capabilities': an authority-transfer model."),
        ("toip-main-glossary:delegator", "CL", "e", "h", ""),
        ("toip-main-glossary:delegatee", "CL", "e", "h", "Credentials says 'delegate'."),
        ("toip-main-glossary:delegation-credential", "CL", "e", "m", ""),
        ("essif-lab-framework:delegate", "RE", "s", "h",
         "Transfers obligations 'including the associated accountability' to the delegatee: opposite attribution."),
        ("essif-lab-framework:mandate", "CL", "s", "h",
         "'in the name of, and under responsibility/accountability of' the mandator: closest to the VDC."),
        ("w3c-did-1.0:did-delegate", "RE", "s", "h", "Permission to use a verification method of a DID."),
        ("keri-suite-glossary:delegation", "RE", "s", "h",
         "A tref of ToIP 'delegation', but KERI's body use is delegation of an AID's establishment events."),
        ("keri-suite-glossary:delegated-identifier", "RE", "s", "h", "Identifier delegation; a false friend."),
        ("keri-suite-glossary:cooperative-delegation", "RE", "s", "h", "Delegation of identifier prefixes."),
        ("keri-suite-glossary:nested-cooperative-delegated-identifiers", "RE", "s", "m", ""),
        ("keri-suite-glossary:delegator", "RE", "s", "h", "Approves a delegated AID's inception."),
        ("keri-suite-glossary:delegatee", "RE", "s", "h", "Requests delegation during a delegated AID inception."),
        ("keri-wot-terms:delegation", "RE", "s", "m", "Quotes ToIP's first sense (elected or appointed persons)."),
        ("keri-wot-terms:delegated-identifier", "RE", "s", "h", ""),
        ("keri-wot-terms:cooperative-delegation", "RE", "s", "m", ""),
        ("keri-wot-terms:nested-cooperative-delegated-identifiers", "RE", "s", "m", ""),
        ("keri-spec:delegation", "RE", "s", "h", "Do-Not-Delegate limits delegations of AIDs."),
        ("keri-spec:delegator", "RE", "s", "h", "Seals the delegated event in its own KEL."),
        ("keri-spec:delegate-delegatee", "RE", "s", "h",
         "Delegate-Is-Delegator: validators may treat a delegate AID as its delegator; the nearest KERI idea "
         "to Credentials' attribution."),
        ("keri-spec:delegated-identifier", "RE", "s", "h", ""),
        ("keri-did-webs:delegated", "RE", "s", "m", "Delegated inception events."),
        ("keri-acdc-spec:delegation", "RE", "e", "m", "Targeted ACDCs may carry delegations."),
        ("keri-acdc-spec:delegate", "RE", "s", "m", "Delegation of authority through issuer-issuee chains; see TA-013."),
        ("keri-dossier-spec:delegation", "RE", "e", "m", "A dossier issued under a delegation."),
    ]),
    concept("TA-013", "Authority: what a party may do as itself", "Delegation and authority", "acting-for",
            "Missing", "open", (2, 2, 2, 1, 2), False,
            "No DTG source defines authority, yet VTI uses it in 145 requirement sentences. Two senses: a power "
            "('Authority is held in access control entries'; a VAC 'confers authority') and a party whose "
            "decisions count (VTI's VTC is 'A community authority', the registry's 'Granting authority', the "
            "white paper's 'governing authority'). ToIP and eSSIF-Lab define only the party sense. KERI's "
            "control, signing and rotation authority are authority over an AID's keys; ACDC chains of authority "
            "are the closest KERI idea to an attenuated VAC.", [
        ("dtg-vti-spec:authority", "A", "n", "m", "Power sense; reading proposed for the reference."),
        ("dtg-vti-spec:access-control-entry", "S", "e", "h", "'The artefact in which authority is held'."),
        ("dtg-cred-spec:verifiable-authority-credential", "S", "e", "h", "A credential that confers authority."),
        ("dtg-cred-spec:authority", "A", "n", "m", ""),
        ("dtg-trust-tasks-spec:authority", "A", "n", "m", "'Authority is checked when it is used'."),
        ("dtg-vsc-registry:authority", "A", "n", "m", ""),
        ("dtg-trust-tasks-registry:role-granting-authority", "W", "s", "m", "Party sense: the granter."),
        ("dtg-trust-tasks-registry:role-issuing-authority", "W", "s", "m", "Party sense."),
        ("dtg-trust-tasks-registry:role-changing-authority", "W", "s", "m", "Party sense."),
        ("dtg-trust-tasks-registry:role-verifiable-trust-agent-consent-authority", "W", "s", "m", "Party sense."),
        ("dtg-fpp-white-paper:authority", "W", "s", "m", "'a governing authority ... (also called a governing body)'."),
        ("toip-main-glossary:authority", "RE", "s", "h", "Party sense only."),
        ("essif-lab-framework:authority", "RE", "s", "h", "Party sense only."),
        ("toip-general-glossary:authority", "RE", "s", "m", "A link to the ToIP glossary."),
        ("toip-main-glossary:administering-authority", "RE", "e", "m", "'See: administering body'."),
        ("toip-main-glossary:governing-authority", "RE", "e", "m", "'See: governing body'."),
        ("toip-main-glossary:organizational-authority", "RE", "e", "m", ""),
        ("toip-main-glossary:authorization", "RE", "e", "m", "A verification process."),
        ("toip-general-glossary:authorization", "RE", "e", "m", ""),
        ("w3c-cid-1.0:authorization", "RE", "e", "m", "Proving to a verifier that one is allowed to act."),
        ("keri-wot-terms:authority", "RE", "s", "m", "A link to the ToIP glossary."),
        ("keri-wot-terms:authorization", "RE", "e", "m", ""),
        ("keri-acdc-spec:chain-of-authority", "CL", "s", "m",
         "Issuer-to-issuee chains in which authority may be delegated or attenuated; compare VAC attenuation."),
        ("keri-acdc-spec:delegate", "CL", "s", "m", "'an Issuer MAY delegate authority to an Issuee'."),
        ("keri-dossier-spec:authority", "CL", "e", "m", "The party 'whose authority the dossier is exercised under'."),
        ("keri-suite-glossary:control-authority", "RE", "s", "m", "Authority over an identifier."),
        ("keri-wot-terms:control-authority", "RE", "s", "m", ""),
    ]),
    concept("TA-014", "Representative of an organisation", "Agents and representation", "acting-for",
            "Missing", "open", (0, 0, 1, 1, 1), False,
            "DTG has no term for a person who acts officially for an organisation or community. The nearest is "
            "VTI's approver, who consents 'on behalf of the community or the principal'. KERI's vLEI roles "
            "(DAR, OOR, ECR) are exactly this; see the vLEI note in 01-sources.md.", [
        ("dtg-vti-spec:approver", "S", "s", "l", "Acts on behalf of a community only to satisfy a consent requirement."),
        ("toip-main-glossary:authorized-organizational-representative", "RE", "s", "m", ""),
        ("keri-suite-glossary:designated-authorized-representative", "RE", "s", "m", ""),
        ("keri-wot-terms:designated-authorized-representative", "RE", "s", "m", ""),
        ("keri-wot-terms:official-organizational-role", "RE", "s", "m", "vLEI role credential holder."),
        ("keri-wot-terms:engagement-context-role", "RE", "s", "m", "vLEI role credential holder."),
    ]),
    concept("TA-015", "Capability: a single power within a role", "Delegation and authority", "acting-for",
            "Missing", "dtg-vti-spec:capability", (2, 1, 1, 0, 1), False, "VTI only.", [
        ("dtg-vti-spec:capability", "A", "n", "h", "DTG reference."),
        ("toip-main-glossary:capability", "CL", "s", "m", "Ability to act on behalf of a party; not tied to a role ceiling."),
        ("essif-lab-framework:capability", "RE", "s", "m", "A business capability of a party."),
    ]),
    concept("TA-016", "Scope of a grant: act scope and approve scope", "Delegation and authority", "acting-for",
            "Missing", "dtg-vti-spec:act-scope", (2, 1, 1, 0, 0), False, "VTI only.", [
        ("dtg-vti-spec:act-scope", "O", "", "h", ""),
        ("dtg-vti-spec:approve-scope", "O", "", "h", ""),
    ]),
    concept("TA-017", "Role (access-control role)", "Delegation and authority", "entity-model", "Missing",
            "dtg-vti-spec:role", (2, 1, 0, 0, 2), False,
            "VTI's role is 'A coarse position named by an access control entry ... a ceiling rather than a "
            "grant'. Elsewhere DTG uses role for the part a party plays in an exchange (the registry's `parties` "
            "`role` field, Credentials' 'the role the identified party plays'). ToIP's role is the general sense.", [
        ("dtg-vti-spec:role", "A", "n", "h", "DTG reference."),
        ("dtg-trust-tasks-spec:role", "A", "n", "m", "A role change in an ACL."),
        ("toip-main-glossary:role", "BR", "s", "h", "Any set of characteristics an entity has in a context."),
        ("essif-lab-framework:role", "BR", "s", "h", ""),
        ("toip-main-glossary:role-credential", "RE", "e", "m", ""),
        ("toip-main-glossary:trusted-role", "RE", "e", "m", ""),
    ]),
    concept("TA-018", "Controller of an identifier", "Control of identifiers", "acting-for", "Missing",
            "w3c-cid-1.0:controller", (1, 1, 1, 2, 2), True,
            "No DTG source defines controller; DTG specs rely on W3C (reference: CID 1.0, assumed per the "
            "stage 2 rule). DTG also uses controller for whoever controls a DTG node ('controllers of a DTG node'; "
            "the white paper's principal as 'ultimate controller'), and Credentials notes 'a guardian may control "
            "a ward's identifier'. KERI's controller is a close match for identifier control, proven through a "
            "KEL, and may be a set of controlling entities.", [
        ("dtg-cred-spec:controller", "A", "n", "m", "'ordinarily the issuer itself, but need not be'."),
        ("dtg-trust-tasks-spec:verifiable-identifier", "A", "n", "h", "'A string identifier whose controller is verifiable'."),
        ("dtg-trust-tasks-spec:controller", "A", "n", "m", "Controller document."),
        ("dtg-vti-spec:controller", "A", "n", "l", ""),
        ("dtg-zkp-spec:controller", "A", "n", "l", "'independent key controllers'."),
        ("dtg-zkp-tf:controller", "A", "n", "l", ""),
        ("dtg-fpp-white-paper:controller", "A", "n", "m", "Quotes the ToIP VID definition."),
        ("dtg-architecture-baseline:controller", "W", "s", "l", "Controllers of a DTG node, not of an identifier."),
        ("dtg-trust-tasks-registry:role-account-controller-or-administrator", "A", "e", "l", ""),
        ("w3c-cid-1.0:controller", "CL", "n", "h", "Reference meaning assumed for DTG."),
        ("w3c-did-1.0:did-controller", "CL", "e", "h", ""),
        ("toip-main-glossary:controller", "CL", "e", "m", ""),
        ("toip-main-glossary:did-controller", "CL", "e", "h", ""),
        ("toip-main-glossary:toip-controller", "CL", "e", "m", ""),
        ("toip-main-glossary:identity-controller", "RE", "s", "m", "Controls an identity, not an identifier."),
        ("toip-main-glossary:device-controller", "RE", "s", "m", ""),
        ("toip-main-glossary:control-authority", "RE", "e", "m", ""),
        ("essif-lab-framework:controller", "RE", "s", "m", "A role in ensuring an entity behaves a certain way."),
        ("essif-lab-framework:controllership", "RE", "s", "m", ""),
        ("essif-lab-framework:control", "RE", "s", "l", ""),
        ("keri-suite-glossary:controller", "CL", "s", "h",
         "Proves control through the AID's KEL and may be a set (multi-sig); otherwise the same role."),
        ("keri-wot-terms:controller", "CL", "s", "h", "As the KSWG glossary."),
        ("keri-spec:controller", "CL", "s", "h", "A tref of the KSWG glossary."),
        ("keri-acdc-spec:controller", "CL", "s", "h", "A tref."),
        ("keri-did-webs:controller", "CL", "s", "h", "A tref; did:webs bridges the KERI controller and the DID controller."),
        ("keri-acdc-spec:on-behalf-of", "RE", "e", "m", "Controllers 'make statements on behalf of the associated AID'."),
        ("keri-suite-glossary:rotation-authority", "RE", "s", "m", ""),
        ("keri-wot-terms:rotation-authority", "RE", "s", "m", ""),
    ]),
    concept("TA-019", "Subject of an access control entry", "Delegation and authority", "acting-for", "Missing",
            "dtg-vti-spec:subject", (2, 1, 1, 0, 2), False,
            "VTI defines subject for access control ('The party an access control entry names'). Credentials "
            "and W3C use subject for what a credential is about (TA-020). VTI itself also uses the credential "
            "sense (recognition: 'agreement of their subjects').", [
        ("dtg-vti-spec:subject", "O", "", "h", "Conflicts in wording with TA-020; same word, two concepts."),
        ("dtg-trust-tasks-registry:role-subject", "A", "e", "l", "Party role in ACL tasks."),
        ("dtg-trust-tasks-registry:role-invited-subject", "A", "e", "l", ""),
    ]),
    concept("TA-020", "Subject of a credential or identifier", "Credential roles", "entity-model", "Missing",
            "w3c-vcdm-2.0:subject", (1, 1, 0, 1, 1), False,
            "DTG relies on W3C. KERI's issuee is the targeted party of an ACDC, which is close to a credential's "
            "subject (and is also its holder).", [
        ("dtg-cred-spec:subject", "A", "n", "m", "Credential subject."),
        ("dtg-trust-tasks-spec:subject", "A", "e", "l", ""),
        ("w3c-vcdm-2.0:subject", "CL", "n", "h", "Reference meaning."),
        ("w3c-did-1.0:did-subject", "CL", "e", "h", ""),
        ("w3c-cid-1.0:subject", "CL", "e", "h", ""),
        ("toip-main-glossary:subject", "CL", "e", "h", ""),
        ("toip-main-glossary:did-subject", "CL", "e", "h", ""),
        ("toip-main-glossary:data-subject", "NA", "e", "m", "Natural persons only (GDPR)."),
        ("essif-lab-framework:subject", "CL", "e", "m", ""),
        ("keri-suite-glossary:issuee", "CL", "s", "m", "The entity to which an ACDC's claims are asserted."),
        ("keri-wot-terms:issuee", "CL", "s", "m", ""),
        ("keri-acdc-spec:issuee", "CL", "s", "m", "A tref."),
    ]),
    concept("TA-021", "Holder (of credentials)", "Credential roles", "entity-model", "Missing",
            "w3c-vcdm-2.0:holder", (1, 1, 0, 0, 2), False,
            "DTG relies on W3C, except VTI, which uses `holder` as the name of an access-control capability.", [
        ("dtg-cred-spec:holder", "A", "n", "h", ""),
        ("dtg-zkp-tf:holder", "A", "n", "m", ""),
        ("dtg-vti-spec:holder", "W", "s", "h", "`holder` is a capability 'marked additive because no role implies it'."),
        ("dtg-trust-tasks-registry:role-holder", "A", "e", "l", ""),
        ("w3c-vcdm-2.0:holder", "CL", "n", "h", "Reference meaning."),
        ("toip-main-glossary:holder", "CL", "e", "m", "'A role an agent performs' as controller of keys and credentials."),
        ("essif-lab-framework:holder", "RE", "s", "m", "A component, not a party."),
        ("keri-suite-glossary:issuee", "RE", "s", "m", "ACDC has no separate holder; the issuee holds."),
    ]),
    concept("TA-022", "Issuer (responsible for a credential or document)", "Credential roles", "entity-model",
            "Missing", "dtg-trust-tasks-spec:issuer", (1, 1, 1, 1, 1), False,
            "Trust Tasks: the issuer member identifies 'the party responsible for the document's content'.", [
        ("dtg-trust-tasks-spec:issuer", "A", "n", "h", "DTG reference."),
        ("dtg-trust-tasks-spec:producer", "S", "e", "h", "'Synonym: issuer when referring to the value carried in the document's issuer member'."),
        ("dtg-vti-spec:issuer", "A", "n", "m", ""),
        ("w3c-vcdm-2.0:issuer", "CL", "e", "h", ""),
        ("toip-main-glossary:issuer", "CL", "e", "m", ""),
        ("essif-lab-framework:issuer", "RE", "s", "m", "A component, not a party."),
        ("keri-suite-glossary:issuer", "CL", "e", "h", "Asserts claims and creates an ACDC."),
        ("keri-wot-terms:issuer", "CL", "e", "h", ""),
        ("keri-acdc-spec:issuer", "CL", "e", "h", "A tref."),
    ]),
    concept("TA-023", "Recipient (consumer) of a Trust Task", "Credential roles", "entity-model", "Missing",
            "dtg-trust-tasks-spec:consumer", (2, 2, 0, 0, 0), False, "Trust Tasks only.", [
        ("dtg-trust-tasks-spec:consumer", "O", "", "h", "'Synonym: recipient party'."),
    ]),
    concept("TA-024", "Operator: who runs a node or client and answers for it", "Agents and representation",
            "acting-for", "Missing", "dtg-vti-spec:operator", (2, 0, 2, 1, 1), False,
            "VTI: 'The human or organisation responsible for running a node or a client'. KERI's operator is "
            "edge logic in ACDC: a false friend.", [
        ("dtg-vti-spec:operator", "A", "n", "h", "DTG reference."),
        ("dtg-trust-tasks-spec:operator", "A", "n", "m", ""),
        ("dtg-trust-tasks-registry:role-operator", "A", "n", "m", ""),
        ("dtg-trust-tasks-registry:role-backup-operator", "A", "n", "l", ""),
        ("dtg-trust-tasks-registry:role-community-operator", "A", "n", "l", ""),
        ("dtg-trust-tasks-registry:role-holder-operator", "A", "n", "l", ""),
        ("keri-suite-glossary:operator", "NC", "", "h", "False friend: an edge-logic operator in ACDC."),
        ("keri-wot-terms:operator", "NC", "", "h", "False friend."),
        ("keri-acdc-spec:operator", "NC", "", "h", "False friend (tref)."),
        ("keri-dossier-spec:operator", "NC", "", "h", "False friend (tref)."),
        ("keri-dossier-spec:threshold-operator", "NC", "", "h", "False friend."),
        ("keri-dossier-spec:revocation-operator", "NC", "", "h", "False friend."),
    ]),
    concept("TA-025", "Administrator", "Agents and representation", "acting-for", "Missing", "open",
            (1, 1, 1, 0, 2), False,
            "VTI defines context administrator and super-administrator as access control entries (artefacts); "
            "the Trust Tasks registry and the baseline use administrator for a person or party (236 declarations).", [
        ("dtg-vti-spec:context-administrator", "W", "s", "h", "'An access control entry with an administrative role'."),
        ("dtg-vti-spec:super-administrator", "W", "s", "h", "An access control entry."),
        ("dtg-trust-tasks-registry:role-administrator", "A", "n", "h", "Party sense; majority reading."),
        ("dtg-trust-tasks-registry:role-community-administrator", "A", "n", "m", ""),
        ("dtg-trust-tasks-registry:role-super-administrator", "A", "n", "m", ""),
        ("dtg-trust-tasks-registry:role-context-administrator", "A", "n", "m", "Same name as VTI's entry, as a party."),
        ("dtg-trust-tasks-registry:role-registry-administrator", "A", "n", "l", ""),
    ]),
    concept("TA-026", "Verifiable trust agent (VTA)", "Agents and representation", "entity-model", "Current",
            "dtg-vti-spec:verifiable-trust-agent", (2, 2, 1, 1, 1), False,
            "VTI: 'The key, credential and authority root for a principal'. Credentials and the DTG Glossary: "
            "'A digital agent that represents a DTG node', possibly one of several in a VTA network. Consistent, "
            "with different emphasis.", [
        ("dtg-vti-spec:verifiable-trust-agent", "A", "n", "h", "DTG reference (umbrella)."),
        ("dtg-cred-spec:verifiable-trust-agent", "A", "e", "m", "Represents a node; may be one of a VTA network."),
        ("dtg-glossary-gdoc:verifiable-trust-agent", "A", "e", "m", "Same text as Credentials."),
        ("dtg-fpp-white-paper:verifiable-trust-agent", "A", "e", "m", ""),
        ("dtg-cred-spec:local-vta", "A", "n", "m", "Specialisation."),
        ("dtg-cred-spec:cloud-vta", "A", "n", "m", "Specialisation."),
        ("dtg-glossary-gdoc:local-vta", "A", "e", "m", ""),
        ("dtg-glossary-gdoc:cloud-vta", "A", "e", "m", ""),
        ("dtg-trust-tasks-registry:role-verifiable-trust-agent", "A", "n", "m", ""),
        ("dtg-trust-tasks-registry:role-executor-verifiable-trust-agent", "A", "n", "l", ""),
        ("toip-main-glossary:digital-agent", "CL", "s", "m", "Acts 'on behalf of its controller' with a wallet."),
        ("keri-wot-terms:agent", "RE", "s", "m", "'A representative for an identity'; a KERI agent hosts AIDs."),
    ]),
    concept("TA-027", "Personal VTA (personal network manager)", "Agents and representation", "entity-model",
            "Current", "dtg-cred-spec:personal-vta", (0, 1, 0, 0, 1), False, "", [
        ("dtg-cred-spec:personal-vta", "A", "n", "h", "DTG reference."),
        ("dtg-cred-spec:personal-network-manager", "S", "e", "m", "'serves as a VTA for an individual person'."),
        ("dtg-glossary-gdoc:personal-vta", "A", "e", "h", ""),
        ("dtg-glossary-gdoc:personal-network-manager", "S", "e", "m", ""),
    ]),
    concept("TA-028", "Community VTA", "Agents and representation", "entity-model", "Current",
            "dtg-cred-spec:community-vta", (0, 1, 0, 0, 1), False, "", [
        ("dtg-cred-spec:community-vta", "A", "n", "h", ""),
        ("dtg-glossary-gdoc:community-vta", "A", "e", "h", ""),
    ]),
    concept("TA-029", "Verifiable trust service provider", "Agents and representation", "acting-for",
            "Current", "dtg-cred-spec:verifiable-trust-service-provider", (0, 0, 1, 0, 1), False,
            "Offers services 'on behalf of individuals, VTCs, or VTNs'.", [
        ("dtg-cred-spec:verifiable-trust-service-provider", "A", "n", "h", ""),
        ("dtg-glossary-gdoc:verifiable-trust-service-provider", "A", "e", "h", ""),
    ]),
    concept("TA-030", "Persona", "Identifiers", "entity-model", "Current", "dtg-cred-spec:persona",
            (1, 1, 0, 0, 1), False, "Consistent across DTG.", [
        ("dtg-cred-spec:persona", "A", "n", "h", "DTG reference."),
        ("dtg-glossary-gdoc:persona", "A", "e", "h", "Names the identifier 'persona DID'."),
        ("dtg-vti-spec:persona", "A", "n", "m", ""),
        ("dtg-zkp-spec:persona", "A", "n", "m", ""),
        ("dtg-zkp-tf:persona", "A", "n", "m", ""),
        ("dtg-htx-taxonomy:persona", "A", "n", "m", ""),
        ("dtg-fpp-white-paper:persona", "A", "n", "m", ""),
        ("dtg-architecture-baseline:persona", "A", "n", "m", "P-DID."),
        ("keri-suite-glossary:", "NC", "", "m", KERI_SEARCHED),
    ]),
    concept("TA-031", "Persona DID", "Identifiers", "entity-model", "Out of date", "open", (1, 2, 0, 0, 2), False,
            "Opposite readings. VTI: 'A person's own identity, under which the person, through their VTA, acts "
            "as themselves'. DTG Glossary: 'A DID used by one party to assert a persona to the counterparty'.", [
        ("dtg-vti-spec:persona-did", "W", "s", "h", "The person's own identity."),
        ("dtg-glossary-gdoc:persona-did", "W", "s", "h", "An identifier for a persona asserted to a counterparty."),
    ]),
    concept("TA-032", "Relationship DID", "Identifiers", "entity-model", "Out of date",
            "dtg-vti-spec:relationship-did", (1, 1, 0, 0, 1), False,
            "VTI covers one relationship, one community or one trust context; the DTG Glossary only peer-to-peer.", [
        ("dtg-vti-spec:relationship-did", "A", "n", "h", "DTG reference."),
        ("dtg-glossary-gdoc:relationship-did", "W", "s", "m", "Peer-to-peer relationships only."),
    ]),
    concept("TA-033", "Verifiable identifier (VID)", "Identifiers", "entity-model", "Out of date",
            "dtg-trust-tasks-spec:verifiable-identifier", (1, 2, 0, 2, 1), True,
            "The DTG Glossary's four kinds of DTG VID (R-DID, M-DID, C-DID, P-DID) do not match VTI's DID "
            "classes. A KERI AID is one kind of VID.", [
        ("dtg-trust-tasks-spec:verifiable-identifier", "A", "n", "h", "DTG reference."),
        ("dtg-cred-spec:dtg-verifiable-identifier", "A", "n", "h", "Specialisation: a VID for a DTG node."),
        ("dtg-glossary-gdoc:dtg-verifiable-identifier", "A", "e", "m", "Lists four DID types that later specs do not use."),
        ("toip-main-glossary:verifiable-identifier", "CL", "e", "h", ""),
        ("w3c-cid-1.0:controlled-identifier", "CL", "e", "m", ""),
        ("toip-main-glossary:autonomic-identifier", "NA", "e", "m", ""),
        ("toip-main-glossary:aid", "NA", "e", "m", ""),
        ("keri-suite-glossary:autonomic-identifier", "NA", "e", "h", "Self-certifying; one kind of VID."),
        ("keri-suite-glossary:aid", "NA", "e", "h", ""),
        ("keri-wot-terms:autonomic-identifier", "NA", "e", "h", ""),
        ("keri-spec:autonomic-identifier", "NA", "e", "h", "A tref."),
        ("keri-acdc-spec:autonomic-identifier", "NA", "e", "h", "A tref."),
        ("keri-cesr-spec:autonomic-identifier", "NA", "e", "h", "A tref."),
        ("keri-did-webs:autonomic-identifier", "NA", "e", "h", "A tref."),
        ("keri-did-webs:aid-controlled-identifier", "NA", "e", "m", "Identifiers sharing an AID."),
        ("keri-suite-glossary:verifiable-identifier", "CL", "e", "m", "A tref."),
        ("keri-did-webs:verifiable-identifier", "CL", "e", "m", "A tref."),
        ("keri-wot-terms:verifiable-identifier", "CL", "s", "m", "'verifiable DID': narrower wording."),
    ]),
    # ------------------------------------------------------------------ communities
    concept("TA-034", "Member of a community (VTC member)", "Communities and membership", "entity-model",
            "Out of date", "open", (2, 2, 1, 0, 1), False,
            "VTI: a member is 'admitted' and 'Admission is a decision made under community authority, not the "
            "completion of a join exchange'. Credentials: a VTC member is one that 'has accepted a VMC from a VTC "
            "by issuing the reverse VMC that completes the membership edge'. The DTG Glossary lacks the reverse "
            "VMC. Used in 281 VTI requirement sentences.", [
        ("dtg-vti-spec:member", "W", "s", "h", "Admission by community decision."),
        ("dtg-cred-spec:vtc-member", "W", "s", "h", "Membership by completing the edge."),
        ("dtg-glossary-gdoc:vtc-member", "W", "s", "m", "No reverse VMC."),
        ("dtg-cred-spec:member", "A", "n", "m", "Follows Credentials."),
        ("dtg-cred-spec:vtn-member", "A", "n", "m", "Specialisation for VTNs."),
        ("dtg-glossary-gdoc:vtn-member", "A", "e", "m", ""),
        ("dtg-trust-tasks-registry:role-member-or-administrator", "A", "e", "l", ""),
        ("toip-main-glossary:governed-party", "RE", "s", "m", "A party whose roles are governed by a governance framework."),
        ("keri-suite-glossary:", "NC", "", "m", KERI_SEARCHED),
    ]),
    concept("TA-035", "Verifiable trust community (VTC)", "Communities and membership", "entity-model", "Current",
            "dtg-cred-spec:verifiable-trust-community", (2, 1, 1, 0, 1), False,
            "VTI emphasises the community as an authority node; Credentials the community as a logical entity "
            "with members. Consistent.", [
        ("dtg-cred-spec:verifiable-trust-community", "A", "n", "h", "DTG reference."),
        ("dtg-vti-spec:verifiable-trust-community", "A", "e", "m", "'A community authority ... the node that decides who is a member'."),
        ("dtg-glossary-gdoc:verifiable-trust-community", "A", "e", "h", ""),
        ("dtg-fpp-white-paper:verifiable-trust-community-dtg-node-type", "A", "e", "m", ""),
        ("toip-main-glossary:organization", "RE", "s", "m", "ToIP organizations are made of parties; VTCs can have devices and agents as members."),
        ("keri-suite-glossary:", "NC", "", "m", KERI_SEARCHED),
    ]),
    concept("TA-036", "Verifiable trust network (VTN)", "Communities and membership", "entity-model",
            "Out of date", "dtg-cred-spec:verifiable-trust-network", (1, 1, 0, 0, 1), False,
            "The DTG Glossary has VTCs only as members; Credentials and VTI add nested VTNs.", [
        ("dtg-cred-spec:verifiable-trust-network", "A", "n", "h", "DTG reference."),
        ("dtg-vti-spec:verifiable-trust-network", "A", "e", "m", ""),
        ("dtg-glossary-gdoc:verifiable-trust-network", "W", "s", "m", "No nested VTNs."),
    ]),
    concept("TA-037", "Trust anchor and initiator of a community", "Communities and membership", "entity-model",
            "Out of date", "dtg-cred-spec:vtc-trust-anchor", (0, 1, 1, 0, 1), False,
            "The DTG Glossary's CTA becomes a member automatically; Credentials requires the reverse VMC.", [
        ("dtg-cred-spec:vtc-trust-anchor", "A", "n", "h", "DTG reference."),
        ("dtg-cred-spec:community-trust-anchor", "A", "n", "h", "Specialisation."),
        ("dtg-cred-spec:initiator", "A", "n", "h", "Specialisation."),
        ("dtg-cred-spec:vtn-trust-anchor", "A", "n", "m", ""),
        ("dtg-glossary-gdoc:vtc-trust-anchor", "A", "e", "h", ""),
        ("dtg-glossary-gdoc:community-trust-anchor", "W", "s", "m", "'automatically issued a VMC to become a VTC member'."),
        ("dtg-glossary-gdoc:initiator", "A", "e", "h", ""),
        ("dtg-glossary-gdoc:vtn-trust-anchor", "A", "e", "h", ""),
    ]),
    # ------------------------------------------------------------------ custody, guardianship, fiduciary
    concept("TA-038", "Recovery custodian (holds a recovery key)", "Custody and guardianship", "acting-for",
            "Missing", "dtg-vti-spec:recovery-custodian", (1, 0, 1, 1, 1), False,
            "VTI's recovery custodian may be 'an offline key file, a hardware token' as well as a second VTA or a "
            "person: not necessarily a party. ToIP's custodian is a party with duties to a principal.", [
        ("dtg-vti-spec:recovery-custodian", "A", "n", "h", "DTG reference."),
        ("dtg-vti-spec:threshold-custodian", "A", "n", "h", "A group of recovery custodians."),
        ("dtg-trust-tasks-registry:role-key-custodian", "A", "e", "m", ""),
        ("dtg-trust-tasks-registry:role-the-custodian-holding-the-key", "A", "e", "m", ""),
        ("toip-main-glossary:custodian", "RE", "s", "m", "A third party with rights and duties to a principal."),
        ("keri-spec:custodian", "RE", "s", "m", "Holds an identifier's current signing keys."),
    ]),
    concept("TA-039", "Custodial control: another operates a presence for its principal", "Custody and guardianship",
            "acting-for", "Missing", "dtg-architecture-baseline:custodial-control", (0, 0, 2, 1, 1), False,
            "Only the baseline names this mode; no DTG spec says who answers for acts done by a custodian.", [
        ("dtg-architecture-baseline:custodial-control", "A", "n", "h", "DTG reference."),
        ("dtg-architecture-baseline:sovereign-control", "O", "", "m", "The contrasting mode."),
        ("toip-main-glossary:custodian", "CL", "s", "m", "Hosts and safeguards a principal's keys and assets."),
        ("toip-main-glossary:custodianship-arrangement", "RE", "e", "m", ""),
        ("keri-suite-glossary:custodial-agent", "CL", "s", "m", "Signing authority granted to a custodian that hosts the agent."),
        ("keri-wot-terms:custodial-agent", "CL", "s", "m", ""),
        ("keri-suite-glossary:custodial-rotation", "RE", "s", "m", "Split of signing and rotation authority."),
        ("keri-wot-terms:custodial-rotation", "RE", "s", "m", ""),
        ("keri-suite-glossary:signing-authority", "RE", "s", "m", "'authority to sign on behalf of the controller'."),
        ("keri-wot-terms:signing-authority", "RE", "s", "m", ""),
    ]),
    concept("TA-040", "Guardian: acting for someone who cannot fully act for themselves", "Custody and guardianship",
            "acting-for", "Missing", "open", (0, 0, 2, 0, 1), False,
            "DTG has one use in a specification ('a guardian may control a ward's identifier') and RAHP personas "
            "for carers, a registered lasting power of attorney and supported decision-making. The white paper "
            "uses guardian for a protective AI agent, a different sense. ToIP and eSSIF-Lab define guardianship "
            "fully; DTG has no definition.", [
        ("dtg-cred-spec:guardian", "A", "n", "m", "The only use in a DTG spec; reading proposed for the reference."),
        ("dtg-rahp-toolkit:carer", "A", "n", "m", "Persona goal: identity 'not a proxy created for his carer'."),
        ("dtg-fpp-white-paper:guardian", "W", "s", "m", "'guardians of AI agents'."),
        ("dtg-fpp-white-paper:privacy-guardian-agent", "W", "s", "m", "A protective agent, not guardianship."),
        ("toip-main-glossary:guardian", "BR", "s", "h", "Rights and duties in a guardianship arrangement, beyond identifier control."),
        ("toip-main-glossary:guardianship-arrangement", "RE", "e", "h", ""),
        ("toip-main-glossary:guardianship-credential", "RE", "e", "h", ""),
        ("toip-main-glossary:dependent", "RE", "e", "h", "The person cared for."),
        ("essif-lab-framework:guardian", "BR", "s", "h", ""),
        ("essif-lab-framework:guardianship", "RE", "e", "h", ""),
        ("essif-lab-framework:guardianship-arrangement", "RE", "e", "h", ""),
        ("essif-lab-framework:dependent", "RE", "e", "h", ""),
        ("w3c-did-1.0:did-delegate", "RE", "s", "m", "Its example: 'a parent who controls a child's DID document'."),
        ("keri-suite-glossary:", "NC", "", "m", KERI_SEARCHED),
    ]),
    concept("TA-041", "Fiduciary agent", "Custody and guardianship", "acting-for", "Missing",
            "dtg-fpp-white-paper:fiduciary-trust-agent", (0, 0, 1, 0, 1), False, "White paper only.", [
        ("dtg-fpp-white-paper:fiduciary-trust-agent", "A", "n", "h", "DTG reference."),
        ("dtg-fpp-white-paper:fiduciary", "A", "n", "m", ""),
        ("toip-main-glossary:fiduciary", "BR", "e", "m", "Any person in a legal or ethical relationship of trust."),
    ]),
    concept("TA-042", "Consent", "Delegation and authority", "acting-for", "Missing", "open", (2, 1, 2, 0, 2), False,
            "VTI: 'A requirement that one or more parties other than the caller approve an operation'. "
            "Credentials: a member's withdrawable consent to a grant. Trust Tasks: whether a task needs consent is "
            "policy, never declared by a specification.", [
        ("dtg-vti-spec:consent", "W", "s", "h", "Multi-party approval of an operation."),
        ("dtg-cred-spec:consent", "W", "s", "m", "A member's consent, withdrawn through a status list."),
        ("dtg-trust-tasks-spec:consent", "A", "e", "m", "Consent as policy."),
        ("dtg-architecture-baseline:consent", "A", "e", "l", "Principle: intentional trust tasks."),
        ("dtg-vti-spec:approver", "A", "n", "h", "Satisfies a consent requirement."),
    ]),
    concept("TA-043", "Owner", "Agents and representation", "acting-for", "Missing", "open", (0, 0, 1, 0, 1), False,
            "Used only as Trust Task party roles.", [
        ("dtg-trust-tasks-registry:role-owner", "A", "n", "m", ""),
        ("dtg-trust-tasks-registry:role-did-owner", "A", "n", "m", ""),
        ("toip-main-glossary:owner", "CL", "e", "m", ""),
        ("essif-lab-framework:owner", "CL", "e", "m", ""),
        ("essif-lab-framework:ownership", "RE", "e", "m", ""),
        ("toip-general-glossary:owner", "CL", "e", "l", "A link to the ToIP glossary."),
        ("toip-general-glossary:ownership", "RE", "e", "l", ""),
    ]),
]


def main():
    terms = {}
    with (DATA / "terms.csv").open(encoding="utf-8") as f:
        for r in csv.DictReader(f):
            terms[r["term_id"]] = r
    sources = {}
    with (DATA / "sources.csv").open(encoding="utf-8") as f:
        for r in csv.DictReader(f):
            sources[r["source_id"]] = r
    in_scope_specs = {"dtg-vti-spec", "dtg-cred-spec", "dtg-trust-tasks-spec", "dtg-zkp-spec"}

    concepts, mappings, problems = [], [], []
    for c in C:
        has_spec_def = False
        for tid, code, diff, conf, note in c["maps"]:
            sid = tid.split(":", 1)[0]
            if tid.endswith(":"):
                if sid not in sources:
                    problems.append(f"{c['cid']}: unknown source {sid}")
            elif tid not in terms:
                problems.append(f"{c['cid']}: unknown term {tid}")
                continue
            role = sources[sid]["role"]
            within = role == "in-scope"
            if within and code not in LABEL:
                problems.append(f"{c['cid']}: {tid} needs an alignment label, got {code}")
            if not within and code not in REL:
                problems.append(f"{c['cid']}: {tid} needs a relation, got {code}")
            if within and tid in terms and terms[tid]["kind"] == "def" and sid in in_scope_specs:
                has_spec_def = True
            mappings.append(dict(
                concept_id=c["cid"], term_id=tid,
                alignment=LABEL.get(code, "") if within else "",
                relation=REL.get(code, "") if not within else "",
                note=note, difference=DIFF[diff], confidence=CONF[conf], checked_by="not yet reviewed"))
        i = c["impacts"]
        concepts.append(dict(
            concept_id=c["cid"], label=c["label"], cluster=c["cluster"], priority="",
            glossary_state=c["gstate"], term_status="draft" if has_spec_def else "proposed",
            owner="", action="", issue="", notes=c["notes"],
            theme=c["theme"], impacts=f"I1={i[0]};I2={i[1]};I3={i[2]};I4={i[3]};I5={i[4]}" +
                                      (";interface" if c["interface"] else ""),
            dtg_reference=c["dtg_ref"]))
    if problems:
        raise SystemExit("\n".join(problems))
    with (DATA / "concepts.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=CONCEPT_COLUMNS + CONCEPT_EXTRA)
        w.writeheader()
        w.writerows(concepts)
    with (DATA / "mappings.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=MAPPING_COLUMNS + MAPPING_EXTRA)
        w.writeheader()
        w.writerows(mappings)
    mapped = {m["term_id"] for m in mappings}
    unmapped = [t for t, r in terms.items() if t not in mapped]
    print(f"{len(concepts)} concepts, {len(mappings)} mappings; {len(unmapped)} of {len(terms)} terms unmapped")
    (DATA.parent / "notes" / "04-unmapped-terms.txt").write_text(
        "# Terms extracted at stage 3 but not mapped to any concept at stage 4 (generated by scripts/crosswalk.py)\n"
        + "\n".join(f"{t}\t{terms[t]['theme']}" for t in unmapped) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
