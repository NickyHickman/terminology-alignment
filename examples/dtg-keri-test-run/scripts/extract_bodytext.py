"""Stage 3 body-text search: how a term is used where a source does not define it.

For each source and search term, take the first sentence that reads as a definition
("an X is ...", "X are ...", "X (ABBR)"), else the first sentence that uses it.
The quote is the sentence as written (markup rendered as plain text). Kind is `body`.
Also extracts the party roles declared in the Trust Tasks registry (kind `field`).
"""
import re

from extract_lib import (SRC, blob_link, count_term, normative_sentences, plain, repo_pin, shorten,
                         slug)

ACT = ["principal", "delegate", "delegator", "delegation", "guardian", "custodian", "operator",
       "controller", "on behalf of", "acting for", "fiduciary", "authority", "consent", "representative",
       "mandate", "proxy"]
ENT = ["entity", "party", "actor", "person", "natural person", "organization", "organisation",
       "legal entity", "AI agent", "software agent", "device", "member", "persona", "subject",
       "holder", "issuer", "issuee", "thing", "role"]

BODY = {
    "dtg-vti-spec": (["spec/[0-9]*.md", "spec/appendix.md", "spec/intro.md"], ACT + ENT),
    "dtg-cred-spec": (["spec/body.md", "spec/intro.md", "design-notes/*.md"], ACT + ENT),
    "dtg-trust-tasks-spec": (["spec/body.md", "spec/intro.md"], ACT + ENT),
    "dtg-zkp-spec": (["spec/*.md"], ACT + ENT),
    "dtg-zkp-tf": (["proof-of-liveness-requirements.md", "guide/spec/*.md", "DRAFTING-RULES.md"], ACT + ENT),
    "dtg-vsc-registry": (["purposes/*/*/profile.md", "predicates/*/*/profile.md"], ACT + ENT),
    "dtg-htx-taxonomy": (["docs/taxonomy/*.md", "docs/patterns/*.md"], ACT + ENT + ["agency"]),
    "dtg-rahp-toolkit": (["docs/*.md", "data/personas.yaml", "README.md"],
                         ["guardian", "carer", "LPA", "supported decision-maker", "delegated authority",
                          "on behalf of", "machine agent", "accountable"]),
    "dtg-architecture-baseline": (["architecture/*.md", "README.md"], ACT + ENT + ["AI agents", "controllers"]),
    "dtg-fpp-white-paper": (["The First Person Project White Paper V2.0.md"],
                            ACT + ENT + ["privacy guardian agent", "fiduciary service provider",
                                         "fiduciary trust agent", "verifiable delegation credential"]),
    "keri-spec": (["spec/spec-body.md"], ["delegation", "delegator", "delegate", "delegated identifier",
                                          "controller", "entity", "on behalf of", "custodian"]),
    "keri-acdc-spec": (["spec/spec-body.md"], ["delegation", "delegate", "on behalf of", "issuer", "issuee",
                                               "agent", "custodian", "legal entity", "authority", "entity"]),
    "keri-did-webs": (["spec/body.md"], ["controller", "delegation", "delegated", "DID subject", "entity"]),
    "keri-dossier-spec": (["spec/dossier-spec-body.md"], ["on behalf of", "party", "issuer", "agent",
                                                          "delegation", "authority", "legal entity"]),
}

REPO_DIR = {"dtg-fpp-white-paper": "fpp-white-paper"}

IMG = re.compile(r"!\[[^\]]*\]\([^)]*\)|\[image\d+\]: <data:[^>]*>|data:image/[^)\s>]+")


def blocks(text):
    """(start_line, paragraph_text) for each paragraph, list item or table row."""
    out, cur, start = [], [], 0
    for i, line in enumerate(text.splitlines(), 1):
        s = line.strip()
        new_unit = (not s) or s.startswith(("#", "|", "- ", "* ", "~")) or re.match(r"\d+\.\s", s)
        if new_unit and cur:
            out.append((start, " ".join(cur)))
            cur = []
        if s and not s.startswith("#"):
            if not cur:
                start = i
            cur.append(s)
    if cur:
        out.append((start, " ".join(cur)))
    return out


def sentences(block):
    return re.split(r"(?<=[.!?])\s+(?=[A-Z*_\[`(\"“])", block)


def heading_at(text, line_no):
    h = ""
    for i, line in enumerate(text.splitlines(), 1):
        if i > line_no:
            break
        if line.startswith("#"):
            h = re.sub(r"\{#.*?\}", "", line.lstrip("#")).strip()
    return h


def defining(term):
    """A sentence that reads as a definition of the term: it starts with the term and a copula,
    or introduces an abbreviation for it, or is a table row whose first cell is the term."""
    t = re.escape(term)
    return re.compile(
        rf"^\W*(?:an?\s+|the\s+)?{t}s?\W*\s+(?:is|are|means|refers to)\b|"
        rf"\b{t}s?\s*\((?:[A-Z][A-Za-z]{{1,6}})\)|"
        rf"^\|\s*\**{t}s?\**\s*\|", re.I)


# Terms quoted from their first use even when no definition or requirement sentence is found.
CORE = {"principal", "delegate", "delegator", "delegation", "on behalf of", "acting for", "guardian",
        "custodian", "controller", "fiduciary", "authority", "entity", "party", "actor", "persona",
        "AI agent", "software agent", "legal entity", "issuee", "delegated identifier", "delegated",
        "privacy guardian agent", "fiduciary service provider", "fiduciary trust agent",
        "verifiable delegation credential", "carer", "LPA", "supported decision-maker",
        "delegated authority", "machine agent", "accountable", "AI agents", "controllers", "agency"}

NOISE = re.compile(r"```|^\W*[{\[]|^>|\"[a-z]\":", re.I)


def extract(source_id, source_row, have_slugs):
    if source_id not in BODY:
        return [], 0
    globs, terms = BODY[source_id]
    repo, sha = repo_pin(source_row)
    base = SRC / (REPO_DIR.get(source_id) or repo.split("/")[1])
    files = sorted({p for g in globs for p in base.glob(g)})
    texts = {}
    for f in files:
        t = f.read_text(encoding="utf-8")
        texts[f] = IMG.sub("", t) if source_id == "dtg-fpp-white-paper" else t
    norm = []
    if source_id in ("dtg-vti-spec", "dtg-cred-spec", "dtg-trust-tasks-spec", "dtg-zkp-spec"):
        for f, t in texts.items():
            if "design-notes" not in f.as_posix():
                norm += normative_sentences(t)
    rows = []
    for term in terms:
        if slug(term) in have_slugs:
            continue
        pat = re.compile(r"(?<![\w-])" + re.escape(term) + r"(?:s|es)?(?![\w-])", re.I)
        first, best, req, uses = None, None, None, 0
        dpat = defining(term)
        for f, t in texts.items():
            for line_no, blk in blocks(t):
                units = [blk] if blk.startswith("|") else sentences(blk)
                for s in units:
                    if not pat.search(s) or NOISE.search(s):
                        continue
                    uses += 1
                    if first is None:
                        first = (f, line_no, s)
                    if best is None and dpat.search(s.strip()):
                        best = (f, line_no, s)
                    if req is None and norm and "design-notes" not in f.as_posix() and s in norm:
                        req = (f, line_no, s)
        hit = best or req or (first if term in CORE else None)
        if not hit:
            continue
        f, line_no, s = hit
        rel = f.relative_to(base).as_posix()
        if repo:
            link = blob_link(repo, sha, rel, line_no)
        else:
            link = source_row["link"]
        notes = ("Defining sentence in body text." if best else
                 "First requirement sentence using it; no defining sentence found." if req else
                 "First use; no defining sentence or requirement sentence found.")
        notes += f" {uses} sentence(s) use it in the files searched."
        if not repo:
            notes += f" Line {line_no} of the supplied text copy."
        if "design-notes" in rel:
            notes += " Design note: non-normative; the note says it does not describe the specified credential."
        acting = term in ACT or re.search(r"guard|deleg|behalf|fiduc|carer|LPA|decision|accountab", term, re.I)
        theme = "acting-for" if acting else "entity-model"
        rows.append(dict(
            term_id=f"{source_id}:{slug(term)}", source_id=source_id, term=term,
            definition=shorten(plain(s)), link=link, notes=notes, kind="body",
            section=heading_at(texts[f], line_no),
            req_count=str(count_term(norm, [term])) if norm else "", theme=theme))
    return rows, len(files)


def registry_roles(source_id, source_row):
    """Party roles declared in Trust Task specifications whose names fall in the slice."""
    repo, sha = repo_pin(source_row)
    base = SRC / "dtgwg-trust-tasks-tf"
    want = re.compile(r"acting for|principal|delegate|custodian|authority|guardian|agent|operator|owner|"
                      r"administrator|controller|subject|holder", re.I)
    found = {}
    for f in sorted(base.glob("specs/**/spec.md")):
        lines = f.read_text(encoding="utf-8").splitlines()
        for i, line in enumerate(lines, 1):
            m = re.match(r"\s*- role:\s*\"?(.+?)\"?\s*$", line)
            if m and want.search(m.group(1)):
                key = m.group(1).strip().lower()
                rec = found.setdefault(key, {"name": m.group(1).strip(), "n": 0, "at": (f, i)})
                rec["n"] += 1
    rows = []
    for key, rec in sorted(found.items(), key=lambda kv: -kv[1]["n"]):
        strong = re.search(r"acting for|principal|delegate|custodian|guardian", key)
        if rec["n"] < 3 and not strong:
            continue
        f, i = rec["at"]
        rel = f.relative_to(base).as_posix()
        rows.append(dict(
            term_id=f"{source_id}:role-{slug(rec['name'])}"[:120], source_id=source_id,
            term=rec["name"], definition=f"role: {rec['name']}", link=blob_link(repo, sha, rel, i),
            notes=f"Party role declared in the front matter of {rec['n']} Trust Task specification file(s) "
                  f"(all versions); first at {rel}.",
            kind="field", section="parties (front matter)", req_count="",
            theme="acting-for" if re.search(r"acting for|principal|delegate|custodian|guardian|authority", key)
            else "entity-model"))
    return rows, len(found)
