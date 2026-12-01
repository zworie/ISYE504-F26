# ISYE 504 — Operations Research Models for ISYE Applications

## Homework 5 — Solving Integer Models

Northern Illinois University · Fall 2026 · Dr. Ziteng Wang

*This assignment was prepared with the assistance of Claude (Anthropic). The instructor is responsible for all content and any errors.*

**Learning objective.** Solve an integer model to a stated tolerance or time limit, read the status, incumbent, bound and gap that the solver returns, state what each result guarantees, and judge whether a result is good enough for the decision it supports.

---

### What is different about this assignment

Homework 4 graded integer formulation. This set gives the formulation and both AMPL files; **the work is what happens after the solve.** Every number you report must be one your notebook printed. The model is solved several times with different stopping rules, and the questions concern what each result does and does not establish.

All three problems concern one company, so the model is built once and then questioned.

---

### AI use

**Permitted, and you must disclose it** per the syllabus policy — name the tool and model and include a sharable link to the complete chat and prompt history. A statement that you used none is also a disclosure, and is fine.

Week 6 notes §2.1 and §4.3 explain what the bound is and what it is not. Problem 3 is built on a misreading of it. Whatever a tool tells you, the evidence graded on this set is **your notebook's output** and your reasoning from it.

You remain responsible for everything you submit and you must be able to defend it in office hours without your notes.

---

### Instructions — read before you start

1. **Use the starter notebook**, `ISYE504_HW5_Starter.ipynb`. It carries the setup cells, `capital.mod`, the cell that writes `capital.dat`, and a cell for each part. Do not edit `capital.mod` or the data cell.
2. **Print `solve_result` first** on every solve, and accept either `solved` or `limit` before reading the plan (Week 6 lab, Part 4).
3. **Report every result with its status, its setting and its gap.** "NPV \$17.5 million" is not an answer; "status `solved` at `mipgap=0.01`, NPV \$17,500K, gap 0.99%" is.
4. **State every guarantee in dollars**, not only as a percentage.
5. **Report answers in the result cells** provided. The numbers there must be the numbers your notebook produced. Times, and results from a run stopped by `timelim`, will differ from computer to computer; that is expected.
6. **Submit the notebook** — a shared link or an uploaded `.ipynb`. Run **Runtime → Restart and run all** first and confirm it runs clean on a fresh runtime. The full notebook takes about two minutes to run, most of it in the `timelim=60` run.
7. **100 points**: Problem 1, 45; Problem 2, 30; Problem 3, 25. Due date posted in the course LMS.

---

## The company

Marengo Controls (Week 5 §3) is planning its capital program for 2027–2031. Engineering and finance have screened **150 candidate projects**. Each is funded in full or not at all, requires a known spend in each of the five years, and returns a known net present value. Each year's spending is capped by the board.

| | |
|---|---|
| Projects | 150, labeled P001–P150 |
| NPV per project | \$108K to \$500K; \$48.5 million if every project were funded |
| Annual spend per project | \$20K to \$298K in each year |
| Annual budget | \$7.97 million to \$8.69 million, about 35% of what funding every project would require |

All figures are in thousands of dollars. The data are written by a cell in the starter notebook from a fixed recipe, as in the Week 6 lab, so every student has the same file.

*The company and its data are constructed for this assignment.*

**The formulation.** Let $P$ be the set of projects and $T$ the set of years.

*Data.* $v_p$ is the NPV of project $p$; $a_{pt}$ the spend project $p$ requires in year $t$; $b_t$ the budget for year $t$.

*Decision.* $x_p = 1$ if project $p$ is funded, 0 if not.

$$\max \;\; \sum_{p \in P} v_p \, x_p \qquad \text{subject to} \qquad \sum_{p \in P} a_{pt} \, x_p \;\le\; b_t \;\; \text{for all } t \in T, \qquad x_p \in \{0, 1\} \;\; \text{for all } p \in P$$

**Symbols to AMPL names.**

| Symbol | AMPL | Meaning |
|---|---|---|
| $P$, $T$ | `PROJECTS`, `YEARS` | the two index sets |
| $v_p$ | `npv` | \$K |
| $a_{pt}$ | `spend` | \$K, project by year |
| $b_t$ | `budget` | \$K per year |
| $x_p$ | `Fund` | the decision variable |
| — | `TotalNPV`, `Budget` | the objective and the constraint family |

This is a **maximization** model. The bound is therefore *above* the incumbent, and a guarantee is a statement about how much NPV the portfolio in hand might be leaving on the table (Week 6 notes §2.1).

Every NPV is a whole number of thousands of dollars, so Gurobi rounds the bound down to a whole number. The bound reported for the integer model (for example, 17,674) can therefore sit slightly below the relaxation value (17,674.65). Both are valid ceilings; the lower one is the tighter.

---

## Problem 1 · Three stopping rules (45 points)

*Topic: relaxation, incumbent, bound, gap, and the `solved` / `limit` status. Week 6 notes §§2, 4, 5.*

**(a) (5 pts)** Solve the LP relaxation. Report its value and state in one sentence what it guarantees about every portfolio Marengo could fund.

**(b) (20 pts)** Solve the integer model three times, with `mipgap=0.05`, `mipgap=0.01` and `timelim=60`, each with `mip:bestbound=1 return_mipgap=3`. Complete the result table: status, solve time, total NPV, bound, the solver's gap, and the number of projects funded.

**(c) (15 pts)** For each of the three runs, compute the gap **by hand** from the NPV and the bound, and confirm it agrees with the solver's figure. Then state, in dollars, the most NPV that each run's portfolio could be leaving on the table.

**(d) (5 pts)** List the projects funded by the `timelim=60` portfolio and not by the 5% portfolio, and the projects funded by the 5% portfolio and not by the `timelim=60` one. In one sentence, say what this shows about how much a 5% answer reveals about *which* projects belong in the best portfolio.

---

## Problem 2 · Is it good enough? (30 points)

*Topic: choosing and reporting a tolerance. Week 6 notes §6.*

Marengo's chief financial officer writes:

> *Finance tells me our NPV estimates are good to about plus or minus 10%. I have the portfolio from your one-minute run. Is it good enough to take to the board on Thursday, or should we be buying more computing time? I need one paragraph I can forward.*

Write the paragraph, in **no more than 200 words**, addressed to the CFO. It must

- state the recommended portfolio's total NPV, the status and setting of the run that produced it, and the bound, with the guarantee in dollars;
- answer the question asked, with a reason drawn from notes §6.1 — in particular, address the CFO's comparison between the 10% estimating error and the gap;
- name one thing the result does **not** establish that a board member might assume it does.


---

## Problem 3 · Part C Trap — auditing an AI summary (25 points)

*Topic: what the bound does and does not say. Week 6 notes §2.1, §4.3 and §7.1, check 6.*

A colleague in finance ran the model with `mipgap=0.05`, printed the status, NPV, bound and gap, pasted the output into an AI assistant, and asked for a summary for the board. The output and the reply are below.

*This exchange is constructed for the assignment. It is representative of what such tools can produce, but it is not a transcript of a specific product.*

> **Output pasted by the colleague:**
> ```
> mipgap=0.05 -> STATUS: solved  | Gurobi 13.0.3: optimal solution; objective 17240
> NPV      $17,240.0K
> Bound    $17,674.00K
> Gap      2.5174%
> Funded   54 projects
> ```
>
> **Assistant:** The solver stopped at its 5% tolerance, so this portfolio is not necessarily the best one: it is worth \$17.24 million, with a gap of 2.5% to the bound. The bound of \$17.674 million is the NPV of the optimal capital program — it is what the best portfolio is worth. Running the solver to completion will therefore add exactly \$434,000, the difference between the two, and the board can be told to expect a final program worth \$17.67 million.

The reply gets the meaning of `solved` right. It goes wrong elsewhere.

**(a) (10 pts)** Identify the two claims in the reply that are false. For each, quote the claim and explain, using notes §2.1 and §4.3, why the bound does not support it.

**(b) (10 pts)** Use your own Problem 1 runs as evidence. (i) Show from the bound reported by your `timelim=60` run that no portfolio can be worth \$17.674 million. (ii) State how much NPV your `timelim=60` portfolio actually adds over the colleague's \$17,240K, and whether that figure could have been predicted from the 5% run's output alone.

**(c) (5 pts)** Rewrite the assistant's summary correctly for the board, in **no more than three sentences**, following the reporting form at the end of notes §6.1.

---

### Before you submit

1. **Status before numbers** on every solve, and `limit` accepted where it occurs.
2. **Setting and gap** beside every NPV you report.
3. **Guarantees in dollars.**
4. **Restart and run all** on a fresh runtime, top to bottom, clean.

**AI disclosure.** The last cell of the notebook is a disclosure template. Name every tool and model you used and link to the complete chat history, or state that you used none.
