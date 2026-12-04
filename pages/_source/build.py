import json, html, os, sys
from stages import STAGES, MAINTAIN, RULES, full_prompt

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = sys.argv[1]   # a map-data.json file, made by examples/<run>/scripts/build_map_data.py
OUT = sys.argv[2]
os.makedirs(OUT, exist_ok=True)
e = html.escape
rd = lambda n: open(os.path.join(HERE, n), encoding="utf-8").read()
CSS = rd("shared.css")

MODEL = "Claude Fable 5.2 (Anthropic)"
def nav(cur):
    items = [("method.html", "The method at a glance"), ("alignment-map.html", "Alignment map"), ("use.html", "How to use it")]
    links = "".join(f'<a href="{h}"{" aria-current=\"page\"" if h == cur else ""}>{t}</a>' for h, t in items)
    return (f'<nav class="top" aria-label="Pages"><span class="name">Terminology alignment</span>{links}'
            '<a href="https://github.com/NickyHickman/terminology-alignment">Repository</a></nav>')
FOOTER = (f'<footer><p><b>AI transparency.</b> This page was drafted by an AI system, {MODEL}, acting as author of the draft, '
          'from the method documents and the test-run data. @NickyHickman is the editor and the author of record. '
          'Stated in line with Regulation (EU) 2024/1689 (the EU AI Act), Article 50.</p>'
          '<p>Informative only. Nothing here is agreed by any working group. Documents and data: CC BY 4.0, as in the repository. '
          'Quotes from sources stay under their own licences.</p></footer>')

def page(tpl, cur, **kw):
    s = rd(tpl).replace("{{CSS}}", CSS).replace("{{NAV}}", nav(cur)).replace("{{FOOTER}}", FOOTER)
    for k, v in kw.items():
        s = s.replace("{{" + k + "}}", v)
    assert "{{" not in s.split("<script")[0], "unfilled slot in " + tpl
    return s

# ---------- data ----------
D = json.load(open(SRC, encoding="utf-8"))
data_txt = json.dumps(D, ensure_ascii=False, separators=(",", ":"))

def quote(cid, tid):
    for c in D["concepts"]:
        if c["concept_id"] == cid:
            for m in c["mappings"]:
                if m["term_id"] == tid: return e(m["quote"])
    raise KeyError(tid)

# ---------- method.html ----------
WHO = {"P": ("k-ma", "People"), "A": ("k-de", "AI assistant"), "S": ("k-in", "Script")}
def stage_li(s):
    who = "".join(f'<span class="pill {WHO[k][0]}">{WHO[k][1]}: {e(t)}</span>' for k, t in s["who"])
    return (f'<li><div class="in"><span class="num" aria-hidden="true">{s["n"]}</span><h4><span class="vh">Stage {s["n"]}: </span>{e(s["name"])}</h4>'
            f'<p>{e(s["line"])}</p><div class="who">{who}</div></div><div class="gate">Then: a named person checks</div></li>')
open(os.path.join(OUT, "method.html"), "w", encoding="utf-8").write(page("method.tpl.html", "method.html",
    STAGES="\n".join(stage_li(s) for s in STAGES),
    Q_VDC=quote("TA-012", "dtg-cred-spec:verifiable-delegation-credential"),
    Q_VTI=quote("TA-012", "dtg-vti-spec:delegate"),
    Q_KERI=quote("TA-012", "keri-spec:delegated-identifier")))

# ---------- alignment-map.html ----------
open(os.path.join(OUT, "alignment-map.html"), "w", encoding="utf-8").write(
    page("map.tpl.html", "alignment-map.html", DATA=data_txt.replace("</", "<\\/")))

# ---------- use.html ----------
CSVS = [
 ("sources.csv", "The term library: one row per source", "source_id,title,scope,role,community,link,paths,version,hash,date_read,maturity,licence,extraction,derived_from"),
 ("terms.csv", "The term library: one row per term in a source", "term_id,source_id,term,entry,definition,link,normative,req_count,notes"),
 ("concepts.csv", "Your run: one row per concept", "concept_id,label,cluster,theme,anchor,kind_values,coverage_values,condition_flags,attribution_values,reference,impacts,priority,glossary_state,term_status,owner,action,issue,notes"),
 ("characteristics.csv", "Your run: one row per term, as read for a concept", "concept_id,term_id,kind,coverage,conditions,attribution,evidence"),
 ("mappings.csv", "Your run: one row per link from a term to a concept", "concept_id,term_id,word,relation,deviation,differs_on,answer,severity,override,override_reason,note,checked_by"),
]
csvs = "".join(f'<div class="card"><h4>{f}</h4><p class="small">{e(d)}</p><p><button type="button" class="dl" data-file="{f}" data-cols="{cols}">Save an empty {f}</button></p><code>{cols}</code></div>' for f, d, cols in CSVS)
def checklist(s):
    items = "".join(f'<li><label><input type="checkbox"> <span>{e(c)}</span></label></li>' for c in s["check"])
    return (f'<details class="stage"><summary>Stage {s["n"]}: {e(s["name"])} <span class="l">{e(s["line"])}</span></summary>'
            f'<div class="in"><ul class="chk">{items}</ul><p class="small" style="margin:8px 0 0"><b>The person checking looks for:</b> {e(s["human"])}</p></div></details>')
def prompt_block(pid, title, line, s):
    return (f'<details class="stage"><summary>{e(title)} <span class="l">{e(line)}</span></summary><div class="in">'
            f'<div class="io"><div><b>Paste in</b>{e(s["paste"])}</div><div><b>You get back</b>{e(s["back"])}</div><div class="h"><b>A person must check</b>{e(s["human"])}</div></div>'
            f'<div class="copyrow"><button type="button" class="copy" data-copy="{pid}" data-name="{e(title)}">Copy the prompt<span class="vh"> for {e(title)}</span></button></div>'
            f'<pre id="{pid}" tabindex="0" aria-label="Prompt text: {e(title)}">{e(full_prompt(s))}</pre></div></details>')
prompts = "".join(prompt_block(f"p{s['n']}", f"Stage {s['n']}: {s['name']}", s["line"], s) for s in STAGES)
prompts += '<h3 style="margin-top:20px">After the baseline</h3>' + "".join(prompt_block("p-" + m["key"], m["name"], "", m) for m in MAINTAIN)
open(os.path.join(OUT, "use.html"), "w", encoding="utf-8").write(page("use.tpl.html", "use.html",
    CSVS=csvs, CHECKLISTS="".join(checklist(s) for s in STAGES), PROMPTS=prompts, RULES=e(RULES)))

# ---------- generic-prompts.md ----------
md = ["# Terminology alignment: generic prompt pack", "",
 "> **Version:** Draft v0.1, not yet reviewed by [@NickyHickman](https://github.com/NickyHickman)",
 "> **Created:** 2026-12-04",
 "> **Editor:** [@NickyHickman](https://github.com/NickyHickman)",
 "> **Goes with:** [method.md](method.md) v0.2 and [data-model.md](data-model.md) v0.2",
 f"> **AI assistance:** Drafted by an AI system, {MODEL}, as author of the draft; @NickyHickman is the author of record. Not yet tested by a second group.", "",
 "One prompt for each stage of the method, for use with any AI chat assistant. No prompt depends on a particular tool.", "",
 "## How to use the pack", "",
 "1. Copy the stage's prompt into your assistant. Paste your material where it says `[PASTE]`, and fill in anything else in `[CAPITALS]`.",
 "2. Save what comes back as rows in the CSV files described in [data-model.md](data-model.md).",
 "3. A named person checks the output against the list under \"A person must check\", and records who checked and when.",
 "4. Only then go on to the next stage. The checked output is the next stage's input.", "",
 "Start a new conversation for each stage if your material is long. The prompts do not rely on the assistant remembering earlier stages.", "",
 "An assistant speeds up the reading and comparing. Its output can contain errors, such as a reworded quote, or a meaning that the source does not state. The check after each stage is there to find them.", "",
 "## The rules every prompt carries", "",
 "Each prompt below ends with these rules, so that each one works on its own.", "", "```text", RULES, "```", ""]
def md_block(title, s):
    return [f"## {title}", "", f"- **Paste in:** {s['paste']}", f"- **You get back:** {s['back']}", f"- **A person must check:** {s['human']}", "",
            "```text", full_prompt(s), "```", ""]
for s in STAGES: md += md_block(f"Stage {s['n']}: {s['name']}", s)
md += ["---", "", "# After the baseline", ""]
for m in MAINTAIN: md += md_block(m["name"], m)
open(os.path.join(OUT, "generic-prompts.md"), "w", encoding="utf-8").write("\n".join(md))
print("built", sorted(os.listdir(OUT)))
