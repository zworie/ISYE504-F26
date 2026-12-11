#!/usr/bin/env python3
"""Build the ISYE 504 course website.

Converts every Markdown file in the course folders into a styled HTML page beside it,
and generates the hub pages (index, weeks, homework, resources) from the tables below.
Re-run after adding or editing material:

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

COURSE_TITLE = "A Gentle Introduction to Operations Research Models"
SITE_TITLE = COURSE_TITLE
CONTACT = "zwang3@niu.edu"
SHORT = "ISYE 504"
SYLLABUS = "syllabus/ISYE504_Syllabus_Fall2026.html"
COLAB_GUIDE = "handouts/ISYE504_Handout_Getting_Started_with_Google_Colab.html"

# --------------------------------------------------------------------------
# Course content. Paths are relative to the repository root.
# Item kinds: notes, slides, lab, data, reading, exercise, extra, prep.
# "part" colors the week: opt (optimization), unc (uncertainty), exam, off.
# --------------------------------------------------------------------------
L = "lectures/"
WEEKS = [
    {"n": "1", "part": "opt", "title": "The OR mindset",
     "summary": "What operations research is and how an optimization model is built.",
     "items": [("notes", "Notes", L + "Week01/ISYE504_Wk01_Notes_Course_Overview_and_OR_Mindset.md"),
               ("slides", "Slides", L + "Week01/ISYE504_Wk01_Slides_Course_Overview.pdf"),
               ("exercise", "Exercise", "handouts/ISYE504_Wk01_Exercise_Carpenters_Dilemma.md"),
               ("lab", "Optional lab", L + "Week01/ISYE504_Wk01_Lab_Setup_and_First_Model.ipynb")],
     "hw": []},
    {"n": "2", "part": "opt", "title": "Linear optimization models",
     "summary": "From a verbal problem to an LP, and five standard model families.",
     "items": [("notes", "Notes", L + "Week02/ISYE504_Wk02_Notes_Intro_LP_Models.md")],
     "hw": ["1"]},
    {"n": "3", "part": "opt", "title": "Models in AMPL",
     "summary": "Write a .mod and a .dat file, solve in Colab, read the answer.",
     "items": [("notes", "Notes", L + "Week03/ISYE504_Wk03_Notes_AMPL_and_Colab.md"),
               ("lab", "Lab", L + "Week03/ISYE504_Wk03_Lab_AMPL_Intro.ipynb"),
               ("lab", "Week 2 models in AMPL", L + "Week03/ISYE504_Wk03_Supplement_Wk02_Models_in_AMPL.ipynb")],
     "hw": ["2"]},
    {"n": "4", "part": "opt", "title": "Sensitivity analysis",
     "summary": "Shadow prices and ranges: what they let a manager conclude.",
     "items": [("notes", "Notes", L + "Week04/ISYE504_Wk04_Notes_Sensitivity_Analysis.md"),
               ("lab", "Lab", L + "Week04/ISYE504_Wk04_Lab_Sensitivity_StepByStep.ipynb"),
               ("exercise", "Exercise", "handouts/ISYE504_Wk04_Exercise_Reading_a_Sensitivity_Report.md"),
               ("extra", "Supplement", L + "Week04/supplement/ISYE504_Wk04_Supplement_Advanced_LP_Models.md"),
               ("lab", "Supplement lab", L + "Week04/supplement/ISYE504_Wk04_Supplement_Lab_Advanced_LP_StepByStep.ipynb"),
               ("extra", "Practice", L + "Week04/supplement/ISYE504_Wk04_Supplement_Practice.md"),
               ("lab", "Practice starter", L + "Week04/supplement/ISYE504_Wk04_Supplement_Practice_Starter.ipynb")],
     "hw": ["3"]},
    {"n": "5", "part": "opt", "title": "Integer models",
     "summary": "Yes-or-no decisions and five standard integer model families.",
     "items": [("notes", "Notes", L + "Week05/ISYE504_Wk05_Notes_Integer_Models.md")],
     "hw": ["4"]},
    {"n": "6", "part": "opt", "title": "Solving integer models",
     "summary": "Incumbent, bound and gap; auditing a model before acting on it.",
     "items": [("notes", "Notes", L + "Week06/ISYE504_Wk06_Notes_Solving_Integer_Models.md"),
               ("lab", "Lab", L + "Week06/ISYE504_Wk06_Lab_Gap_Experiment_and_AI_Audit.ipynb")],
     "hw": ["5"]},
    {"n": "7", "part": "opt", "title": "Transshipment and min-cost flow",
     "summary": "Distribution as a network of nodes and arcs, solved in AMPL.",
     "items": [("notes", "Notes", L + "Week07/ISYE504_Wk07_Notes_Intro_Networks.md"),
               ("lab", "Lab", L + "Week07/ISYE504_Wk07_Lab_Transshipment_and_MinCost_Flow.ipynb")],
     "hw": ["6"]},
    {"n": "8", "part": "opt", "title": "Shortest path and max flow",
     "summary": "Routing and throughput with networkx; finding the bottleneck.",
     "items": [("notes", "Notes", L + "Week08/ISYE504_Wk08_Notes_Shortest_Path_and_Max_Flow.md"),
               ("lab", "Lab", L + "Week08/ISYE504_Wk08_Lab_Shortest_Path_and_Max_Flow.ipynb")],
     "hw": ["6"]},
    {"n": "9", "part": "exam", "title": "Midterm",
     "summary": "Covers Weeks 2–5. No new material.",
     "items": [("prep", "Prep guide", "exam-prep/ISYE504_Midterm_Prep_Guide.md")],
     "hw": []},
    {"n": "10", "part": "unc", "title": "Bayesian modeling",
     "summary": "Priors, likelihoods and posteriors; base rates; updating with evidence.",
     "items": [("notes", "Notes", L + "Week10/ISYE504_Wk10_Notes_Bayesian_Modeling.md"),
               ("lab", "Lab", L + "Week10/ISYE504_Wk10_Lab_Posterior_and_Sequential_Update.ipynb")],
     "hw": ["7"]},
    {"n": "11", "part": "unc", "title": "Markov chains",
     "summary": "Transition matrices, steady state, long-run cost, absorbing chains.",
     "items": [("notes", "Notes", L + "Week11/ISYE504_Wk11_Notes_Markov_Chains.md"),
               ("lab", "Lab", L + "Week11/ISYE504_Wk11_Lab_Machine_Condition_Chain.ipynb")],
     "hw": ["8"]},
    {"n": "12", "part": "unc", "title": "Markov decision processes",
     "summary": "Policies, and choosing the best one by long-run average reward.",
     "items": [("notes", "Notes", L + "Week12/ISYE504_Wk12_Notes_MDP.md"),
               ("lab", "Lab", L + "Week12/ISYE504_Wk12_Lab_Printer_MDP.ipynb")],
     "hw": ["9"]},
    {"n": "13", "part": "unc", "title": "Queuing systems",
     "summary": "Little’s Law, utilization and the M/M/1 queue.",
     "items": [("notes", "Notes", L + "Week13/ISYE504_Wk13_Notes_Queuing.md"),
               ("slides", "Slides", L + "Week13/ISYE504_Wk13_Slides_Waiting_Curve.pdf"),
               ("lab", "Lab", L + "Week13/ISYE504_Wk13_Lab_LittlesLaw_and_MM1.ipynb"),
               ("data", "Lab data", L + "Week13/ISYE504_Wk13_Lab_QC_Log.csv"),
               ("reading", "TSA case", L + "Week13/ISYE504_Wk13_Reading_TSA_Case.md")],
     "hw": ["10"]},
    {"n": "14–15", "part": "off", "title": "Queuing II and review",
     "summary": "Not included in this public edition.",
     "items": [], "hw": []},
]

FINAL = ("Final", "Covers Weeks 7, 8, 10 and 11.", "exam-prep/ISYE504_Final_Prep_Guide.md")

HOMEWORK = {  # number: (topic, week label, starter notebook or None)
    "1": ("Formulating LP models", "Week 2", None),
    "2": ("Solving LP models in AMPL", "Week 3", "homework/ISYE504_HW2_Starter.ipynb"),
    "3": ("Sensitivity analysis", "Week 4", "homework/ISYE504_HW3_Starter.ipynb"),
    "4": ("Integer formulation", "Week 5", None),
    "5": ("Solving integer models", "Week 6", "homework/ISYE504_HW5_Starter.ipynb"),
    "6": ("Network models", "Weeks 7–8", "homework/ISYE504_HW6_Starter.ipynb"),
    "7": ("Bayesian updating", "Week 10", "homework/ISYE504_HW7_Starter.ipynb"),
    "8": ("Markov chains", "Week 11", "homework/ISYE504_HW8_Starter.ipynb"),
    "9": ("Markov decision processes", "Week 12", "homework/ISYE504_HW9_Starter.ipynb"),
    "10": ("Queuing", "Week 13", "homework/ISYE504_HW10_Starter.ipynb"),
}
HW_PART = {n: ("unc" if int(n) >= 7 else "opt") for n in HOMEWORK}

RESOURCES = [
    ("Get set up", "Nothing to install.", [
        ("Getting started with Google Colab", "handouts/ISYE504_Handout_Getting_Started_with_Google_Colab.md"),
        ("Your first Colab notebook", "handouts/ISYE504_Colab_Intro.ipynb"),
        ("Reading the course notes (.md)", "handouts/ISYE504_Handout_Reading_Course_Notes_Markdown.md"),
        ("AMPL quick reference", "handouts/ISYE504_Handout_AMPL_Quick_Reference_Guide.md"),
    ]),
    ("Check your work", "Audit any model, including one an AI wrote.", [
        ("The Five-Minute Verification Routine", "handouts/ISYE504_Handout_Five_Minute_Verification_Routine.md"),
    ]),
    ("Practice", "Ungraded warm-ups.", [
        ("Week 1: the Carpenter’s Dilemma", "handouts/ISYE504_Wk01_Exercise_Carpenters_Dilemma.md"),
        ("Week 4: reading a sensitivity report", "handouts/ISYE504_Wk04_Exercise_Reading_a_Sensitivity_Report.md"),
    ]),
    ("Exam prep", "Scope and strategy. Exams are not published.", [
        ("Midterm prep guide", "exam-prep/ISYE504_Midterm_Prep_Guide.md"),
        ("Final prep guide", "exam-prep/ISYE504_Final_Prep_Guide.md"),
    ]),
    ("References", "Every source cited in the materials.", [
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


esc = html.escape

NAV = [("Home", "index.html"), ("Weeks", "weeks.html"), ("Homework", "homework.html"),
       ("Resources", "resources.html"), ("Project", "project/ISYE504_Project_Requirements.html"),
       ("Syllabus", SYLLABUS)]

MENU_ICON = ('<svg aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="none" '
             'stroke="currentColor" stroke-width="2" stroke-linecap="round">'
             '<path d="M4 7h16M4 12h16M4 17h16"/></svg>')

MATHJAX = r"""<script>
window.MathJax = { tex: { inlineMath: [['\\(', '\\)']], displayMath: [['\\[', '\\]']] } };
</script>
<script defer src="https://cdn.jsdelivr.net/npm/mathjax@3.2.2/es5/tex-chtml.js"></script>"""

NAV_SCRIPT = """<script>
(() => {
  const header = document.querySelector('.site-header');
  const inner = header.querySelector('.header-inner');
  const menu = document.getElementById('site-menu');
  const setHeight = () => document.documentElement.style.setProperty('--header-h', header.offsetHeight + 'px');
  new ResizeObserver(setHeight).observe(header);
  if (!Object.hasOwn(HTMLElement.prototype, 'popover')) {
    menu.removeAttribute('popover');
    header.classList.add('is-wide', 'no-popover');
    return;
  }
  let lastWidth = 0;
  const layout = () => {
    const width = header.clientWidth;
    const wide = header.classList.contains('is-wide');
    if (!wide && width <= lastWidth) return;
    lastWidth = width;
    const wasOpen = menu.matches(':popover-open');
    header.classList.add('is-measuring', 'is-wide');
    menu.removeAttribute('popover');
    if (inner.scrollWidth > inner.clientWidth) {
      header.classList.remove('is-wide');
      menu.setAttribute('popover', 'auto');
      if (wasOpen) menu.showPopover();
    }
    requestAnimationFrame(() => header.classList.remove('is-measuring'));
  };
  const ro = new ResizeObserver(layout);
  ro.observe(header);
  ro.observe(menu);
})();
</script>"""


def page(title, body, page_path, description="", active="", hero="", doc=False):
    r = lambda p: rel(page_path, p)
    cur = ' aria-current="page"'
    items = "".join(f'<li><a href="{r(h)}"{cur if n == active else ""}>{n}</a></li>' for n, h in NAV)
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light dark">
<title>{esc(title)}</title>
<meta name="description" content="{esc(description or SITE_TITLE)}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500&display=swap">
<link rel="preload" href="{r('assets/fonts/manrope-latin.woff2')}" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{r('assets/style.css')}">
{MATHJAX if doc else ''}
</head>
<body{' class="doc"' if doc else ''}>
<a class="skip" href="#main">Skip to content</a>
{'<div class="progress" aria-hidden="true"></div>' if doc else ''}
<header class="site-header">
  <div class="header-inner">
    <a class="brand" href="{r('index.html')}"><span class="logo" aria-hidden="true">504</span><span class="brand-text"><b>ISYE 504</b><small>A Gentle Introduction to OR Models</small></span></a>
    <nav class="site-nav" aria-label="Primary">
      <button class="menu-button" type="button" popovertarget="site-menu" aria-controls="site-menu">{MENU_ICON}<span>Menu</span></button>
      <ul id="site-menu" class="site-menu" popover="auto">{items}</ul>
    </nav>
  </div>
</header>
{f'<section class="hero">{hero}</section>' if hero else ''}
<main id="main" class="wrap">
{body}
</main>
<footer class="site-footer">
  <div class="wrap">
    <span>NIU · Fall 2026 · Dr. Ziteng Wang</span>
    <span><a href="{REPO_URL}">GitHub</a> · <a href="{r('LICENSE-CONTENT.html')}">CC BY-NC-SA 4.0</a> · <a href="{REPO_URL}/blob/{BRANCH}/LICENSE">MIT (code)</a></span>
  </div>
</footer>
{NAV_SCRIPT}
</body>
</html>
"""


def section_of(md_rel: str):
    top = md_rel.split("/")[0]
    return {"lectures": "Weeks", "homework": "Homework", "handouts": "Resources",
            "exam-prep": "Resources", "REFERENCES.md": "Resources", "project": "Project",
            "syllabus": "Syllabus"}.get(top, "Home")


def render_doc(pandoc, md_path: Path):
    html_path = md_path.with_suffix(".html")
    page_rel = html_path.relative_to(ROOT).as_posix()
    md_rel = md_path.relative_to(ROOT).as_posix()
    frag = subprocess.run(
        [pandoc, str(md_path), "-f",
         "markdown+tex_math_dollars+pipe_tables+raw_html-implicit_figures-yaml_metadata_block",
         "-t", "html5", "--mathjax", "--wrap=none"],
        capture_output=True, text=True, check=True).stdout
    # Links between Markdown files point at their HTML pages on the site.
    frag = re.sub(r'href="(?!https?:)([^"#]+)\.md(#[^"]*)?"', r'href="\1.html\2"', frag)
    # Links to notebooks open in Colab.
    def colab(m):
        target = os.path.normpath(os.path.join(md_path.parent.relative_to(ROOT).as_posix(), m.group(1)))
        return f'href="{COLAB_URL}{target}" target="_blank" rel="noopener"'
    frag = re.sub(r'href="(?!https?:)([^"#]+\.ipynb)"', colab, frag)
    # Wide tables scroll inside their own box instead of the page.
    frag = frag.replace("<table>", '<div class="table-scroll" tabindex="0"><table>').replace("</table>", "</table></div>")
    m = re.search(r"<h1[^>]*>(.*?)</h1>", frag, re.S)
    h1 = re.sub(r"<[^>]+>", "", m.group(1)).strip() if m else md_path.stem
    title = DOC_TITLES.get(md_rel, h1)
    section = section_of(md_rel)
    if section in ("Project", "Syllabus", "Home"):
        back, back_label = "index.html", "Home"
    else:
        back, back_label = dict(NAV)[section], section
    dl = [f'<a class="pill" href="{md_path.name}" download>Markdown</a>']
    pdf = md_path.with_suffix(".pdf")
    if pdf.exists():
        dl.insert(0, f'<a class="pill" href="{pdf.name}" download>PDF</a>')
    body = (f'<div class="docbar"><a class="back" href="{rel(page_rel, back)}">← {back_label}</a>'
            f'<span class="dl">{" ".join(dl)}</span></div>\n<article class="prose">\n{frag}\n</article>')
    html_path.write_text(page(f"{title} – {SHORT}", body, page_rel, active=section, doc=True),
                         encoding="utf-8")


def href(path: str, page_path: str):
    """Where a material links: HTML page for Markdown, Colab for notebooks, else the file."""
    q = ROOT / path
    if not q.exists():
        sys.exit(f"Missing file referenced in build.py: {path}")
    if q.suffix == ".md":
        return rel(page_path, path[:-3] + ".html"), False
    if q.suffix == ".ipynb":
        return COLAB_URL + path, True
    return rel(page_path, path), False


def ext_attr(external):
    return ' target="_blank" rel="noopener"' if external else ""


def write(name, title, body, active, description="", hero=""):
    (ROOT / name).write_text(page(title, body, name, description, active, hero), encoding="utf-8")


def band(title, intro):
    return f'<div class="wrap"><h1>{esc(title)}</h1><p>{intro}</p></div>'


def anchor(w):
    return "w" + w["n"].split("–")[0]


def build_index():
    hero = f"""<div class="wrap hero-grid">
  <div>
    <p class="kicker">Open course materials · Fall 2026</p>
    <h1>A Gentle Introduction to <span class="ac">Operations Research Models</span></h1>
    <p class="basis">Based on NIU course ISYE 504: Operations Research Models for ISYE Applications, an online course for first-year graduate students, especially those without prior degrees in industrial and systems engineering.</p>
    <p class="lede">Build decision models, solve them in Colab, and check what the computer, or an AI, tells you.</p>
    <p class="actions"><a class="btn primary" href="weeks.html">Explore the weeks</a><a class="btn ghost" href="{SYLLABUS}">Syllabus</a></p>
  </div>
  <ol class="start" aria-label="Start here">
    <li><a href="{SYLLABUS}"><b>Read the syllabus</b><span>How the course runs</span></a></li>
    <li><a href="{COLAB_GUIDE}"><b>Set up Colab</b><span>Runs in your browser</span></a></li>
    <li><a href="weeks.html#w1"><b>Start Week 1</b><span>The OR mindset</span></a></li>
  </ol>
</div>"""

    def track(part, label):
        chips = "".join(
            f'<li><a href="weeks.html#{anchor(w)}"><span class="num">{w["n"]}</span>{esc(w["title"])}</a></li>'
            for w in WEEKS if w["part"] == part)
        return f'<section class="track"><h3>{label}</h3><ol>{chips}</ol></section>'

    mid = next(w for w in WEEKS if w["part"] == "exam")
    body = f"""
<h2 class="section-title">How to use these materials</h2>
<div class="audience">
  <article>
    <h3>Students</h3>
    <p>Start with the syllabus and the Colab guide. Each week, read the notes, then run the lab in Colab.
    The homework sets are for practice; solutions are not published.</p>
  </article>
  <article>
    <h3>Instructors</h3>
    <p>Reuse and adapt freely for noncommercial teaching under <a href="LICENSE-CONTENT.html">CC BY-NC-SA 4.0</a>.
    For homework keys, sample exams and keys, contact <a href="mailto:{CONTACT}">Dr. Ziteng Wang</a>.</p>
  </article>
</div>

<h2 class="section-title">The semester at a glance</h2>
<div class="tracks">
  {track("opt", "Part 1 · Optimization")}
  <a class="milestone" href="weeks.html#{anchor(mid)}"><span class="num">9</span><b>Midterm</b><small>Weeks 2–5</small></a>
  {track("unc", "Part 2 · Uncertainty")}
  <a class="milestone" href="{FINAL[2][:-3]}.html"><span class="num">F</span><b>Final</b><small>Weeks 7, 8, 10, 11</small></a>
</div>

<h2 class="section-title">Jump in</h2>
<div class="tiles">
  <a class="tile" href="weeks.html"><b>Weeks</b><small>Notes and Colab labs</small></a>
  <a class="tile" href="homework.html"><b>Homework</b><small>Ten practice sets</small></a>
  <a class="tile" href="resources.html"><b>Resources</b><small>Guides and exam prep</small></a>
  <a class="tile" href="project/ISYE504_Project_Requirements.html"><b>Project</b><small>Requirements</small></a>
</div>

<div class="fineprint">
  <p><b>AMPL license.</b> Optimization labs need a free <a href="https://ampl.com/ce">AMPL Community Edition</a> UUID in place of <code>YOUR-AMPL-LICENSE-UUID</code>.</p>
  <p><b>Textbook.</b> None required. <a href="REFERENCES.html">Optional references</a>.</p>
  <p><b>AI assistance.</b> Prepared by the instructor with Claude (Anthropic). The instructor is responsible for all content.</p>
  <p><b>Files.</b> <a href="{REPO_URL}/archive/refs/heads/{BRANCH}.zip">Download everything</a> or <a href="{REPO_URL}/issues">report an error</a>.</p>
</div>
"""
    write("index.html", SITE_TITLE, body, "Home",
          "A Gentle Introduction to Operations Research Models: open course materials based on "
          "ISYE 504 at Northern Illinois University.", hero)


def week_card(w, page_path="weeks.html"):
    links = []
    for kind, label, path in w["items"]:
        h, ext = href(path, page_path)
        sr = '<span class="sr"> (opens in Colab)</span>' if ext else ""
        links.append(f'<a class="chip {kind}" href="{h}"{ext_attr(ext)}>{esc(label)}{sr}</a>')
    for n in w["hw"]:
        links.append(f'<a class="chip hw" href="homework/ISYE504_HW{n}.html">HW {n}</a>')
    footer = f'<footer>{"".join(links)}</footer>' if links else ""
    return f"""<article class="week {w['part']}" id="{anchor(w)}">
  <header><span class="badge" aria-hidden="true">{w['n']}</span><hgroup><p class="eyebrow">Week {w['n']}</p><h2>{esc(w['title'])}</h2></hgroup></header>
  <p>{esc(w['summary'])}</p>
  {footer}
</article>"""


def build_weeks():
    parts = [("opt", "Part 1 · Optimization"), ("exam", None), ("unc", "Part 2 · Uncertainty"), ("off", None)]
    out = []
    for part, label in parts:
        cards = "".join(week_card(w) for w in WEEKS if w["part"] == part)
        if label:
            out.append(f'<h2 class="section-title {part}">{label}</h2>')
        out.append(f'<div class="cards">{cards}</div>')
    legend = ('<p class="legend"><span class="chip notes">Notes</span><span class="chip lab">Lab · Colab</span>'
              '<span class="chip hw">Homework</span><span class="chip extra">Extra</span></p>')
    write("weeks.html", f"Weeks – {SHORT}", legend + "".join(out), "Weeks",
          hero=band("Weeks", "Read the notes, then run the lab."))


def build_homework():
    cards = []
    for n, (topic, wk, starter) in HOMEWORK.items():
        btns = [f'<a class="chip notes" href="homework/ISYE504_HW{n}.html">Read<span class="sr"> Homework {n}</span></a>',
                f'<a class="chip extra" href="homework/ISYE504_HW{n}.pdf" download>PDF<span class="sr"> of Homework {n}</span></a>']
        if starter:
            btns.append(f'<a class="chip lab" href="{COLAB_URL}{starter}" target="_blank" rel="noopener">Starter<span class="sr"> for Homework {n} (opens in Colab)</span></a>')
        cards.append(f"""<article class="week {HW_PART[n]}">
  <header><span class="badge" aria-hidden="true">{n}</span><hgroup><p class="eyebrow">{wk}</p><h2>Homework {n}</h2></hgroup></header>
  <p>{esc(topic)}</p>
  <footer>{"".join(btns)}</footer>
</article>""")
    write("homework.html", f"Homework – {SHORT}", f'<div class="cards">{"".join(cards)}</div>', "Homework",
          hero=band("Homework", "Ten sets for practice. Solutions are not published."))


def build_resources():
    blocks = []
    for title, intro, items in RESOURCES:
        lis = []
        for t, p in items:
            h, ext = href(p, "resources.html")
            tag = '<span class="tag">Colab</span>' if ext else ""
            lis.append(f'<li><a href="{h}"{ext_attr(ext)}>{esc(t)}</a>{tag}</li>')
        blocks.append(f'<article class="res"><h2>{esc(title)}</h2><p>{esc(intro)}</p><ul>{"".join(lis)}</ul></article>')
    write("resources.html", f"Resources – {SHORT}", f'<div class="res-grid">{"".join(blocks)}</div>',
          "Resources", hero=band("Resources", "Guides, practice and exam prep."))


def collect_titles():
    for w in WEEKS:
        for kind, label, p in w["items"]:
            if p.endswith(".md"):
                DOC_TITLES[p] = f'Week {w["n"]}: {w["title"]}' if kind == "notes" else f'Week {w["n"]} {label}'
    for n, (topic, _, _) in HOMEWORK.items():
        DOC_TITLES[f"homework/ISYE504_HW{n}.md"] = f"Homework {n}: {topic}"
    for _, _, items in RESOURCES:
        for t, p in items:
            DOC_TITLES[p] = t
    DOC_TITLES["syllabus/ISYE504_Syllabus_Fall2026.md"] = "Syllabus"
    DOC_TITLES["project/ISYE504_Project_Requirements.md"] = "Course project"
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
