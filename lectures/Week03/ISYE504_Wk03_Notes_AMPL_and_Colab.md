# ISYE 504: Operations Research Models for ISYE Applications — Lecture Notes

## Week 3: Writing and Solving Models in AMPL

**Northern Illinois University — Department of Industrial & Systems Engineering** | Fall 2026

**Instructor:** Dr. Ziteng Wang | **Week of:** September 7, 2026 | **Reading:** these notes, then the lab notebook.

**Learning objective:** Write a linear optimization model as an AMPL `.mod` file and its data as a `.dat` file, run both in Google Colab, and read the solver's answer.

*This lecture note was prepared with the assistance of Claude (Anthropic). The instructor is responsible for all content and any errors. Every figure and every error message reproduced below was produced by AMPL with Gurobi.*

---

## 1  Why a Modeling Language

Week 2 ended with five formulations and no way to solve any of them. A three-product model has an answer that can be found by hand with effort; the same model with three hundred products has an answer that cannot. Closing that gap is the entire subject of this week, and the gap is closed by software rather than by mathematics.

There are three common ways to put a linear program into a computer, and they differ in what the human writes down.

| Route | What is typed | Where it breaks down |
|---|---|---|
| **Spreadsheet** (Excel Solver) | Cells, one row per constraint, ranges selected by mouse | The formulation is invisible. A model of any size becomes a grid nobody can audit, and a change in problem size means rebuilding the sheet. |
| **Python library** (PuLP, SciPy) | Loops in Python that assemble coefficients | The formulation is mixed into program logic. The model exists only as the result of running code. |
| **Modeling language** (AMPL, GAMS, Pyomo) | The formulation itself, in near-algebraic notation | Another syntax to learn. |

This course uses the third route. The argument for it is narrow and worth stating precisely: **in a modeling language, the thing typed on the screen is the formulation, not a program that builds the formulation.** The line

```
subject to Capacity {d in DEPARTMENTS}:
    sum {p in PRODUCTS} usage[d,p] * Make[p] <= capacity[d];
```

is the constraint from Week 2 §5.1 with the summation sign spelled `sum` and the subscripts moved into brackets. Nothing has been translated, and there is consequently nothing to mistranslate. A colleague who knows the algebra but not the software can read that line and tell whether it is right, which is a property no spreadsheet and no assembly loop has.

### 1.1  AMPL is a language; Gurobi is the engine

Two pieces of software do two different jobs, and conflating them is the most common early confusion.

**AMPL** — *A Mathematical Programming Language* — reads a formulation and a set of numbers and produces a precise statement of the optimization problem. It does not search for an answer.

**Gurobi** is a *solver*. It receives the problem AMPL produced, searches, and returns a solution. It has no idea what a mounting bracket is; it sees coefficients.

The practical consequence is that the solver can be exchanged without touching the model. One line selects Gurobi; changing that line to `highs` runs the identical formulation on an open-source solver. Model files written this semester will still run in five years against solvers that do not yet exist. The separation also localizes failure: a message about a missing semicolon comes from AMPL and concerns writing, while a message that a problem is infeasible comes from the solver and concerns the model's content. Section 8 makes that distinction operational.

---

## 2  The Toolchain in Colab

Google Colab runs Python in a browser on a machine Google provides. Nothing is installed locally, which is why this course uses it: a class of working professionals on employer-managed laptops cannot be asked to install optimization software.

The cost of that convenience is that **the machine is temporary.** Colab hands out a fresh, empty computer, and reclaims it after a period of inactivity. Every notebook therefore installs what it needs at the top, every time. A notebook that ran yesterday and fails this morning has almost always lost its machine overnight, and the repair is to run the setup cells again.

### 2.1  The two setup cells

```python
%pip install -q amplpy
```

`amplpy` is the bridge that lets Python issue commands to AMPL. The `-q` suppresses several hundred lines of installation log.

```python
from amplpy import AMPL, ampl_notebook

ampl = ampl_notebook(
    modules=["gurobi"],
    license_uuid="YOUR-AMPL-LICENSE-UUID",
)
```

Three things happen in that call. `modules=["gurobi"]` downloads the Gurobi solver onto the temporary machine. `license_uuid` activates an AMPL license. In Fall 2026 the class used a course license that removed the size limits of the free Community Edition. That license is not distributed with this public edition; readers supply the UUID of their own license (see the repository README). The `AMPL` name imported on the first line is the object every model is built from, beginning in §6.

In every notebook of this public edition the license line reads `YOUR-AMPL-LICENSE-UUID`, to be replaced with the UUID of the reader's own license.

### 2.2  When setup fails

Three failures account for nearly all of them.

| Symptom | Cause | Repair |
|---|---|---|
| `ModuleNotFoundError: No module named 'amplpy'` | The install cell was skipped, or the machine was reclaimed | Run the install cell, then the setup cell |
| The install cell succeeds but the import still fails | The Python session predates the install | **Runtime → Restart session**, then run both cells once each |
| A licensing or activation error | The license UUID is missing or mistyped, or the network call failed | Check the UUID against your AMPL account and rerun |

A notebook whose setup cell has not printed a success message will fail at every cell below it, and the messages produced there will describe the wrong problem.

---

## 3  Writing the Model: the `.mod` File

An AMPL model file contains five kinds of declaration, in the order a reader would want them.

| Declaration | Keyword | Declares |
|---|---|---|
| Set | `set` | An index set — the things a subscript ranges over |
| Parameter | `param` | Data: a number, or a table of numbers indexed by sets |
| Variable | `var` | A quantity the solver chooses |
| Objective | `maximize` / `minimize` | What is optimized |
| Constraint | `subject to` | What must hold |

Note what a `.mod` file does *not* contain: numbers. It declares that a margin exists for every product without saying what any margin is. That absence is the point, and §5.3 returns to it.

### 3.1  The Kishwaukee model in AMPL

The model is Week 2 §5.1 unchanged. Kishwaukee Fabrication makes a mounting bracket, a pump housing, and a drive frame; each consumes machining, welding, and inspection hours; capacity is fixed for the week; and a standing contract requires at least 120 brackets. In algebra, with products $P$ and departments $D$:

$$\max \sum_{p \in P} c_p \, x_p \qquad \text{subject to} \qquad \sum_{p \in P} a_{dp}\, x_p \le b_d \;\;\text{for all } d \in D$$

where $c_p$ is the margin on product $p$, $a_{dp}$ the hours of department $d$ per unit of $p$, $b_d$ the hours available, and $x_p$ the units produced. The `.mod` file below calls these `margin`, `usage`, `capacity` and `Make`. **The mathematics uses letters and the model file uses words, and that is deliberate:** letters are compact for writing a formulation down, and names are what the solver prints back — §8.3 shows a message naming `Capacity['machining']`, which is a diagnosis, where `c2` would be a scavenger hunt.

In AMPL, saved as `allocation.mod`:

```
# Kishwaukee Fabrication - resource allocation (Week 2, section 5.1)

# --- SETS ---
set PRODUCTS;
set DEPARTMENTS;

# --- PARAMETERS ---
param margin       {PRODUCTS};                 # $ per unit
param usage        {DEPARTMENTS, PRODUCTS};    # hours per unit
param capacity     {DEPARTMENTS};              # hours available
param contract_min {PRODUCTS} default 0;       # contractual floor, units

# --- DECISION VARIABLES ---
var Make {p in PRODUCTS} >= 0;                 # units produced next week

# --- OBJECTIVE ---
maximize Margin:
    sum {p in PRODUCTS} margin[p] * Make[p];

# --- CONSTRAINTS ---
subject to Capacity {d in DEPARTMENTS}:
    sum {p in PRODUCTS} usage[d,p] * Make[p] <= capacity[d];

subject to Contract {p in PRODUCTS: contract_min[p] > 0}:
    Make[p] >= contract_min[p];
```

Six features of that file carry the week's syntax.

**Braces hold indices, brackets hold subscripts.** `param margin {PRODUCTS}` declares one margin per product; `margin[p]` is the margin of a particular product. Braces say *what the family ranges over*, brackets *select one member*. The two are never interchangeable.

**A two-dimensional parameter takes two sets.** `param usage {DEPARTMENTS, PRODUCTS}` is the coefficient table of Week 2, read as `usage[d,p]` — hours of department $d$ per unit of product $p$. Index order is fixed at declaration and every later reference must match it.

**`sum {p in PRODUCTS}` is the summation sign of Week 2 §3.2**, with the index written where the algebra puts it underneath.

**The free index makes a family of constraints.** `subject to Capacity {d in DEPARTMENTS}` is the construction of Week 2 §3.3: one constraint written once, generated once per department. Three departments produce three constraints, named `Capacity['machining']`, `Capacity['welding']`, and `Capacity['inspection']`. Those names appear verbatim in the solver's messages, which is why constraints should be named for what they restrict.

**A colon inside the braces filters the family.** `{p in PRODUCTS: contract_min[p] > 0}` generates a contract constraint only for products that actually have one — here, one constraint, for brackets. Without the filter, AMPL would write a redundant `Make[p] >= 0` for the other two.

**`default 0` supplies a value where the data file is silent.** The data file names a floor for brackets and says nothing about housings or frames; `default 0` prevents that silence from being an error.

**Non-negativity is a bound, not a constraint.** `var Make {p in PRODUCTS} >= 0` attaches $x_p \ge 0$ to the variable declaration. Solvers handle bounds more efficiently than constraints, and the model reads better.

---

## 4  Writing the Data: the `.dat` File

The data file supplies exactly what the model file left undefined: the members of each set, and a value for each parameter.

```
set PRODUCTS    := bracket housing frame;
set DEPARTMENTS := machining welding inspection;

param margin :=
    bracket    20
    housing    42
    frame      90;

param usage :        bracket  housing  frame :=
    machining          0.5      0.8      2.0
    welding            0.2      0.6      1.0
    inspection         0.1      0.2      0.5;

param capacity :=
    machining         340
    welding           190
    inspection         80;

param contract_min :=
    bracket           120;
```

Four patterns cover almost every data file in this course, and all four appear above.

**Set members** are listed after `:=`, separated by spaces. The names become the subscripts, and they must match the model file's spelling exactly. `bracket` and `Bracket` are two different products as far as AMPL is concerned.

**A one-dimensional parameter** is a list of member–value pairs. Whitespace and line breaks are free; the alignment above is for human readers.

**A two-dimensional parameter** is a table. The colon after the parameter name introduces the column headings, `:=` closes them, and each following row begins with its row label. In `param usage {DEPARTMENTS, PRODUCTS}` the first index is the row and the second the column, matching the declaration order.

**A partially specified parameter** lists only the members that have values, provided the model declared a `default`.

Every declaration ends in a semicolon, in both files. A missing one is the most common error in either, and §8.1 shows what AMPL says about it.

The AMPL Quick Reference Guide in the Handouts folder covers these patterns in more detail in its §2, including sets of pairs and several parameters sharing one table.

### 4.1  `%%writefile`, because Colab has no file browser

`allocation.mod` and `allocation.dat` are files, and a Colab notebook offers no convenient way to create one. The `%%writefile` magic solves this: placed as the first line of a cell, it writes the rest of that cell to a file on the temporary machine.

```
%%writefile allocation.mod
set PRODUCTS;
...
```

Running the cell prints `Writing allocation.mod` and produces the file. The cell's contents are not Python and are not executed — they are text on their way to disk, which is why a `.mod` file inside a notebook needs no quotation marks and no escaping.

This is Colab mechanics rather than AMPL, and it is the convention for every notebook in this course. Its side benefit is that the model and data files stay visible in the notebook, where they can be read and edited like any other cell.

---

## 5  Two Routes into AMPL

There is a second way to give AMPL a model, and it should be recognized because most examples on the internet use it.

### 5.1  Inline, with `ampl.eval`

`ampl.eval` passes model text to AMPL as a Python string, with no file involved:

```python
m = AMPL()
m.eval(r"""
var Bracket >= 0;
var Housing >= 0;
var Frame   >= 0;

maximize Margin:
    20*Bracket + 42*Housing + 90*Frame;

subject to Machining:  0.5*Bracket + 0.8*Housing + 2.0*Frame <= 340;
subject to Welding:    0.2*Bracket + 0.6*Housing + 1.0*Frame <= 190;
subject to Inspection: 0.1*Bracket + 0.2*Housing + 0.5*Frame <=  80;
subject to Contract:   Bracket >= 120;
""")
```

This is the whole model in one cell, with no sets, no parameters, and no data file. It solves, and it returns \$15,700 — the Week 2 answer. For a three-variable model demonstrated once, it is hard to beat.

Two properties are worth naming. Data and structure are fused: the number 340 appears inside the constraint, so a change in capacity is an edit to the model. And the model has no index sets, so a fourth product means three new lines and four edited constraints rather than a new column of data.

### 5.2  Separated, with `.mod` and `.dat`

The same model in the form of §3 and §4 is loaded in two calls:

```python
m = AMPL()
m.read("allocation.mod")        # the structure
m.read_data("allocation.dat")   # the numbers
```

### 5.3  Why this course separates them

**A model written once runs on many datasets.** This is the practical argument and it dominates the others. Kishwaukee's formulation does not change from week to week; its capacities, margins, and contracts do. With the files separate, next week is a new `.dat` and an unchanged `.mod`. The lab demonstrates this with a fourth product, added to the data file alone: the model file is not opened, and the new product appears in the answer.

**The model file is reviewable.** A `.mod` file is a page of near-algebra that a colleague, an auditor, or the student's future self can read against the written formulation. A model fused with its data is a page of arithmetic, and errors hide in arithmetic.

**Errors acquire an address.** AMPL reports problems by file name and line number. When structure and data live in separate files, the report already says which kind of problem it is.

**Which file had to change is a diagnosis.** This is the argument that becomes important in Week 4. A production plan that comes back infeasible because demand exceeds capacity is a *data* problem — the numbers describe a situation with no solution — and the repair belongs in the `.dat` file. A plan that comes back infeasible because a constraint was written backwards is a *model* problem. The two look identical in a fused model. Kept apart, the question "which file did I have to edit?" answers itself, and an answer of "the wrong one" is a warning that the diagnosis was wrong.

**It is how the tool is used in practice.** Production optimization systems refresh data hourly against a model that changes once a quarter.

The honest cost is two extra cells and a `%%writefile` line. For a three-variable illustration, `ampl.eval` is genuinely simpler, and it appears once in the lab for that reason. Every graded model in this course is written as `.mod` plus `.dat`.

---

## 6  Loading and Solving: Seven Steps

Every model in this course is solved by the same seven steps, in the same order.

| Step | Code | What it does |
|---|---|---|
| 1 | `m = AMPL()` | Create an empty model |
| 2 | `m.read("allocation.mod")` | Read the structure |
| 3 | `m.read_data("allocation.dat")` | Read the numbers |
| 4 | `m.option["solver"] = "gurobi"` | Choose the engine |
| 5 | `m.solve()` | Solve |
| 6 | `m.get_value("solve_result")` | Read the **status**, before anything else |
| 7 | `m.get_value(...)`, `m.get_data(...)` | Read the objective and the plan, by name |

Steps 2 and 3 are separate calls to separate methods: `read` for structure, `read_data` for numbers. Reversing them, or omitting one, produces the error in §8.2.

**Each model gets a fresh `AMPL()` object.** Reusing one object across two models leaves the first model's declarations in place, and the second model's failures then describe entities that are not in its file. Step 1 is repeated in full for every model in this course.

---

## 7  Reading the Answer

### 7.1  The status comes first

```python
print("STATUS:", m.get_value("solve_result"))
```

`solve_result` is a short string reporting what happened. The three that matter this week are `solved`, `infeasible`, and `unbounded`.

Reading it first is a discipline, not a formality. **A model that fails still holds numbers, and printing them without checking the status is the single most expensive habit available in this course.** The infeasible model in §8.3 reports an objective of \$0 and a plan of zero units for every product. Nothing about those figures announces that they are residue from an abandoned search.

### 7.2  Everything else is requested by name

```python
print("Margin =", m.get_value("Margin"))
print(m.get_data("Make").to_pandas())
```

`get_value` returns one number — the objective, or a scalar. `get_data` returns a family of values, and `.to_pandas()` turns it into a table for display.

There is no command that prints "the results," and this is deliberate. The names passed to `get_value` and `get_data` are the names declared in the `.mod` file: `Margin` because the objective was named `Margin`, `Make` because the variable was named `Make`. Requesting `Profit` from this model raises `TypeError: The expression does not evaluate to a value`, which is AMPL reporting that nothing by that name was ever declared. Reading a solution therefore requires knowing what is in one's own model file — a small enforced discipline, and the reason models should be named for what they mean.

### 7.3  The answer, and what a new dataset does to it

```
STATUS: solved
Margin = 15700.0

         Make
bracket  200.0
frame     60.0
housing  150.0
```

Two hundred brackets, 150 housings, 60 frames, \$15,700 a week — the Week 2 figure, now produced by the solver rather than asserted. All three departments are fully used; the contract floor of 120 brackets is not binding, since the plan makes 200 anyway.

Now suppose Kishwaukee is asked to quote a fourth part, a valve body: \$56 margin, 1.2 machining hours, 0.7 welding hours, 0.2 inspection hours. A second data file adds a member to `PRODUCTS`, a row to `margin`, and a column to `usage`. **The model file is not opened.** The answer:

| | Brackets | Housings | Frames | Valves | Total margin |
|---|---|---|---|---|---|
| Three products | 200 | 150 | 60 | — | \$15,700 |
| Four products | 120 | 120 | 80 | 20 | \$15,760 |

The result is worth more attention than the mechanics that produced it. Adding a profitable new part is worth \$60 a week, roughly four tenths of one percent, because the shop's capacity has not changed and the valve can only be made by displacing something else. Bracket production falls to 120 — exactly the contract floor — so the standing agreement that cost nothing under the old product line has become the binding restriction under the new one. Neither outcome is visible in the input data, and both changed a business conclusion.

---

## 8  When It Does Not Run

Failures fall into three families, distinguished by which piece of software is complaining.

### 8.1  AMPL cannot read the model

Removing the semicolon from the end of a `param` line produces:

```
broken1.mod
line 3 offset 38
syntax error
context:   >>> var  <<< Make {p in PRODUCTS} >= 0;
```

Three things are worth noting. The file and line are named. The `>>>` markers point at the token AMPL was reading when it gave up. And **the reported line is 3, while the missing semicolon is on line 2** — AMPL continued reading the unterminated declaration until the next word made no sense. A syntax error reported on one line is very often a punctuation error on the line above it.

Nothing has been solved at this point. The solver has not been involved.

### 8.2  AMPL read the model but has no data

Omitting `read_data` and solving anyway:

```
Error executing "solve" command:
error processing var Make[...]:
	no data for set PRODUCTS
```

`solve_result` then reads `?`, which is not one of the three statuses of §7.1 — it means no solve took place. The message names the missing set precisely.

### 8.3  The solver returned no plan

Raising the contract floor from 120 to 700 brackets in the data file makes the plan impossible: 700 brackets alone require 350 machining hours against 340 available.

```
presolve: constraint Capacity['machining'] cannot hold:
	body <= 340 cannot be >= 350; difference = -10

STATUS: infeasible
Margin reported: 0
```

The message names the constraint by the label from the model file, gives both sides, and quantifies the shortfall at 10 hours. **`infeasible` is a statement about the numbers, not about the software** — no plan satisfies every requirement, and the repair is a business decision about which requirement gives way.

The opposite failure appears when a restriction is missing. Deleting the `Capacity` constraint from the model file leaves nothing to stop production, and the solver reports `unbounded`: profit grows without limit. An unbounded maximization is almost always a forgotten constraint, since no real shop earns unlimited margin.

### 8.4  Triage

Three questions, in order.

1. **Did AMPL report a file and a line?** Then it is a writing error. Fix the file, starting one line above the reported line.
2. **Did AMPL name a missing set or parameter?** Then structure and data disagree — a skipped `read_data`, a misspelled member, or a parameter the data file never gave a value.
3. **Did the solver return `infeasible` or `unbounded`?** Then the model was read successfully and describes a situation that has no best answer. This is a modeling question, and the message names the constraint to begin with.

---

## 9  AMPL Syntax and AI Tools

AMPL syntax is exactly the kind of task the course's Pilot-and-Autopilot framing anticipates. A language model has read a great deal of AMPL and is reliable on mechanics: what punctuates a two-dimensional parameter table, why a set is empty, what a particular syntax error means. Asking one is faster than searching, and it is an expected use of AI in this course.

The failure to plan for is different in kind. Given a problem description in English, these tools produce a fluent, well-formatted, plausible `.mod` file **whose constraints may not be the constraints described.** The syntax will be correct; the model may not be the right model. It solves, it returns a number, and the number is wrong in a way no amount of checking the output can reveal.

The defense is the Five-Minute Verification Routine from Week 1, and this week supplies its first real target. Read the generated `.mod` file against the written formulation, declaration by declaration: units on every parameter, one constraint per line of the formulation, senses of the inequalities, and the index sets each constraint ranges over. Approve nothing that has not been read.

The lab's closing exercise asks for exactly this, on a model deliberately chosen to make the error easy to miss. As always in this course, AI use is disclosed: name the tool, state what was asked, and keep a sharable link to the conversation.

---

## 10  Summary — the Vocabulary of Week 3

| Term | Meaning |
|---|---|
| **Modeling language** | Software in which the formulation itself is typed. AMPL is one. |
| **Solver** | Software that searches for the answer. Gurobi is one; it is selected, not written to. |
| **`.mod` file** | Structure: sets, parameters, variables, objective, constraints. Contains no numbers. |
| **`.dat` file** | Numbers: set members and parameter values. |
| **`set`** | An index set — what a subscript ranges over. |
| **`param`** | Data declared in the model, valued in the data file. |
| **`var`** | A quantity the solver chooses. Bounds attach here. |
| **Free index** | `{d in DEPARTMENTS}` after a constraint name: one constraint per member. |
| **Conditional index** | `{p in P: condition}`: generates only where the condition holds. |
| **`default`** | A parameter value used where the data file is silent. |
| **`%%writefile`** | Colab magic that writes a cell's contents to a file. |
| **`ampl.eval`** | Passing model text as a string instead of a file. Used once, in the lab. |
| **`solve_result`** | The status. `solved`, `infeasible`, `unbounded`, or `?`. Read first, always. |
| **`get_value` / `get_data`** | Reading one number, or a family of them, by its declared name. |

The seven steps of §6 are the week's operational content, and the discipline that matters most is step 6 before step 7.

---

## Practice — Before the Lab

1. In `allocation.mod`, `usage` is declared `{DEPARTMENTS, PRODUCTS}`. State what would go wrong if the data file's table were written with products as rows and departments as columns, and say whether AMPL would report an error or simply solve the wrong model.

2. The `Contract` constraint is written `{p in PRODUCTS: contract_min[p] > 0}`. Describe what the model would contain if the filter were dropped, and explain why the answer would nevertheless be unchanged.

3. Kishwaukee wins a second contract requiring at least 40 drive frames a week. State which file changes, and how many lines of it.

4. A classmate reports that their model solved and returned an objective of \$0 with every variable at zero. Give the two questions to ask before looking at anything else.

5. Explain, in two sentences and without using the word "reusable," why this course writes the model and the data in separate files.

---

## Sources and References

These notes were prepared with the assistance of Claude (Anthropic) and draw on the instructor's own ISYE 671 (Spring 2026) course materials, re-leveled for this course. No passage is copied from a textbook; the wording is original. The subject matter is standard operations research, and the optional reference texts treat it at the locations listed below. None is required reading.

**Where the reference texts treat this material.**

- Computer solution of optimization models and AMPL: Rardin, §2.8.

**Specific results, methods, data and tools.**

- **AMPL** is the modeling language of Fourer, Gay & Kernighan (2003); the Python interface `amplpy` is documented by AMPL Optimization Inc.
- **Gurobi** is a commercial solver from Gurobi Optimization, LLC.
- **Google Colaboratory (Colab)** is a hosted notebook service of Google LLC.
- The Kishwaukee Fabrication model is the Week 2 allocation example; its data are constructed for teaching.

**References.**

- Fourer, R., Gay, D. M., & Kernighan, B. W. (2003). *AMPL: A Modeling Language for Mathematical Programming* (2nd ed.). Duxbury / Brooks–Cole.
- AMPL Optimization Inc. *amplpy: Python API for AMPL* (documentation). https://amplpy.ampl.com
- Gurobi Optimization, LLC. *Gurobi Optimizer Reference Manual.* https://www.gurobi.com
- Google LLC. *Google Colaboratory.* https://colab.research.google.com
- Rardin, R. L. (2017). *Optimization in Operations Research* (2nd ed.). Pearson.
