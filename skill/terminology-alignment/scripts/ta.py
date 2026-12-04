#!/usr/bin/env python3
"""ta.py: the scripts for the terminology-alignment skill (method v0.2, data model v0.2).

One file, standard library only, Python 3.9 or later. Every command takes the run folder first.

  init      RUN --prefix DTG                     create the run's folders and empty CSV files
  pin       RUN --source-id ID (--repo-dir DIR --cutoff ISO-DATETIME | --file PATH)
                                                 pin a source: the commit main pointed to at the cut-off, or a hash
  extract   RUN --source-id ID --kind spec-up-t|respec|markdown|body-text --path PATH [options]
                                                 append a source's terms to data/terms.csv
  word      RUN                                  fill the word axis in data/mappings.csv
  derive    RUN                                  derive relation, deviation, answer and severity in data/mappings.csv
  compare   RUN TERM_ID TERM_ID --concept ID     compare any two terms on their characteristics
  prioritise RUN                                 apply the priority rules to data/concepts.csv
  check     RUN                                  check the files against the data model, and for unsafe content
  build     RUN [--template FILE]                build out/register.csv, out/map-data.json, out/alignment-map.html, out/skos.ttl
  recheck   RUN --source-id ID --repo-dir DIR --to REV
                                                 list the source's quotes that changed or vanished at a new version

Licence: Apache 2.0. Drafted with an AI assistant (Claude); not yet reviewed by @NickyHickman.
"""
import argparse, csv, datetime, hashlib, html, html.parser, json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SKILL = os.path.dirname(HERE)
Q = "?"
NOT_REVIEWED = "not yet reviewed"

COLUMNS = {
    "sources.csv": ["source_id", "title", "scope", "role", "community", "link", "paths", "version", "hash",
                    "date_read", "maturity", "licence", "extraction", "derived_from"],
    "terms.csv": ["term_id", "source_id", "term", "entry", "definition", "link", "normative", "req_count", "notes"],
    "concepts.csv": ["concept_id", "label", "cluster", "theme", "anchor", "kind_values", "coverage_values",
                     "condition_flags", "attribution_values", "reference", "impacts", "priority", "glossary_state",
                     "term_status", "owner", "action", "issue", "notes"],
    "characteristics.csv": ["concept_id", "term_id", "kind", "coverage", "conditions", "attribution", "evidence"],
    "mappings.csv": ["concept_id", "term_id", "word", "relation", "deviation", "differs_on", "answer", "severity",
                     "override", "override_reason", "note", "checked_by"],
}
ALLOWED = {
    ("sources.csv", "role"): {"own-scope", "other-scope", "library", "reference"},
    ("sources.csv", "extraction"): {"spec-up-t", "respec", "markdown", "body-text", "manual"},
    ("terms.csv", "entry"): {"def", "tref", "xref", "body", "field"},
    ("terms.csv", "normative"): {"yes", "no", ""},
    ("concepts.csv", "anchor"): {"no", "agreed-by-sources", "agreed-by-group", ""},
    ("concepts.csv", "glossary_state"): {"Current", "Out of date", "Missing", "Retire", ""},
    ("concepts.csv", "term_status"): {"proposed", "draft", "agreed", "deprecated", "retired", ""},
    ("mappings.csv", "word"): {"same", "variant", "different", "none", ""},
    ("mappings.csv", "override"): {"", "Exact match", "Close match", "Broader", "Narrower", "Related", "No counterpart"},
}
RELATIONS = ["Exact match", "Close match", "Broader", "Narrower", "Related", "Consistent (partial evidence)",
             "Differs (kind unknown)", "Insufficient evidence", "No counterpart"]
REQ = re.compile(r"\b(MUST NOT|MUST|REQUIRED|SHALL NOT|SHALL|SHOULD NOT|SHOULD|NOT RECOMMENDED|RECOMMENDED|MAY|OPTIONAL)\b")


# ---------------------------------------------------------------- files
def path(run, name):
    sub = "data" if name.endswith(".csv") else ""
    return os.path.join(run, sub, name)


def read(run, name):
    p = path(run, name)
    if not os.path.exists(p):
        return []
    with open(p, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def write(run, name, rows):
    cols = list(COLUMNS[name])
    for r in rows:  # keep any extra columns, after the standard ones
        for k in r:
            if k not in cols:
                cols.append(k)
    with open(path(run, name), "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        for r in rows:
            w.writerow({c: r.get(c, "") for c in cols})


def vals(s):
    """A characteristic value as a set, or None for '?' or empty."""
    s = (s or "").strip()
    if s in ("", Q):
        return None
    return {v.strip() for v in s.split(";") if v.strip()}


def today():
    return datetime.date.today().isoformat()


# ---------------------------------------------------------------- init
def cmd_init(a):
    os.makedirs(os.path.join(a.run, "data"), exist_ok=True)
    os.makedirs(os.path.join(a.run, "notes"), exist_ok=True)
    os.makedirs(os.path.join(a.run, "out"), exist_ok=True)
    for name in COLUMNS:
        if not os.path.exists(path(a.run, name)):
            write(a.run, name, [])
    notes = {
        "00-purpose.md": "# Stage 0: purpose and slice\n\n> AI-drafted, not yet reviewed.\n\n"
                         "- What the alignment is for:\n- Scopes, and which is our own:\n"
                         "- The slice (by theme, not a list of words):\n- Who will use the map:\n- Version cut-off:\n",
        "checks.md": "# Checks\n\n| Stage | Checked by | Date | Notes |\n|---|---|---|---|\n",
    }
    for n, body in notes.items():
        p = os.path.join(a.run, "notes", n)
        if not os.path.exists(p):
            open(p, "w", encoding="utf-8").write(body)
    ov = os.path.join(a.run, "map-overlay.json")
    if not os.path.exists(ov):
        json.dump({"about": {"title": "", "status": "AI draft, not yet reviewed.", "own_scope": "",
                             "headline": "", "lede": "", "findings": [], "run_prefix": a.prefix}},
                  open(ov, "w", encoding="utf-8"), indent=1)
    print(f"Created the run in {a.run}: data/ (five CSV files), notes/, out/, map-overlay.json. "
          f"Concept IDs: {a.prefix}-001, {a.prefix}-002, …")


# ---------------------------------------------------------------- pin
def git(repo_dir, *args):
    return subprocess.run(["git", "-C", repo_dir, *args], capture_output=True, text=True, check=True).stdout.strip()


def cmd_pin(a):
    rows = read(a.run, "sources.csv")
    row = next((r for r in rows if r["source_id"] == a.source_id), None)
    if row is None:
        sys.exit(f"{a.source_id} is not in sources.csv. Add its row first.")
    if a.file:
        h = hashlib.sha256(open(a.file, "rb").read()).hexdigest()
        row["hash"] = "sha256:" + h
        print(f"{a.source_id}: sha256 {h[:16]}…")
    else:
        branch = a.branch or "origin/main"
        if not a.no_fetch:
            try:
                git(a.repo_dir, "fetch", "--quiet", "origin")
            except subprocess.CalledProcessError:
                print("Could not fetch from origin; pinning from the local copy, which may be out of date.")
        tip = git(a.repo_dir, "show", "-s", "--format=%cI", branch)
        if tip < a.cutoff:
            print(f"Note: {branch} was last updated {tip}, before the cut-off. Check the local copy is current.")
        # First-parent history of the branch, by committer date: the commit the branch pointed to at the cut-off.
        sha = git(a.repo_dir, "rev-list", "-1", "--first-parent", f"--before={a.cutoff}", branch)
        if not sha:
            sys.exit("No commit on the branch before the cut-off.")
        cdate = git(a.repo_dir, "show", "-s", "--format=%cI", sha)
        adate = git(a.repo_dir, "show", "-s", "--format=%aI", sha)
        row["version"] = sha
        warn = ""
        later = git(a.repo_dir, "log", "--first-parent", "--format=%H %cI %aI", f"{sha}..{branch}")
        for line in later.splitlines():
            h, cd, ad = line.split()
            if ad <= a.cutoff < cd:
                warn += f"\n  Note: {h[:7]} was written before the cut-off ({ad}) but reached {branch} after it ({cd}). It is excluded."
        print(f"{a.source_id}: {sha[:7]} (committed {cdate}, authored {adate}){warn}")
    row["date_read"] = today()
    write(a.run, "sources.csv", rows)


# ---------------------------------------------------------------- extract
def plain(text):
    """Spec-Up-T and Markdown markup shown as its text. Nothing else is changed."""
    text = re.sub(r"\[\[(?:ref|xref|tref|iref):\s*(?:[^,\]]+,\s*)?([^\]]+?)\]\]", lambda m: m.group(1).split(",")[0].strip(), text)
    text = re.sub(r"\[([^\]]+)\]\(([^()]*@)\)", r"\1", text)
    text = re.sub(r"\[([^\]]+)\]\((?:[^()]|\([^)]*\))*\)", r"\1", text)
    text = re.sub(r"<[^>]+>", "", text)
    return re.sub(r"\s+", " ", text).strip()


def slug(s):
    return re.sub(r"[\s_]+", "-", re.sub(r"[^\w\s-]", "", s.lower()).strip())


def link_for(a, rel, line=None):
    if not a.link_base:
        return ""
    return a.link_base.rstrip("/") + "/" + rel.replace(os.sep, "/") + (f"#L{line}" if line else "")


def wanted(a, *names):
    if not a.words:
        return True
    ws = {slug(w) for w in a.words.split(",")}
    return any(slug(n) in ws for n in names if n)


def files(root, exts):
    if os.path.isfile(root):
        yield root
        return
    for d, _, fs in os.walk(root):
        for f in sorted(fs):
            if f.lower().endswith(exts):
                yield os.path.join(d, f)


def extract_spec_up_t(a):
    out = []
    for f in files(a.path, (".md",)):
        text = open(f, encoding="utf-8").read()
        lines = text.splitlines()
        for i, line in enumerate(lines):
            m = re.match(r"\s*\[\[(def|tref|xref):\s*([^\]]+)\]\]", line)
            if not m:
                continue
            entry, names = m.group(1), [n.strip() for n in m.group(2).split(",")]
            term = names[0] if entry == "def" else names[-1]
            if not wanted(a, *names):
                continue
            body = []
            for nxt in lines[i + 1:]:
                if re.match(r"\s*\[\[(def|tref|xref):", nxt):
                    break
                if nxt.strip().startswith("~"):
                    body.append(nxt.strip()[1:].strip())
                elif body and nxt.strip():
                    body.append(nxt.strip())
            out.append(dict(term=term, entry=entry, definition=plain(" ".join(body[:1])) if body else "",
                            link=link_for(a, os.path.relpath(f, a.root), i + 1),
                            notes=("aliases: " + ", ".join(names[1:])) if entry == "def" and len(names) > 1 else
                                  (f"imported from {names[0]}" if entry != "def" else "")))
    return out


class _Dfn(html.parser.HTMLParser):
    """Collects ReSpec <dfn> terms with the text of the <dd> or <p> that holds or follows them."""
    BLOCK = {"p", "dd", "dt", "li", "td", "section", "div"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack, self.dfns, self.cur, self.blocks, self.pending = [], [], None, [], []

    def handle_starttag(self, tag, attrs):
        if tag in self.BLOCK:
            self.blocks.append([tag, "", []])
        if tag == "dfn":
            self.cur = {"term": "", "id": dict(attrs).get("id", ""), "line": self.getpos()[0]}

    def handle_endtag(self, tag):
        if tag == "dfn" and self.cur is not None:
            if self.blocks:
                self.blocks[-1][2].append(self.cur)
            self.dfns.append(self.cur)
            self.cur = None
        if tag in self.BLOCK and self.blocks:
            t, txt, ds = self.blocks.pop()
            txt = re.sub(r"\s+", " ", txt).strip()
            if t == "dt":
                self.pending = ds          # definition follows in the <dd>
            elif t == "dd" and self.pending:
                for d in self.pending:
                    d["definition"] = txt
                self.pending = []
            for d in ds:
                d.setdefault("definition", txt if t != "dt" else "")
            if self.blocks:
                self.blocks[-1][1] += " " + txt

    def handle_data(self, data):
        if self.cur is not None:
            self.cur["term"] += data
        if self.blocks:
            self.blocks[-1][1] += data


def extract_respec(a):
    out = []
    for f in files(a.path, (".html", ".htm")):
        p = _Dfn()
        p.feed(open(f, encoding="utf-8").read())
        for d in p.dfns:
            term = re.sub(r"\s+", " ", d["term"]).strip()
            if not term or not wanted(a, term):
                continue
            link = (a.link_base.split("#")[0] + "#" + d["id"]) if a.link_base and d["id"] else link_for(a, os.path.relpath(f, a.root), d["line"])
            out.append(dict(term=term, entry="def", definition=d.get("definition", ""), link=link, notes=""))
    return out


def extract_markdown(a):
    """Glossary pages: front matter 'term' and 'glossaryText', or the first heading and the first paragraph after it."""
    out = []
    for f in files(a.path, (".md", ".mdx")):
        text = open(f, encoding="utf-8").read()
        fm = re.match(r"---\n(.*?)\n---\n", text, re.S)
        term = definition = ""
        line = 1
        if fm:
            meta = dict(re.findall(r'^(\w+):\s*"?(.*?)"?\s*$', fm.group(1), re.M))
            term, definition = meta.get("term", ""), meta.get("glossaryText", "")
        if not term or not definition:
            lines = text.splitlines()
            for i, l in enumerate(lines):
                if l.startswith("# "):
                    term = term or l[2:].strip()
                    para = []
                    for nxt in lines[i + 1:]:
                        if nxt.strip() == "" and para:
                            break
                        if nxt.strip() and not nxt.startswith("#"):
                            para.append(nxt.strip())
                    definition = definition or " ".join(para)
                    line = i + 1
                    break
        if term and wanted(a, term):
            out.append(dict(term=term, entry="def", definition=plain(definition),
                            link=link_for(a, os.path.relpath(f, a.root), line), notes=""))
    return out


def extract_body_text(a):
    """Quoting order (method, stage 2): a defining sentence, then a requirement sentence, then the first use.
    At most two quotes per word per source. A person checks every one."""
    if not a.words:
        sys.exit("body-text needs --words.")
    found = {w: [] for w in a.words.split(",")}
    for f in files(a.path, (".md", ".html", ".txt", ".yaml", ".yml")):
        text = open(f, encoding="utf-8", errors="replace").read()
        normative = not re.search(r"this (section|document) is (non-normative|informative)", text, re.I)
        for i, line in enumerate(text.splitlines(), 1):
            for sent in re.split(r"(?<=[.!?])\s+", line):
                for w in found:
                    if re.search(r"\b" + re.escape(w) + r"\w*\b", sent, re.I):
                        rank = 0 if re.search(r"\b" + re.escape(w) + r"\w*\b[^.]{0,40}\b(is|are|means|refers to)\b", sent, re.I) else 1 if REQ.search(sent) else 2
                        found[w].append((rank, f, i, plain(sent), normative))
    out = []
    for w, hits in found.items():
        reqs = sum(1 for h in hits if h[0] == 1 and h[4])
        for rank, f, i, sent, normative in sorted(hits, key=lambda h: (h[0], h[1], h[2]))[:2]:
            out.append(dict(term=w, entry="body", definition=sent, link=link_for(a, os.path.relpath(f, a.root), i),
                            normative="yes" if normative else "no", req_count=str(reqs),
                            notes=["defining sentence", "requirement sentence", "first use"][rank] + "; check it is fair"))
    return out


def cmd_extract(a):
    a.root = a.root or (a.path if os.path.isdir(a.path) else os.path.dirname(a.path))
    fn = {"spec-up-t": extract_spec_up_t, "respec": extract_respec, "markdown": extract_markdown,
          "body-text": extract_body_text}[a.kind]
    new = fn(a)
    rows = read(a.run, "terms.csv")
    have = {r["term_id"] for r in rows}
    added = 0
    for n in new:
        base = f"{a.source_id}:{slug(n['term'])}"
        tid, k = base, 2
        while tid in have:
            tid, k = f"{base}-{k}", k + 1
        have.add(tid)
        rows.append({"term_id": tid, "source_id": a.source_id, "notes": "", "normative": "", "req_count": "", **n})
        added += 1
    write(a.run, "terms.csv", rows)
    print(f"{a.source_id}: {added} terms added from {a.kind}. Check the quotes against the source before moving on.")


# ---------------------------------------------------------------- word axis
def word_axis(term, ref):
    a, b = slug(term), slug(ref)
    if not a or not b:
        return "none"
    if a == b or a.rstrip("s") == b.rstrip("s"):
        return "same"
    ini = lambda s: "".join(p[0] for p in s.split("-") if p)
    if a in b.split("-") or b in a.split("-") or a == ini(b) or b == ini(a):
        return "variant"
    stems = lambda s: {p[:6] for p in s.split("-") if len(p) >= 5}
    if stems(a) & stems(b):
        return "variant"
    return "different"


def cmd_word(a):
    terms = {t["term_id"]: t for t in read(a.run, "terms.csv")}
    concepts = {c["concept_id"]: c for c in read(a.run, "concepts.csv")}
    maps = read(a.run, "mappings.csv")
    for m in maps:
        c = concepts.get(m["concept_id"], {})
        ref = terms.get(c.get("reference", ""), {}).get("term") or c.get("label", "").split(":")[0]
        t = terms.get(m["term_id"], {}).get("term", "")
        m["word"] = word_axis(t, ref) if t else "none"
    write(a.run, "mappings.csv", maps)
    print(f"Word axis filled for {len(maps)} mappings (against each concept's reference term). Check the variants.")


# ---------------------------------------------------------------- derive
def contradict(a, b):
    ga = {f.split(":")[0]: f for f in a if ":" in f}
    gb = {f.split(":")[0]: f for f in b if ":" in f}
    return sorted(g for g in ga if g in gb and ga[g] != gb[g])


def compare(x, y):
    """x compared with y (dicts with kind, coverage, conditions, attribution). As data-model.md."""
    kx, ky = vals(x.get("kind")), vals(y.get("kind"))
    cx, cy = vals(x.get("coverage")), vals(y.get("coverage"))
    fx, fy = vals(x.get("conditions")), vals(y.get("conditions"))
    ax, ay = vals(x.get("attribution")), vals(y.get("attribution"))
    differs, known, direction = [], 0, None
    if kx and ky:
        known += 1
        if kx != ky:
            differs.append("kind")
    if cx and cy:
        known += 1
        if cx != cy:
            differs.append("coverage")
            direction = "Narrower" if cx < cy else "Broader" if cx > cy else "Related"
    if fx and fy:
        known += 1
        c = contradict(fx, fy)
        if c:
            differs.append("conditions(" + ",".join(c) + ")")
    if ax and ay:
        known += 1
        if ax != ay:
            differs.append("attribution")
    if "kind" in differs:
        rel = "Related"
    elif not kx or not ky:
        rel = "Differs (kind unknown)" if differs else "Insufficient evidence"
    elif direction:
        rel = direction
    elif differs:
        rel = "Close match"
    else:
        rel = "Exact match" if known >= 3 else "Consistent (partial evidence)"
    return rel, differs, known


def answer(word, rel):
    if rel == "No counterpart":
        return "unique"
    if rel == "Insufficient evidence":
        return "unknown"
    same_word = word in ("same", "variant")
    if rel in ("Exact match", "Close match", "Consistent (partial evidence)"):
        return "agreed" if same_word else "synonym"
    if rel == "Differs (kind unknown)":
        return "false-friend" if same_word else "unknown"
    return "false-friend" if same_word else "unrelated"


def severity(differs, rel):
    if rel == "Related" or "kind" in differs or len(differs) >= 3:
        return "high"
    if "coverage" in differs or rel in ("Broader", "Narrower"):
        return "medium"
    return "low"


def evidence(ch):
    return sum(1 for k in ("kind", "coverage", "conditions", "attribution") if vals(ch.get(k)))


def cmd_derive(a):
    concepts = {c["concept_id"]: c for c in read(a.run, "concepts.csv")}
    chars_rows = read(a.run, "characteristics.csv")
    for ch in chars_rows:
        ch["evidence"] = str(evidence(ch))
    write(a.run, "characteristics.csv", chars_rows)
    chars = {(r["concept_id"], r["term_id"]): r for r in chars_rows}
    maps, open_refs = read(a.run, "mappings.csv"), set()
    for m in maps:
        cid = m["concept_id"]
        ref = concepts.get(cid, {}).get("reference", "")
        if not m["term_id"].split(":", 1)[-1]:
            rel, differs = "No counterpart", []
        elif m["term_id"] == ref:
            rel, differs = "Exact match", []
        elif ref in ("", "open") or (cid, ref) not in chars:
            open_refs.add(cid)
            continue
        else:
            rel, differs, _ = compare(chars.get((cid, m["term_id"]), {}), chars[(cid, ref)])
        m["relation"], m["deviation"], m["differs_on"] = rel, str(len(differs)), ";".join(differs)
        eff = m.get("override") or rel
        m["answer"] = answer(m.get("word", ""), eff)
        m["severity"] = severity(differs, eff) if m["answer"] == "false-friend" else ""
        m["checked_by"] = m.get("checked_by") or NOT_REVIEWED
    write(a.run, "mappings.csv", maps)
    print(f"Derived {len(maps) - sum(1 for m in maps if m['concept_id'] in open_refs)} mappings.")
    if open_refs:
        print("Not derived, because the reference meaning is open or has no characteristics: " + ", ".join(sorted(open_refs))
              + ". Use 'compare' for pairs, or set a reference (stage 5).")


def cmd_compare(a):
    chars = {(r["concept_id"], r["term_id"]): r for r in read(a.run, "characteristics.csv")}
    terms = {t["term_id"]: t for t in read(a.run, "terms.csv")}
    x, y = chars.get((a.concept, a.a)), chars.get((a.concept, a.b))
    if not x or not y:
        sys.exit("Both terms need a row in characteristics.csv for that concept.")
    rel, differs, known = compare(x, y)
    w = word_axis(terms.get(a.a, {}).get("term", ""), terms.get(a.b, {}).get("term", ""))
    ans = answer(w, rel)
    print(f"{a.a} compared with {a.b}: {rel}; differs on: {', '.join(differs) or 'nothing'}; "
          f"evidence {known}/4; word {w}; answer {ans}" + (f" ({severity(differs, rel)})" if ans == "false-friend" else ""))


# ---------------------------------------------------------------- prioritise
def cmd_prioritise(a):
    """Method stage 2 defaults: P1 = a high or medium false friend, scoring 2 on an impact, in a requirement sentence
    (or marked 'interface' in impacts); P2 = any other 2, or a low false friend; P3 = the rest. 'raised' is kept."""
    concepts, maps = read(a.run, "concepts.csv"), read(a.run, "mappings.csv")
    terms = {t["term_id"]: t for t in read(a.run, "terms.csv")}
    harm = []
    for c in concepts:
        imp = dict(re.findall(r"(I\d+)=(\d)", c.get("impacts", "")))
        twos = [k for k, v in imp.items() if v == "2"]
        ff = [m for m in maps if m["concept_id"] == c["concept_id"] and m.get("answer") == "false-friend"]
        sev = {m.get("severity") for m in ff}
        in_req = any(int(terms.get(m["term_id"], {}).get("req_count") or 0) > 0 for m in maps if m["concept_id"] == c["concept_id"])
        interface = "interface" in c.get("impacts", "")
        if twos and sev & {"high", "medium"} and (in_req or interface):
            p = "P1"
        elif twos or "low" in sev:
            p = "P2"
        else:
            p = "P3"
        c["priority"] = p + (" raised" if "raised" in c.get("priority", "") else "")
        if p != "P1" and imp.get("I3") == "2":
            harm.append(c["label"])
    write(a.run, "concepts.csv", concepts)
    counts = {p: sum(1 for c in concepts if c["priority"].startswith(p)) for p in ("P1", "P2", "P3")}
    print(f"Priorities: {counts}.")
    if harm:
        print("Possible harm, low score (the group may raise these): " + "; ".join(harm))


# ---------------------------------------------------------------- check
UNSAFE = [(re.compile(r"(/home/|/Users/|[A-Z]:\\\\|/mnt/[a-z]/)"), "a local path"),
          (re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+"), "an email address")]


def cmd_check(a):
    problems = []
    data = {n: read(a.run, n) for n in COLUMNS}
    for n, rows in data.items():
        if not os.path.exists(path(a.run, n)):
            problems.append(f"{n} is missing")
            continue
        with open(path(a.run, n), encoding="utf-8") as f:
            header = next(csv.reader(f), [])
        missing = [c for c in COLUMNS[n] if c not in header]
        if missing:
            problems.append(f"{n}: missing columns {missing}")
        if header[:len(COLUMNS[n])] != [c for c in header if c in COLUMNS[n]][:len(COLUMNS[n])]:
            problems.append(f"{n}: extra columns should come after the standard ones")
        for i, r in enumerate(rows, 2):
            for (fn, col), ok in ALLOWED.items():
                if fn == n and r.get(col, "") not in ok:
                    problems.append(f"{n} line {i}: {col} '{r.get(col)}' is not one of {sorted(v for v in ok if v)}")
            for col, v in r.items():
                for pat, what in UNSAFE:
                    if v and pat.search(v) and not (what == "an email address" and col in ("definition",)):
                        problems.append(f"{n} line {i}: {col} contains {what}")
    ids = lambda n, k: [r[k] for r in data[n]]
    for n, k in (("sources.csv", "source_id"), ("terms.csv", "term_id"), ("concepts.csv", "concept_id")):
        dup = {x for x in ids(n, k) if ids(n, k).count(x) > 1}
        if dup:
            problems.append(f"{n}: duplicate {k} {sorted(dup)}")
    src, trm, con = set(ids("sources.csv", "source_id")), set(ids("terms.csv", "term_id")), set(ids("concepts.csv", "concept_id"))
    for t in data["terms.csv"]:
        if t["source_id"] not in src:
            problems.append(f"terms.csv: {t['term_id']} names unknown source {t['source_id']}")
    terms = {t["term_id"]: t for t in data["terms.csv"]}
    for n in ("characteristics.csv", "mappings.csv"):
        for r in data[n]:
            if r["concept_id"] not in con:
                problems.append(f"{n}: unknown concept {r['concept_id']}")
            if r["term_id"].split(":", 1)[-1] and r["term_id"] not in trm:
                problems.append(f"{n}: unknown term {r['term_id']}")
    imported = []
    for ch in data["characteristics.csv"]:
        t = terms.get(ch["term_id"], {})
        if not t.get("definition", "").strip() and evidence(ch):
            if t.get("entry") == "tref":
                imported.append(ch["term_id"])   # may carry the imported term's characteristics, if the notes say so
            else:
                problems.append(f"characteristics.csv: {ch['term_id']} has characteristics but no quote. Use '?' for all four")
    for c in data["concepts.csv"]:
        if c["reference"] not in ("", "open") and c["reference"] not in trm:
            problems.append(f"concepts.csv: {c['concept_id']} reference {c['reference']} is not a term")
        if c.get("owner") and re.match(r"^@", c["owner"]):
            problems.append(f"concepts.csv: {c['concept_id']} owner should be a group, not a person")
    for m in data["mappings.csv"]:
        if m.get("override") and not m.get("override_reason"):
            problems.append(f"mappings.csv: {m['concept_id']} {m['term_id']} has an override with no reason")
    thin = [f"{c['concept_id']} {c['term_id']}" for c in data["characteristics.csv"] if evidence(c) <= 1]
    unreviewed = sum(1 for m in data["mappings.csv"] if m.get("checked_by", NOT_REVIEWED) in ("", NOT_REVIEWED))
    print("\n".join(problems) if problems else "No problems found against the data model.")
    print(f"For the person to look at: {len(thin)} terms with evidence 0 or 1; {unreviewed} mappings not yet reviewed.")
    if imported:
        print("  Imported terms (tref) with characteristics but no text of their own. Check each carries the imported "
              "term's characteristics and says so in notes: " + "; ".join(imported))
    if thin:
        print("  Thin evidence: " + "; ".join(thin[:20]) + (" …" if len(thin) > 20 else ""))
    sys.exit(1 if problems else 0)


# ---------------------------------------------------------------- build
def cmd_build(a):
    src, terms = read(a.run, "sources.csv"), {t["term_id"]: t for t in read(a.run, "terms.csv")}
    concepts, maps = read(a.run, "concepts.csv"), read(a.run, "mappings.csv")
    chars = {(r["concept_id"], r["term_id"]): r for r in read(a.run, "characteristics.csv")}
    ovp = os.path.join(a.run, "map-overlay.json")
    ov = json.load(open(ovp, encoding="utf-8")) if os.path.exists(ovp) else {}
    about = {"title": "Terminology alignment map", "status": "AI draft, not yet reviewed.", "date": today()}
    about.update({k: v for k, v in ov.get("about", {}).items() if v not in ("", [], None)})
    short = ov.get("source_short", {})
    data = {"about": about, "sources": [], "concepts": []}
    for s in src:
        r = {k: s.get(k, "") for k in ("source_id", "title", "scope", "role", "community", "link", "version", "maturity")}
        if s["source_id"] in short:
            r["short"] = short[s["source_id"]]
        data["sources"].append(r)
    for c in concepts:
        rows = []
        for m in (m for m in maps if m["concept_id"] == c["concept_id"]):
            t = terms.get(m["term_id"], {})
            r = {"term_id": m["term_id"], "source_id": m["term_id"].split(":")[0], "term": t.get("term", ""),
                 "quote": t.get("definition", ""), "link": t.get("link", ""), "entry": t.get("entry", ""),
                 "note": m.get("note", ""), "checked_by": m.get("checked_by") or NOT_REVIEWED}
            ch = chars.get((c["concept_id"], m["term_id"]))
            if ch:
                r["characteristics"] = {k: ch.get(k) or Q for k in ("kind", "coverage", "conditions", "attribution")}
            if m.get("relation"):
                ev = ch.get("evidence") if ch else "0"
                r["two_axis"] = {"word": m.get("word") or "none", "relation": m["relation"], "deviation": m.get("deviation", ""),
                                 "differs_on": m.get("differs_on", ""), "evidence": f"{ev}/4", "answer": m.get("answer") or "unknown"}
                for k in ("severity", "override", "override_reason"):
                    if m.get(k):
                        r["two_axis"][k] = m[k]
            rows.append(r)
        concept = {k: c.get(k, "") for k in ("concept_id", "label", "theme", "cluster", "priority", "impacts", "owner", "action", "reference")}
        concept["mappings"] = rows
        if c["concept_id"] in ov.get("provisional_reference", {}):
            concept["provisional_reference"] = ov["provisional_reference"][c["concept_id"]]
        data["concepts"].append(concept)
    out = os.path.join(a.run, "out")
    os.makedirs(out, exist_ok=True)
    json.dump(data, open(os.path.join(out, "map-data.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

    # register.csv: one row per concept, one column per source
    sids = [s["source_id"] for s in src]
    with open(os.path.join(out, "register.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["concept_id", "label", "priority", "owner"] + sids)
        for c in data["concepts"]:
            cells = {}
            for m in c["mappings"]:
                ta = m.get("two_axis", {})
                txt = f"{m['term']}: \"{m['quote']}\"" + (f" [{ta.get('override') or ta.get('relation')}; {ta.get('answer')}]" if ta else "")
                cells.setdefault(m["source_id"], []).append(txt)
            w.writerow([c["concept_id"], c["label"], c["priority"], c["owner"]] + [" | ".join(cells.get(s, [])) for s in sids])

    # skos.ttl
    skos = {"Exact match": "skos:exactMatch", "Close match": "skos:closeMatch", "Broader": "skos:broadMatch",
            "Narrower": "skos:narrowMatch", "Related": "skos:relatedMatch"}
    ns = ov.get("namespace", "https://example.org/terminology-alignment/")
    esc = lambda s: s.replace("\\", "\\\\").replace('"', '\\"').replace("\n", " ")
    iri = lambda s: re.sub(r"[^A-Za-z0-9._~-]", lambda m: "%%%02X" % ord(m.group()), s)
    ttl = ["@prefix skos: <http://www.w3.org/2004/02/skos/core#> .", f"@prefix c: <{ns}concept/> .",
           f"@prefix t: <{ns}term/> .", f"@prefix ta: <{ns}vocab#> .", ""]
    for c in data["concepts"]:
        ttl.append(f'c:{iri(c["concept_id"])} a skos:Concept ; skos:prefLabel "{esc(c["label"])}" .')
        for m in c["mappings"]:
            tid = "t:" + iri(m["term_id"])
            ttl.append(f'{tid} a skos:Concept ; skos:prefLabel "{esc(m["term"] or "(none)")}" ; skos:definition "{esc(m["quote"])}" .')
            ta = m.get("two_axis")
            if ta:
                rel = ta.get("override") or ta["relation"]
                if rel in skos:
                    ttl.append(f'{tid} {skos[rel]} c:{iri(c["concept_id"])} .')
                ttl.append(f'{tid} ta:relation "{esc(rel)}" ; ta:answer "{ta["answer"]}" ; ta:deviation "{ta["deviation"]}" .')
    open(os.path.join(out, "skos.ttl"), "w", encoding="utf-8").write("\n".join(ttl) + "\n")

    # alignment-map.html: the template with this run's data in it
    tpl = a.template or os.path.join(SKILL, "assets", "alignment-map.html")
    page = open(tpl, encoding="utf-8").read()
    blob = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    page, n = re.subn(r'(<script type="application/json" id="map-data">).*?(</script>)',
                      lambda m: m.group(1) + blob + m.group(2), page, count=1, flags=re.S)
    if n != 1:
        sys.exit("The template has no <script type=\"application/json\" id=\"map-data\"> element.")
    title = html.escape(about.get("title") or "Terminology alignment map")
    page = re.sub(r"<title>.*?</title>", f"<title>{title}</title>", page, count=1, flags=re.S)
    open(os.path.join(out, "alignment-map.html"), "w", encoding="utf-8").write(page)
    n2 = sum(1 for c in data["concepts"] for m in c["mappings"] if "two_axis" in m)
    print(f"Built out/map-data.json, out/register.csv, out/skos.ttl and out/alignment-map.html: "
          f"{len(data['concepts'])} concepts, {sum(len(c['mappings']) for c in data['concepts'])} mappings, {n2} derived. "
          "Open the map and read the top as a newcomer would.")


# ---------------------------------------------------------------- recheck
def cmd_recheck(a):
    terms = [t for t in read(a.run, "terms.csv") if t["source_id"] == a.source_id]
    src = next((s for s in read(a.run, "sources.csv") if s["source_id"] == a.source_id), None)
    if not src or not src.get("version"):
        sys.exit("The source needs a pinned version in sources.csv.")
    changed = 0
    for t in terms:
        m = re.search(r"/blob/[^/]+/(.+?)(?:#L\d+)?$", t.get("link", "")) or re.search(r"^[^#]*?/([^/#]+\.\w+)", t.get("link", ""))
        rel = m.group(1) if m else ""
        try:
            new = plain(git(a.repo_dir, "show", f"{a.to}:{rel}")) if rel else ""
        except subprocess.CalledProcessError:
            new = ""
        quote = re.sub(r"\s+", " ", t["definition"]).strip()
        if not quote:
            continue
        if not new:
            print(f"GONE?    {t['term_id']}: {rel or '(no file in link)'} not found at {a.to}")
            changed += 1
        elif quote[:120] not in new:
            print(f"CHANGED  {t['term_id']}: the quote is no longer in {rel} at {a.to}\n  old: {quote[:200]}")
            changed += 1
    print(f"{changed} of {len(terms)} quotes changed or not found between {src['version'][:7]} and {a.to}. "
          "Update the quotes and characteristics, pin the new version, derive and build again.")


# ---------------------------------------------------------------- main
def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("init"); s.add_argument("run"); s.add_argument("--prefix", required=True)
    s = sub.add_parser("pin"); s.add_argument("run"); s.add_argument("--source-id", required=True)
    s.add_argument("--repo-dir"); s.add_argument("--cutoff"); s.add_argument("--branch"); s.add_argument("--file")
    s.add_argument("--no-fetch", action="store_true", help="do not fetch from origin first")
    s = sub.add_parser("extract"); s.add_argument("run"); s.add_argument("--source-id", required=True)
    s.add_argument("--kind", required=True, choices=["spec-up-t", "respec", "markdown", "body-text"])
    s.add_argument("--path", required=True, help="a file or folder")
    s.add_argument("--root", help="the repository root, for links (default: --path)")
    s.add_argument("--link-base", help="e.g. https://github.com/<owner>/<repo>/blob/<commit>, or a ReSpec page URL")
    s.add_argument("--words", help="comma-separated terms in the slice (needed for body-text)")
    for name in ("word", "derive", "prioritise", "check"):
        s = sub.add_parser(name); s.add_argument("run")
    s = sub.add_parser("compare"); s.add_argument("run"); s.add_argument("a"); s.add_argument("b"); s.add_argument("--concept", required=True)
    s = sub.add_parser("build"); s.add_argument("run"); s.add_argument("--template")
    s = sub.add_parser("recheck"); s.add_argument("run"); s.add_argument("--source-id", required=True)
    s.add_argument("--repo-dir", required=True); s.add_argument("--to", required=True)
    a = p.parse_args(argv)
    if a.cmd == "pin" and not (a.file or (a.repo_dir and a.cutoff)):
        p.error("pin needs --file, or --repo-dir and --cutoff")
    globals()["cmd_" + a.cmd](a)


if __name__ == "__main__":
    main()
