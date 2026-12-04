"""Shared helpers for the stage 3 extractors.

Each extractor returns a list of dicts with the columns of terms.csv
(data-model.md) plus the extra columns agreed at stage 2: kind, section,
req_count, theme. Definitions are quoted from the source; the only change is
that Spec-Up-T and Markdown link markup is rendered as its plain text
(for example "[[ref: VTA]]" becomes "VTA"), and long definitions are cut at a
sentence boundary and marked " […]".
"""
import csv
import pathlib
import re

WS = pathlib.Path(__file__).resolve().parent.parent
SRC = WS / "sources"
DATA = WS / "data"

TERM_COLUMNS = ["term_id", "source_id", "term", "definition", "link", "notes"]
TERM_EXTRA = ["kind", "section", "req_count", "theme"]

MAX_DEF = 600

# ---- the slice (notes/02-rules.md section 2) ----
# Term names that put a term in the slice. Matched on the hyphenated slug of the term
# or any alias. Used for every source.
SLICE_NAMES = {
    "acting-for": {
        "principal", "delegate", "delegator", "delegatee", "delegation", "delegation-credential",
        "delegated-identifier", "cooperative-delegation", "nested-cooperative-delegated-identifiers",
        "verifiable-delegation-credential", "vdc", "verifiable-authority-credential", "vac",
        "authority", "authorization", "authorisation", "control-authority", "signing-authority",
        "rotation-authority", "organizational-authority", "governing-authority", "administering-authority",
        "mandate", "guardian", "guardianship", "guardianship-arrangement", "guardianship-credential",
        "dependent", "custodian", "custodianship-arrangement", "custodial-agent", "custodial-rotation",
        "recovery-custodian", "threshold-custodian", "operator", "threshold-operator", "revocation-operator",
        "controller", "did-controller", "identity-controller", "device-controller", "toip-controller",
        "controllership", "control", "did-delegate", "access-control-entry", "act-scope", "approve-scope",
        "approver", "capability", "consent", "context-administrator", "super-administrator",
        "designated-authorized-representative", "authorized-organizational-representative",
        "official-organizational-role", "engagement-context-role", "end-role", "representative", "proxy",
        "initiator", "owner", "ownership", "policy-enforcement-point", "fiduciary",
    },
    "entity-model": {
        "entity", "entities", "party", "parties", "actor", "agent", "digital-agent", "software-agent",
        "ai-agent", "person", "natural-person", "legal-person", "legal-entity", "organization",
        "organisation", "thing", "natural-thing", "man-made-thing", "human-being", "device",
        "subject", "did-subject", "data-subject", "holder", "issuer", "issuee", "relying-party",
        "first-party", "second-party", "third-party", "counterparty", "governed-party", "peer-party",
        "peer-actor", "peer-agent", "bridging-party", "role", "role-credential", "trusted-role",
        "member", "vtc-member", "vtn-member", "persona", "persona-did", "dtg-node", "node",
        "verifiable-trust-agent", "vta", "personal-vta", "community-vta", "cloud-vta", "local-vta",
        "verifiable-trust-community", "vtc", "verifiable-trust-network", "vtn", "client",
        "autonomic-identifier", "aid", "controlled-identifier", "aid-controlled-identifiers",
        "dtg-verifiable-identifier", "verifiable-identifier", "community-trust-anchor",
        "vtc-trust-anchor", "vtn-trust-anchor", "producer", "consumer", "key-role", "key-role-identity",
        "bootstrap-identity", "service-did", "relationship-did", "host-service", "mediator",
        "verifiable-trust-service-provider", "personal-network-manager", "identity-verification-provider",
    },
}

# Words in a DTG definition that put it in the slice even if its name does not.
SLICE_CONTENT = re.compile(
    r"on behalf of|in (?:the|its|their|another's|a principal's) name|\bacts? for\b|\bacting for\b|delegat|"
    r"\bprincipal\b|\bguardian|\bcustodian|responsib|accountab|granted authority",
    re.I)


def slug(s):
    s = re.sub(r"[^\w\s-]", "", s.lower()).strip()
    return re.sub(r"[\s_]+", "-", s)


def theme_for(names):
    for t in ("acting-for", "entity-model"):
        if any(slug(n) in SLICE_NAMES[t] for n in names):
            return t
    return None


def plain(text):
    """Render Spec-Up-T and Markdown markup as its plain text, nothing else."""
    text = re.sub(r"\[\[(?:ref|xref|tref|iref):\s*(?:[^,\]]+,\s*)?([^\]]+?)\]\]",
                  lambda m: m.group(1).split(",")[0].strip(), text)
    text = re.sub(r"\[([^\]]+)\]\((?:[^()]|\([^)]*\))*\)", r"\1", text)   # [text](link)
    text = re.sub(r"\[([^\]]+)\]\(@\)", r"\1", text)
    text = re.sub(r"<[^>]+>", "", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def shorten(text):
    if len(text) <= MAX_DEF:
        return text
    cut = text[:MAX_DEF]
    m = list(re.finditer(r"[.;:](?=\s)", cut))
    if m and m[-1].end() > 150:
        cut = cut[:m[-1].end()]
    return cut.rstrip() + " […]"


def read_sources():
    with (DATA / "sources.csv").open(encoding="utf-8") as f:
        return {r["source_id"]: r for r in csv.DictReader(f)}


def repo_pin(source_row):
    """(owner/repo, sha) from a sources.csv link of the form github.com/<o>/<r>/tree/<sha>[/...]."""
    m = re.match(r"https://github.com/([^/]+/[^/]+)/tree/([0-9a-f]{40})", source_row["link"])
    return (m.group(1), m.group(2)) if m else (None, None)


def blob_link(repo, sha, path, line=None):
    return f"https://github.com/{repo}/blob/{sha}/{path}" + (f"#L{line}" if line else "")


# ---- requirement sentences (stage 2 rules, section 3) ----
REQ = re.compile(r"\b(MUST NOT|MUST|REQUIRED|SHALL NOT|SHALL|SHOULD NOT|SHOULD|RECOMMENDED|NOT RECOMMENDED|MAY|OPTIONAL)\b")
INFORMATIVE = re.compile(r"this (section|chapter|appendix) is informative", re.I)
NORMATIVE = re.compile(r"this (section|chapter|appendix) is normative", re.I)


def normative_sentences(md_text):
    """Requirement sentences in normative sections. A section is normative unless it, or a
    parent heading's section, says it is informative. Paragraphs, list items and table rows
    are split into sentences."""
    out = []
    stack = []  # (level, informative?)
    in_code = False
    para = []

    def flush():
        if not para:
            return
        block = " ".join(para)
        para.clear()
        informative = stack[-1][1] if stack else False
        if informative:
            return
        for s in re.split(r"(?<=[.!?])\s+(?=[A-Z*_\[`(])", block):
            if REQ.search(s):
                out.append(s)

    for line in md_text.splitlines():
        if line.strip().startswith("```"):
            in_code = not in_code
            flush()
            continue
        if in_code:
            continue
        h = re.match(r"^(#{1,6})\s", line)
        if h:
            flush()
            lvl = len(h.group(1))
            while stack and stack[-1][0] >= lvl:
                stack.pop()
            stack.append((lvl, stack[-1][1] if stack else False))
            continue
        if INFORMATIVE.search(line) and stack:
            stack[-1] = (stack[-1][0], True)
        elif NORMATIVE.search(line) and stack:
            stack[-1] = (stack[-1][0], False)
        if not line.strip() or line.lstrip().startswith(("|", "-", "*", "1.", "~")):
            flush()
        if line.strip():
            para.append(line.strip())
    flush()
    return out


def count_term(sentences, names):
    pats = [re.compile(r"(?<![\w-])" + re.escape(n) + r"(?:s|es)?(?![\w-])", re.I) for n in names if n]
    return sum(1 for s in sentences if any(p.search(plain(s)) for p in pats))
