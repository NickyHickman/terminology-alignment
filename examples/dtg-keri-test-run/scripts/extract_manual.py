"""Stage 3: quotes chosen by hand from body text, where the automatic search took a weaker
sentence. Each quote is checked against the pinned file (whitespace and Markdown emphasis
ignored); the extractor fails if the text is not found, so a quote can never drift from the source.
A manual row replaces an automatic row with the same term_id."""
import re

from extract_lib import SRC, blob_link, plain, repo_pin, shorten, slug

FPP = "fpp-white-paper/The First Person Project White Paper V2.0.md"
ARCH = "architecture/dtg-hybrid-interaction-architecture-baseline.md"

# (source_id, term, file under the source's folder, exact text, kind, theme)
MANUAL = [
    ("dtg-fpp-white-paper", "principal", FPP,
     "Every VTA—even one representing an IoT device—has a principal—the ultimate controller of a DTG node. "
     "From a legal standpoint, the principal is the party bearing responsibility for the actions of the VTA.",
     "body", "acting-for"),
    ("dtg-fpp-white-paper", "verifiable trust agent", FPP,
     "What makes it a VTA is that: a) it is addressable via at least one DID, b) it can perform trust tasks "
     "with other VTAs, and c) it meets the security and privacy requirements of its principal.", "body", "entity-model"),
    ("dtg-fpp-white-paper", "agent (DTG node type)", FPP,
     "A software program capable of autonomous action that can accept delegated authority to act on behalf of "
     "its controller (includes AI agents.)", "def", "entity-model"),
    ("dtg-fpp-white-paper", "person (DTG node type)", FPP,
     "A natural person (the only node type supported by the PGP web of trust model).", "def", "entity-model"),
    ("dtg-fpp-white-paper", "device (DTG node type)", FPP,
     "A hardware computing device operating at an addressable network endpoint.", "def", "entity-model"),
    ("dtg-fpp-white-paper", "service (DTG node type)", FPP,
     "A software program performing defined functions at an addressable network endpoint.", "def", "entity-model"),
    ("dtg-fpp-white-paper", "verifiable trust community (DTG node type)", FPP,
     "Any form of group or organization whose members may be persons, devices, services, agents, or other VTCs.",
     "def", "entity-model"),
    ("dtg-fpp-white-paper", "verifiable delegation credential", FPP,
     "Of course, VDCs can be used for any other type of delegation relationship—person-to-person, VTC-to-person, "
     "person-to-VTC, etc.", "body", "acting-for"),
    ("dtg-fpp-white-paper", "privacy guardian agent", FPP,
     "This is a specific type of fiduciary trust agent whose job is to empower end-users with the tools and "
     "knowledge about personal privacy control that today is out of reach for all but the most dedicated privacy "
     "professionals.", "body", "acting-for"),
    ("dtg-fpp-white-paper", "fiduciary trust agent", FPP,
     "A personal VTA hosted by a fiduciary service provider (FSP) can serve as a fiduciary trust agent whose duty "
     "is not only to host and protect the individual’s lifetime portable memory, but to serve as their digital "
     "guardian in the world of AI.", "body", "acting-for"),
    ("dtg-architecture-baseline", "actor", ARCH,
     "These actors exist independently of the DTG. What the DTG cares about is their DTG presence: the actor's "
     "operational presence in the graph.", "body", "entity-model"),
    ("dtg-architecture-baseline", "DTG presence", ARCH,
     "A DTG presence is not the actor itself; it's the bundle of identifiers, VTA infrastructure, credentials, "
     "and governance context through which the actor can be addressed, verified, and brought into trust "
     "relationships.", "def", "entity-model"),
    ("dtg-architecture-baseline", "DTG node view", ARCH,
     "A DTG node view is the graph-level view of an identified and reachable DTG presence.", "def", "entity-model"),
    ("dtg-architecture-baseline", "sovereign control", ARCH,
     "Sovereign: the actor defines, controls, and maintains their own DTG presence, including policy decisions",
     "def", "acting-for"),
    ("dtg-architecture-baseline", "delegated control", ARCH,
     "Delegated: the actor authorizes another actor or agent to act on their behalf, within explicitly granted "
     "permissions", "def", "acting-for"),
    ("dtg-architecture-baseline", "custodial control", ARCH,
     "Custodial: another actor operates or maintains the DTG presence, including policy constraints, without "
     "necessarily being the origin of identity or authority", "def", "acting-for"),
    ("dtg-architecture-baseline", "AI agent", ARCH,
     "Software agent that may be actor, delegate, or tool | May have its own DTG presence, act on behalf of "
     "another actor, or assist without independent DTG standing", "def", "entity-model"),
    ("keri-spec", "delegate (delegatee)", "spec/spec-body.md",
     "The `Delegate-Is-Delegator`, `DID` config trait enables the Controller to signal to validators that any "
     "Delegate (Delegatee) AIDs are to be treated as equivalent to the Delegator.", "body", "acting-for"),
    ("keri-acdc-spec", "chain of authority", "spec/spec-body.md",
     "This enables verifiable delegation chains of authority because the Issuee in one ACDC may become the Issuer "
     "of another ACDC.", "body", "acting-for"),
]

DIRS = {"dtg-fpp-white-paper": ""}


def norm(s):
    s = plain(s)
    s = re.sub(r"[*_`]", "", s)
    return re.sub(r"\s+", " ", s).strip()


def extract(sources):
    rows = []
    for sid, term, rel, quote, kind, theme in MANUAL:
        row = sources[sid]
        repo, sha = repo_pin(row)
        base = SRC if sid in DIRS else SRC / repo.split("/")[1]
        text = (base / rel).read_text(encoding="utf-8")
        lines = text.splitlines()
        target = norm(quote)
        line_no = None
        # Find the line where the quote starts (allowing for wrapped lines).
        for i in range(len(lines)):
            window = norm(" ".join(lines[i:i + 8]))
            if target in window and target[:30] in norm(" ".join(lines[i:i + 2])):
                line_no = i + 1
                break
        if line_no is None:
            raise SystemExit(f"manual quote not found in {sid}/{rel}: {quote[:60]}")
        link = blob_link(repo, sha, rel, line_no) if repo else row["link"]
        notes = "Selected by hand from body text; checked against the pinned file."
        if not repo:
            notes += f" Line {line_no} of the supplied text copy."
        rows.append(dict(term_id=f"{sid}:{slug(term)}", source_id=sid, term=term, definition=shorten(quote),
                         link=link, notes=notes, kind=kind, section="", req_count="", theme=theme))
    return rows
