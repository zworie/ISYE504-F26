#!/usr/bin/env python3
"""Build the ISYE 504 course website.

Converts every Markdown file in the course folders into a styled HTML page beside it,
and generates the hub pages (index, weeks, homework, resources, project) from the
tables below. Re-run after adding or editing material:

    pip install pypandoc_binary   # once; provides pandoc
    python3 tools/build.py

The script refuses to build if a file that looks like a solution, key or exam is
present in the repository (see FORBIDDEN).
"""

import html
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPO = "zworie/ISYE504-F26"
BRANCH = "main"
REPO_URL = f"https://github.com/{REPO}"
COLAB_URL = f"https://colab.research.google.com/github/{REPO}/blob/{BRANCH}/"
DOC_DIRS = ["syllabus", "lectures", "homework", "handouts", "exam-prep", "project"]
ROOT_DOCS = ["REFERENCES.md", "LICENSE-CONTENT.md"]

# Anything whose file name matches this must never be published.
# (Prep guides are allowed: "Midterm_Prep_Guide", "Final_Prep_Guide".)
FORBIDDEN = re.compile(
    r"solution|answer|instructor|[_-]key([_.-]|$)|(midterm|final)(?![_-]prep)", re.I)

SITE_TITLE = "ISYE 504 · Operations Research Models for ISYE Applications"
SHORT = "ISYE 504"

# --------------------------------------------------------------------------
# Course content. Paths are relative to the repository root.
# --------------------------------------------------------------------------
L = "lectures/"
WEEKS = [
    {"n": "1", "title": "Course overview and the OR mindset",
     "summary": "What operations research is, the parts of an optimization model in a verbal "
                "problem, and how the course runs.",
     "notes": [("Lecture notes", L + "Week01/ISYE504_Wk01_Notes_Course_Overview_and_OR_Mindset.md"),
               ("Slides: course overview", L + "Week01/ISYE504_Wk01_Slides_Course_Overview.pdf")],
     "labs": [("Optional exercise: the Carpenter’s Dilemma in Colab",
               L + "Week01/ISYE504_Wk01_Lab_Setup_and_First_Model.ipynb")],
     "extra": [("Exercise: the Carpenter’s Dilemma", "handouts/ISYE504_Wk01_Exercise_Carpenters_Dilemma.md")],
     "hw": []},
    {"n": "2", "title": "Introduction to linear optimization models",
     "summary": "Translating a verbal decision problem into a linear optimization model, and five "
                "standard model families.",
     "notes": [("Lecture notes", L + "Week02/ISYE504_Wk02_Notes_Intro_LP_Models.md")],
     "labs": [], "extra": [], "hw": ["1"]},
    {"n": "3", "title": "Writing and solving models in AMPL",
     "summary": "A model as an AMPL .mod file and its data as a .dat file, run in Google Colab, "
                "and reading the solver’s answer.",
     "notes": [("Lecture notes", L + "Week03/ISYE504_Wk03_Notes_AMPL_and_Colab.md")],
     "labs": [("Lab: AMPL and Colab, from formulation to solution", L + "Week03/ISYE504_Wk03_Lab_AMPL_Intro.ipynb"),
              ("Supplement: the other four Week 2 models in AMPL",
               L + "Week03/ISYE504_Wk03_Supplement_Wk02_Models_in_AMPL.ipynb")],
     "extra": [], "hw": ["2"]},
    {"n": "4", "title": "Sensitivity analysis",
     "summary": "Shadow prices, right-hand-side ranges and objective-coefficient ranges: what each "
                "licenses a manager to conclude, and when to re-solve instead.",
     "notes": [("Lecture notes", L + "Week04/ISYE504_Wk04_Notes_Sensitivity_Analysis.md")],
     "labs": [("Lab: sensitivity analysis, step by step", L + "Week04/ISYE504_Wk04_Lab_Sensitivity_StepByStep.ipynb")],
     "extra": [("Exercise: reading a sensitivity report", "handouts/ISYE504_Wk04_Exercise_Reading_a_Sensitivity_Report.md"),
               ("Optional supplement: four LPs that do not look linear",
                L + "Week04/supplement/ISYE504_Wk04_Supplement_Advanced_LP_Models.md"),
               ("Optional supplemental lab", L + "Week04/supplement/ISYE504_Wk04_Supplement_Lab_Advanced_LP_StepByStep.ipynb"),
               ("Optional supplemental practice", L + "Week04/supplement/ISYE504_Wk04_Supplement_Practice.md"),
               ("Supplemental practice starter", L + "Week04/supplement/ISYE504_Wk04_Supplement_Practice_Starter.ipynb")],
     "hw": ["3"]},
    {"n": "5", "title": "Integer optimization models",
     "summary": "Whole-number and yes-or-no decisions, logical conditions with binary variables, "
                "and five standard integer model families.",
     "notes": [("Lecture notes", L + "Week05/ISYE504_Wk05_Notes_Integer_Models.md")],
     "labs": [], "extra": [], "hw": ["4"]},
    {"n": "6", "title": "Solving integer models",
     "summary": "Why integer models are harder; the incumbent, the bound and the optimality gap; "
                "auditing an integer model before acting on it.",
     "notes": [("Lecture notes", L + "Week06/ISYE504_Wk06_Notes_Solving_Integer_Models.md")],
     "labs": [("Lab: the gap experiment and an AI audit", L + "Week06/ISYE504_Wk06_Lab_Gap_Experiment_and_AI_Audit.ipynb")],
     "extra": [], "hw": ["5"]},
    {"n": "7", "title": "Networks: transshipment and minimum-cost flow",
     "summary": "Distribution problems as networks of nodes and arcs, flow conservation, arc "
                "capacities, and solving the result in AMPL.",
     "notes": [("Lecture notes", L + "Week07/ISYE504_Wk07_Notes_Intro_Networks.md")],
     "labs": [("Lab: transshipment and minimum-cost flow", L + "Week07/ISYE504_Wk07_Lab_Transshipment_and_MinCost_Flow.ipynb")],
     "extra": [], "hw": ["6"]},
    {"n": "8", "title": "Networks: shortest path and maximum flow",
     "summary": "Routing as a shortest-path problem and throughput as a maximum-flow problem, "
                "solved with networkx; finding the bottleneck.",
     "notes": [("Lecture notes", L + "Week08/ISYE504_Wk08_Notes_Shortest_Path_and_Max_Flow.md")],
     "labs": [("Lab: shortest path and maximum flow", L + "Week08/ISYE504_Wk08_Lab_Shortest_Path_and_Max_Flow.ipynb")],
     "extra": [], "hw": ["6"]},
    {"n": "9", "title": "Midterm exam (Weeks 2–5)",
     "summary": "No new material. The midterm covers LP formulation, AMPL, sensitivity analysis "
                "and integer formulation.",
     "notes": [], "labs": [],
     "extra": [("Midterm prep guide", "exam-prep/ISYE504_Midterm_Prep_Guide.md")], "hw": []},
    {"n": "10", "title": "Bayesian modeling",
     "summary": "Prior, likelihood and posterior; diagnostic tests and base rates; updating a "
                "belief one observation at a time.",
     "notes": [("Lecture notes", L + "Week10/ISYE504_Wk10_Notes_Bayesian_Modeling.md")],
     "labs": [("Lab: posterior updating and a sequential update loop",
               L + "Week10/ISYE504_Wk10_Lab_Posterior_and_Sequential_Update.ipynb")],
     "extra": [], "hw": ["7"]},
    {"n": "11", "title": "Markov chains",
     "summary": "States and transition matrices, n-step behavior, steady state and long-run "
                "cost, and absorbing chains.",
     "notes": [("Lecture notes", L + "Week11/ISYE504_Wk11_Notes_Markov_Chains.md")],
     "labs": [("Lab: a machine-condition chain", L + "Week11/ISYE504_Wk11_Lab_Machine_Condition_Chain.ipynb")],
     "extra": [], "hw": ["8"]},
    {"n": "12", "title": "Markov decision processes",
     "summary": "States, actions, transitions and rewards; evaluating a policy by the long-run "
                "average reward of the chain it induces.",
     "notes": [("Lecture notes", L + "Week12/ISYE504_Wk12_Notes_MDP.md")],
     "labs": [("Lab: the 3D printer MDP", L + "Week12/ISYE504_Wk12_Lab_Printer_MDP.ipynb")],
     "extra": [], "hw": ["9"]},
    {"n": "13", "title": "Queuing systems",
     "summary": "Arrival and service processes, Little’s Law, utilization, and the M/M/1 "
                "performance measures.",
     "notes": [("Lecture notes", L + "Week13/ISYE504_Wk13_Notes_Queuing.md"),
               ("Slides: the waiting curve", L + "Week13/ISYE504_Wk13_Slides_Waiting_Curve.pdf")],
     "labs": [("Lab: Little’s Law and the M/M/1 queue", L + "Week13/ISYE504_Wk13_Lab_LittlesLaw_and_MM1.ipynb"),
              ("Lab data (CSV)", L + "Week13/ISYE504_Wk13_Lab_QC_Log.csv")],
     "extra": [("Case reading: TSA checkpoint", L + "Week13/ISYE504_Wk13_Reading_TSA_Case.md")],
     "hw": ["10"]},
    {"n": "14–15", "title": "Further queuing models; course review",
     "summary": "Materials for these weeks are not included in this public edition.",
     "notes": [], "labs": [], "extra": [], "hw": []},
]

HOMEWORK = {  # number: (topic, week label, starter notebook or None)
    "1": ("Formulating linear optimization models", "Week 2", None),
    "2": ("Solving linear optimization models in AMPL", "Week 3", "homework/ISYE504_HW2_Starter.ipynb"),
    "3": ("Sensitivity analysis", "Week 4", "homework/ISYE504_HW3_Starter.ipynb"),
    "4": ("Integer formulation", "Week 5", None),
    "5": ("Solving integer models", "Week 6", "homework/ISYE504_HW5_Starter.ipynb"),
    "6": ("Network models", "Weeks 7–8", "homework/ISYE504_HW6_Starter.ipynb"),
    "7": ("Bayesian updating", "Week 10", "homework/ISYE504_HW7_Starter.ipynb"),
    "8": ("Markov chains", "Week 11", "homework/ISYE504_HW8_Starter.ipynb"),
    "9": ("Markov decision processes", "Week 12", "homework/ISYE504_HW9_Starter.ipynb"),
    "10": ("Queuing", "Week 13", "homework/ISYE504_HW10_Starter.ipynb"),
}

RESOURCES = [
    ("Getting started", "Read these before the first notebook. Nothing is installed on your computer.", [
        ("Getting Started with Google Colab", "handouts/ISYE504_Handout_Getting_Started_with_Google_Colab.md"),
        ("Your first Colab notebook", "handouts/ISYE504_Colab_Intro.ipynb"),
        ("Reading and editing the course notes (.md files)", "handouts/ISYE504_Handout_Reading_Course_Notes_Markdown.md"),
        ("AMPL quick reference guide", "handouts/ISYE504_Handout_AMPL_Quick_Reference_Guide.md"),
    ]),
    ("Checking your work", "A short routine for auditing any model, including one an AI wrote.", [
        ("The Five-Minute Verification Routine", "handouts/ISYE504_Handout_Five_Minute_Verification_Routine.md"),
    ]),
    ("Ungraded exercises", "Short problems to try before opening a solver.", [
        ("Week 1: the Carpenter’s Dilemma", "handouts/ISYE504_Wk01_Exercise_Carpenters_Dilemma.md"),
        ("Week 4: reading a sensitivity report", "handouts/ISYE504_Wk04_Exercise_Reading_a_Sensitivity_Report.md"),
    ]),
    ("Exam preparation", "What each exam covers and how to prepare. The exams themselves are not published.", [
        ("Midterm prep guide (Weeks 2–5)", "exam-prep/ISYE504_Midterm_Prep_Guide.md"),
        ("Final prep guide (Weeks 7, 8, 10, 11)", "exam-prep/ISYE504_Final_Prep_Guide.md"),
    ]),
    ("References", "Every textbook, paper and tool cited in the materials.", [
        ("Consolidated references", "REFERENCES.md"),
    ]),
]

DOC_TITLES = {}  # filled from the tables above; used for page <title>s


# --------------------------------------------------------------------------
def pandoc_path():
    exe = shutil.which("pandoc")
    if exe:
        return exe
    try:
        import pypandoc
        return pypandoc.get_pandoc_path()
    except Exception:
        sys.exit("pandoc not found. Install it, or run: pip install pypandoc_binary")


def check_forbidden():
    files = subprocess.run(["git", "ls-files", "--cached", "--others", "--exclude-standard"],
                           cwd=ROOT, capture_output=True, text=True).stdout.split("\n")
    bad = [p for p in files if p and FORBIDDEN.search(Path(p).name) and not p.startswith("tools/")]
    if bad:
        sys.exit("Refusing to build: these files look like solutions, keys or exams:\n  " + "\n  ".join(bad))


def rel(from_page: str, target: str) -> str:
    return os.path.relpath(ROOT / target, (ROOT / from_page).parent).replace(os.sep, "/")


NAV = [("Home", "index.html"), ("Weeks", "weeks.html"), ("Homework", "homework.html"),
       ("Resources", "resources.html"), ("Project", "project/ISYE504_Project_Requirements.html"),
       ("Syllabus", "syllabus/ISYE504_Syllabus_Fall2026.html")]


def page(title, body, page_path, description="", active="", hero=""):
    r = lambda p: rel(page_path, p)
    on = ' class="on"'
    nav_html = "".join(f'<a href="{r(h)}"{on if n == active else ""}>{n}</a>' for n, h in NAV)
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(description or SITE_TITLE)}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:ital,wght@0,400;0,600;1,400&family=IBM+Plex+Mono&display=swap">
<link rel="stylesheet" href="{r('assets/style.css')}">
<script>
window.MathJax = {{ tex: {{ inlineMath: [['\\\\(', '\\\\)']], displayMath: [['\\\\[', '\\\\]']] }} }};
</script>
<script defer src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-chtml.js"></script>
</head>
<body>
<header class="bar">
  <div class="wrap">
    <a class="course" href="{r('index.html')}"><b>{SHORT}</b><span>Operations Research Models for ISYE Applications</span></a>
    <nav>{nav_html}</nav>
  </div>
</header>
{f'<section class="hero"><div class="wrap">{hero}</div></section>' if hero else ''}
<main class="wrap{' has-hero' if hero else ''}">
{body}
</main>
<footer class="foot">
  <div class="wrap">
    <span>ISYE 504 · Northern Illinois University · Fall 2026 · Dr. Ziteng Wang</span>
    <span><a href="{REPO_URL}">Source on GitHub</a> · Content <a href="{rel(page_path, 'LICENSE-CONTENT.html')}">CC BY-NC-SA 4.0</a> · Code <a href="{REPO_URL}/blob/{BRANCH}/LICENSE">MIT</a></span>
  </div>
</footer>
</body>
</html>
"""


def section_of(md_rel: str):
    top = md_rel.split("/")[0]
    if top in ("lectures",):
        return "Weeks"
    if top == "homework":
        return "Homework"
    if top in ("handouts", "exam-prep", "REFERENCES.md"):
        return "Resources"
    if top == "project":
        return "Project"
    if top == "syllabus":
        return "Syllabus"
    return "Home"


def render_doc(pandoc, md_path: Path):
    html_path = md_path.with_suffix(".html")
    page_rel = html_path.relative_to(ROOT).as_posix()
    md_rel = md_path.relative_to(ROOT).as_posix()
    frag = subprocess.run(
        [pandoc, str(md_path), "-f", "markdown+tex_math_dollars+pipe_tables+raw_html-implicit_figures-yaml_metadata_block",
         "-t", "html5", "--mathjax", "--wrap=none"],
        capture_output=True, text=True, check=True).stdout
    # Links between Markdown files point at their HTML pages on the site.
    frag = re.sub(r'href="(?!https?:)([^"#]+)\.md(#[^"]*)?"', r'href="\1.html\2"', frag)
    # Links to notebooks open in Colab.
    def colab(m):
        target = os.path.normpath(os.path.join(md_path.parent.relative_to(ROOT).as_posix(), m.group(1)))
        return f'href="{COLAB_URL}{target}" target="_blank" rel="noopener"'
    frag = re.sub(r'href="(?!https?:)([^"#]+\.ipynb)"', colab, frag)
    m = re.search(r"<h1[^>]*>(.*?)</h1>", frag, re.S)
    h1 = re.sub(r"<[^>]+>", "", m.group(1)).strip() if m else md_path.stem
    title = DOC_TITLES.get(md_rel, h1)
    section = section_of(md_rel)
    back = dict(NAV)[section] if section not in ("Project", "Syllabus") else "index.html"
    back_label = section if section not in ("Project", "Syllabus") else "Home"
    dl = [f'<a href="{md_path.name}" download>Markdown</a>']
    pdf = md_path.with_suffix(".pdf")
    if pdf.exists():
        dl.append(f'<a href="{pdf.name}" download>PDF</a>')
    body = (f'<p class="docbar"><a href="{rel(page_rel, back)}">← {back_label}</a>'
            f'<span>Download: {" · ".join(dl)}</span></p>\n<article class="prose">\n{frag}\n</article>')
    html_path.write_text(page(f"{title} – {SHORT}", body, page_rel, active=section), encoding="utf-8")


def links(path: str):
    """Main link for one material plus extra download links."""
    q = ROOT / path
    if not q.exists():
        sys.exit(f"Missing file referenced in build.py: {path}")
    if q.suffix == ".md":
        pdf = q.with_suffix(".pdf")
        extra = [("PDF", pdf.relative_to(ROOT).as_posix())] if pdf.exists() else []
        return path[:-3] + ".html", extra, ""
    if q.suffix == ".ipynb":
        return COLAB_URL + path, [("download", path)], "Colab"
    return path, [], q.suffix[1:].upper()


def entry(title, path, page_path="index.html"):
    main, extra, tag = links(path)
    if not main.startswith("http"):
        main = rel(page_path, main)
    tgt = ' target="_blank" rel="noopener"' if main.startswith("http") else ""
    tag_html = f' <span class="tag">{tag}</span>' if tag else ""
    ex = "".join(f' <a class="alt" href="{rel(page_path, h)}" download>{l}</a>' for l, h in extra)
    return f'<li><a href="{main}"{tgt}>{html.escape(title)}</a>{tag_html}{ex}</li>'


def ul(items, page_path="index.html"):
    if not items:
        return '<span class="none">—</span>'
    return "<ul>" + "".join(entry(t, p, page_path) for t, p in items) + "</ul>"


def write(name, title, body, active, description="", hero=""):
    (ROOT / name).write_text(page(title, body, name, description, active, hero), encoding="utf-8")


def band(title, intro):
    return f"<h1>{html.escape(title)}</h1><p>{intro}</p>"


def hw_link(n):
    return f'homework/ISYE504_HW{n}.html'


def build_index():
    n_notes = sum(1 for w in WEEKS for t, p in w["notes"] if p.endswith(".md"))
    n_labs = sum(1 for w in WEEKS for t, p in w["labs"] + w["extra"] if p.endswith(".ipynb"))
    hero = f"""
<p class="kicker">Introductory graduate survey · Northern Illinois University · Fall 2026</p>
<h1>Operations Research Models for ISYE Applications</h1>
<p>Open materials from ISYE 504, a fully online course for working professionals: linear, integer
and network optimization in the first half; Bayesian modeling, Markov chains, Markov decision
processes and queuing in the second. The emphasis is on formulation, computation in Google Colab,
interpretation, and the audit of AI-generated models. No calculus is required.</p>
<p class="who">Dr. Ziteng Wang · Industrial and Systems Engineering</p>
<p class="actions"><a class="btn solid" href="weeks.html">Browse the weeks</a>
<a class="btn" href="syllabus/ISYE504_Syllabus_Fall2026.html">Read the syllabus</a></p>"""
    tiles = [
        ("weeks.html", "Weeks", f"{n_notes} lecture notes and {n_labs} Colab notebooks, week by week"),
        ("homework.html", "Homework", f"{len(HOMEWORK)} homework sets with starter notebooks"),
        ("resources.html", "Resources", "Colab and AMPL guides, verification routine, exam prep"),
        ("project/ISYE504_Project_Requirements.html", "Project", "Course project requirements"),
    ]
    tiles_html = "".join(f'<a class="tile" href="{h}"><b>{t}</b><span>{d}</span></a>' for h, t, d in tiles)
    topics = "".join(
        f'<li><a href="weeks.html#w{w["n"].split("–")[0]}"><span class="n">{w["n"]}</span>'
        f'<span><b>{html.escape(w["title"])}</b></span></a></li>'
        for w in WEEKS)
    body = f"""
<div class="tiles">{tiles_html}</div>

<h2>Schedule</h2>
<ol class="topics">{topics}</ol>

<div class="split">
  <div>
    <h2>Running the notebooks</h2>
    <p>Notebooks open directly in Google Colab, so nothing needs installing. Start with
    <a href="handouts/ISYE504_Handout_Getting_Started_with_Google_Colab.html">Getting Started with Google Colab</a>.
    The optimization notebooks use AMPL with Gurobi, which needs a license: request a free
    AMPL Community Edition license at <a href="https://ampl.com/ce">ampl.com/ce</a> and paste its UUID
    where a notebook says <code>YOUR-AMPL-LICENSE-UUID</code>. Notebooks for Weeks 8 and 10–13 need no license.</p>
  </div>
  <div>
    <h2>Textbook</h2>
    <p>None required. Optional references: Hillier &amp; Lieberman, <em>Introduction to Operations
    Research</em> (11th ed.); Rardin, <em>Optimization in Operations Research</em> (2nd ed.); Taha,
    <em>Operations Research: An Introduction</em> (11th ed.). No textbook content is reproduced.
    Full list: <a href="REFERENCES.html">references</a>.</p>
  </div>
</div>

<h2>AI assistance</h2>
<p>These materials were prepared by the instructor with the assistance of Claude (Anthropic). Each
document carries a disclosure statement. The instructor is responsible for all content and any errors.</p>

<p class="small">Download <a href="{REPO_URL}/archive/refs/heads/{BRANCH}.zip">all files as a zip</a> or browse them on
<a href="{REPO_URL}">GitHub</a>. Found an error? <a href="{REPO_URL}/issues">Open an issue</a>.
Homework solutions, keys and exams are withheld to protect assessment integrity.</p>
"""
    write("index.html", SITE_TITLE, body, "Home",
          "Open course materials for ISYE 504 at Northern Illinois University: lecture notes, "
          "Colab notebooks, homework and guides.", hero)


def build_weeks():
    blocks = []
    for w in WEEKS:
        cols = ""
        if w["notes"]:
            cols += f'<div><h3>Notes</h3>{ul(w["notes"], "weeks.html")}</div>'
        if w["labs"]:
            cols += f'<div><h3>Labs <em>open in Colab</em></h3>{ul(w["labs"], "weeks.html")}</div>'
        if w["extra"]:
            cols += f'<div><h3>Also this week</h3>{ul(w["extra"], "weeks.html")}</div>'
        if w["hw"]:
            items = "".join(f'<li><a href="{hw_link(n)}">Homework {n}</a> <span class="alt2">{html.escape(HOMEWORK[n][0])}</span></li>'
                            for n in w["hw"])
            cols += f'<div><h3>Homework</h3><ul>{items}</ul></div>'
        anchor = w["n"].split("–")[0]
        blocks.append(f"""<section class="module{'' if cols else ' plain'}" id="w{anchor}">
  <header><span class="n">{w["n"]}</span><div><h2>{html.escape(w["title"])}</h2>
  <p>{html.escape(w["summary"])}</p></div></header>
  {f'<div class="cols">{cols}</div>' if cols else ''}
</section>""")
    write("weeks.html", f"Weeks – {SHORT}", "".join(blocks), "Weeks",
          hero=band("Weeks", "Each content week has one set of lecture notes, written to be read on its own, "
                             "and usually a lab notebook. Notes open as web pages with a PDF beside them; "
                             "notebooks open in Google Colab."))


def build_homework():
    rows = []
    for n, (topic, wk, starter) in HOMEWORK.items():
        files = [f'<a href="homework/ISYE504_HW{n}.pdf" download>PDF</a>']
        if starter:
            files.insert(0, f'<a href="{COLAB_URL}{starter}" target="_blank" rel="noopener">Starter in Colab</a>')
        rows.append(f'<tr><td><a href="{hw_link(n)}">Homework {n}</a></td><td>{html.escape(topic)}</td>'
                    f'<td>{wk}</td><td class="r">{" · ".join(files)}</td></tr>')
    body = f"""
<table class="grid">
<thead><tr><th>Assignment</th><th>Topic</th><th>Week</th><th class="r">Files</th></tr></thead>
<tbody>{"".join(rows)}</tbody>
</table>
<p class="small">Each set states where AI use is expected and how understanding is evidenced.
The sets are offered here for practice; solutions are not published.</p>
"""
    write("homework.html", f"Homework – {SHORT}", body, "Homework",
          hero=band("Homework", "Ten sets as given in Fall 2026, one per content week (Homework 6 spans Weeks 7 and 8)."))


def build_resources():
    blocks = []
    for i, (title, intro, items) in enumerate(RESOURCES, 1):
        blocks.append(f"""<section class="module" id="r{i}">
  <header><span class="n">{i:02d}</span><div><h2>{html.escape(title)}</h2>
  <p>{html.escape(intro)}</p></div></header>
  <div class="cols"><div>{ul(items, "resources.html")}</div></div>
</section>""")
    write("resources.html", f"Resources – {SHORT}", "".join(blocks), "Resources",
          hero=band("Resources", "Tool guides, a verification routine, ungraded exercises and exam preparation."))


def collect_titles():
    for w in WEEKS:
        for t, p in w["notes"] + w["labs"] + w["extra"]:
            if p.endswith(".md"):
                DOC_TITLES[p] = f'Week {w["n"]}: {w["title"]}' if t == "Lecture notes" else t
    for n, (topic, _, _) in HOMEWORK.items():
        DOC_TITLES[f"homework/ISYE504_HW{n}.md"] = f"Homework {n}: {topic}"
    for _, _, items in RESOURCES:
        for t, p in items:
            DOC_TITLES.setdefault(p, t)
    DOC_TITLES["syllabus/ISYE504_Syllabus_Fall2026.md"] = "Syllabus"
    DOC_TITLES["project/ISYE504_Project_Requirements.md"] = "Course project requirements"
    DOC_TITLES["LICENSE-CONTENT.md"] = "Content license"


def main():
    check_forbidden()
    pandoc = pandoc_path()
    collect_titles()
    docs = [ROOT / p for p in ROOT_DOCS] + sorted(p for d in DOC_DIRS for p in (ROOT / d).rglob("*.md"))
    for md in docs:
        render_doc(pandoc, md)
    build_index()
    build_weeks()
    build_homework()
    build_resources()
    (ROOT / ".nojekyll").touch()
    print(f"Built 4 hub pages and {len(docs)} document pages.")


if __name__ == "__main__":
    main()
