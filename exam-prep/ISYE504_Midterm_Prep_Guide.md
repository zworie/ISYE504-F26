# ISYE 504: Operations Research Models for ISYE Applications — Midterm Exam Prep Guide

**Instructor:** Dr. Ziteng Wang | **Northern Illinois University** | **Fall 2026**

*This guide was prepared with the assistance of Claude (Anthropic). The instructor is responsible for all content and any errors.*

*Public edition: the practice exam, its solution key, the exam itself and the homework keys were distributed only to enrolled students and are not included in this repository. References to them below are kept as an archive of how the course ran.*

---

## Exam Logistics

- **Window:** Saturday, October 24, 2026, 9:00 am, through Sunday, October 25, 2026, 11:59 pm
- **Format:** take-home, individual
- **Tools allowed:** open everything — course notes, homework keys, books, the internet, AI assistants (Claude, ChatGPT, Gemini, etc.), with disclosure and a sharable link to the complete chat history
- **Platform:** Google Colab with AMPL and Gurobi; a starter notebook is provided for Problem 2
- **Number of problems:** 3, independent of one another, 100 points
- **Submit:** (1) one PDF or Word document with Problems 1 and 3 and the AI disclosure; (2) the completed Problem 2 notebook.

---

## Exam Structure Overview

| Problem | Topic | Focus | Points |
|:--------|:------|:------|:-------|
| 1 | LP Modeling | Formulating a linear program from a business scenario; checking a proposed plan by hand | 30 |
| 2 | Solving and Interpreting LP | Writing the `.dat` for a *given* model, solving, reading the sensitivity report, what-if questions | 40 |
| 3 | IP Modeling | Formulating an integer program with binary variables and logical conditions, including the value of every linking constant | 30 |

**Important:** Problem 2 gives its own formulation and model file. It does not depend on Problems 1 or 3.

**Not on the exam:** network models (Weeks 7–8), solving integer programs (Week 6), and the Week 4 supplemental reading.

---

## Topic-by-Topic Review

### Topic 1: Formulating Linear Programs (Week 2)

**Core concepts to review:**

- **Decision variables:** what is being decided, defined in words — the thing, the time period, the unit and the type — before any mathematics (§2.1)
- **Units:** every term in a constraint carries the unit of its right-hand side (§2.2)
- **Model families:** allocation, blending, covering, multi-period, transportation (§5), and combinations of them

**Key skills:**

- Recognizing which family a new problem belongs to, or which families it combines (§6)
- Choosing the indices a variable needs: one index, named sets, a time index, or two indices (§3)
- Writing a ratio or percentage requirement in ratio form first, then clearing the denominator (§5.2)
- Writing linking constraints that carry a quantity from one period, stage or decision to the next, such as an inventory balance (§5.4)
- Adapting a model when the business adds an option or a requirement: a new variable, its term in the objective, and the constraints it enters
- Checking a proposed plan by substituting its numbers into every constraint, one at a time

**What to practice:**

- Homework 1
- The Week 2 notes practice items

**Common pitfalls:**

- A ratio requirement written against a fixed quantity when the total is itself a decision
- Comparing a percentage with a quantity in units
- A balance or linking equation written as an inequality, or left out
- "At least" read as "at most," or the reverse
- Forgetting a requirement that appears only in the last sentence of the problem

---

### Topic 2: Solving LPs in AMPL (Week 3)

**Core concepts to review:**

- The `.mod` file holds the structure; the `.dat` file holds the numbers
- The seven steps: a fresh `AMPL()`, `read`, `read_data`, choose the solver, `solve`, **print `solve_result` first**, read results by name

**Key skills:**

- Writing a `.dat` file from tables: set members, a two-dimensional parameter table with column headings, a semicolon at the end of every statement
- A what-if as one overridden number on a fresh model, `get_parameter(...).set(...)`, never an edit to the model file

**What to practice:**

- Homework 2; the AMPL Quick Reference Guide handout

**Common pitfalls:**

- A set member spelled differently in the `.dat` than in the starter
- Reporting a number without the status line
- Reusing one `AMPL()` object across what-ifs, so an earlier override is still in force

---

### Topic 3: Sensitivity Analysis (Week 4)

**Core concepts to review:**

| Quantity | AMPL | Read it as |
|:---------|:-----|:-----------|
| Shadow price | `.dual` on a constraint | change in the objective per unit increase in the right-hand side — **with units** |
| Slack | `.slack` | unused amount, or surplus over a requirement |
| RHS range | `.down`, `.up` on a constraint | where the shadow price holds |
| Objective-coefficient range | `.down`, `.up` on a variable | where the plan holds; the objective value still moves |

**Key skills:**

- Reading the sign of a shadow price from the reading rule — the change in the objective per unit increase in the right-hand side — for "≤" and "≥" constraints, in maximization and minimization models
- Before multiplying a shadow price by a quantity, checking the quantity against the range — and naming the range end that licenses the arithmetic
- Inside an objective-coefficient range: plan unchanged, margin changes by (change in margin) × (units in the plan). Outside: re-solve

**What to practice:**

- Homework 3; the Batavia exercise (handout *Reading a Sensitivity Report*)

**Common pitfalls:**

- A shadow price stated without units, or a rate read as a total
- Multiplying past the range — the error is always optimistic (§8)
- Assuming the plan stays the same when a margin moves outside its range

---

### Topic 4: Formulating Integer Programs (Week 5)

**Core concepts to review:**

- Binary variables as switches; a sum of switches counts (§2)
- Capital budgeting (§3), covering (§4), fixed charges and linking constraints (§5), facility location (§6), rostering (§7)
- The patterns for logical conditions (§3), summarized here:

| Business rule | Constraint |
|:--------------|:-----------|
| At most / at least / exactly $k$ of a group | $\sum_{j \in G} y_j \le k$ (or $\ge$, $=$) |
| Every customer covered by at least one chosen site | $\sum_{j \in N_i} y_j \ge 1$ |
| B only if A | $y_B \le y_A$ |
| No units without a setup | $x \le M y$, with $f y$ in the objective |
| A minimum level if the activity is used | $\ell\, y \le x$ |
| A site serves only if it is open | $\sum_j x_{ij} \le u_i\, y_i$ |
| A **benefit** that requires both A and B | $w \le y_A$, $w \le y_B$ |
| A **cost** incurred if both A and B | $w \ge y_A + y_B - 1$ |

**Key skills:**

- Testing every logical constraint by substituting the case it must forbid
- Choosing the linking constant: the smallest value that can never cut off a sensible plan, traced to a demand, a capacity or a budget in the data
- Explaining what a too-small $M$ does (an invented cap, silently) and what a too-large one does (valid; weaker)

**What to practice:**

- Homework 4
- Week 5 §8.1, "Where integer formulations go wrong"

**Common pitfalls:**

- A dependency written in the wrong direction
- The benefit pattern used for a cost — the model then never pays it
- A linking constant copied from another variable or chosen as a round number
- A switch that turns something on with no cost in the objective
- A cyclic schedule cut at the boundary (§8.1)

---

## Study Strategy

### Before the Exam

1. **Work one homework problem per topic under exam conditions**, then check every step against the notes and rework every part that falls short.
2. **Explain each answer aloud** — why each variable is defined as it is, why each constraint takes its form, and which number in the output justifies each conclusion.
3. **Run a Colab notebook end to end** a few days before the window: setup cells, a `.mod` and `.dat` pair, a sensitivity solve. License or setup trouble is far easier to resolve on a weekday than late on a Saturday.
4. **Keep the Five-Minute Verification Routine card on hand.** Units, variable definitions and constraint counts catch most formulation errors.

### During the Exam

1. **Read each problem in full before writing anything.** Mark every sentence that becomes a constraint.
2. **Define the variables first.** Everything else depends on them, and undefined variables earn no credit.
3. **In Problem 2, status before numbers, units on every shadow price, and a range or a re-solve behind every conclusion.**
4. **In the plan check, go constraint by constraint** and show the arithmetic.
5. **If stuck on code, move on.** Partial credit on every part is worth more than a perfect part.

---

**Good luck on the midterm.**
