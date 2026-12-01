# ISYE 504 — Operations Research Models for ISYE Applications

## Homework 2 — Solving Linear Optimization Models in AMPL

Northern Illinois University · Fall 2026 · Dr. Ziteng Wang

*This assignment was prepared with the assistance of Claude (Anthropic). The instructor is responsible for all content and any errors.*

**Learning objective.** Take a formulation that is already written and turn it into a working AMPL model — a `.mod` file, a `.dat` file, a solve, and a correctly read answer.

---

### What is different about this assignment

Homework 1 asked you to write formulations. This one gives you the formulations. **Every problem below states the model in full: the decision variables, the objective, and every constraint.** Nothing is left for you to derive.

The work is the translation into AMPL and the correct operation of the solver. That is the whole assignment, and it is not a small thing: an incorrect index set, a parameter declared with its two indices in the wrong order, or a solution read from a model that never solved will all produce output that looks like an answer.

---

### AI use

**Permitted, and you must disclose it** per the syllabus policy — name the tool and model (for example "Gemini 3", "ChatGPT 5.2", or "Claude Sonnet 4.5") and include a sharable link to the complete chat and prompt history. A statement that you used none is also a disclosure, and is fine.

AMPL syntax is a reasonable thing to ask an AI about, and Week 3 §9 says so. Two cautions specific to this set. First, a tool given a formulation will happily return a `.mod` file that is syntactically perfect and indexed wrongly; the only defense is reading it back against the formulation printed here, declaration by declaration. Second, Problem 4 is a diagnosis, and a tool asked to "fix" a model that does not solve will usually edit the model. Read that problem carefully before you ask anything.

You remain responsible for everything you submit and you must be able to defend it in office hours without your notes.

---

### Instructions — read before you start

1. **Use the starter notebook**, `ISYE504_HW2_Starter.ipynb`. It carries the setup cells, the problem statements, and an empty cell of each kind for every problem. Work inside it.

2. **Every model is two files** — a `.mod` file for the structure and a `.dat` file for the numbers, both written with `%%writefile` and loaded with `read()` and `read_data()`. This is the convention from Week 3 and it is graded. A model with its numbers typed into the constraints earns no credit for the data portion of the problem, however correct the answer.

3. **Print `solve_result` before you print anything else**, on every problem. A model that failed will still let you print variable values.

4. **Report your answers in the result cell** provided under each problem, in the table given. The number in your result cell must be the number your notebook actually produced.

5. **The formulations use algebraic symbols; your AMPL should use words.** Each problem states its model in the notation of Week 2 — $x$, $y$ and $I$ for decisions, $c$, $a$, $b$ and so on for data — and then gives a table mapping every symbol to the name to use in AMPL. Write `var Make {p in PRODUCTS}`, not `var x {p in PRODUCTS}`, and name constraints `Capacity` and `Balance` rather than `c1` and `c2`. The translation is deliberate: algebra is compact for writing a model down, and names are what you need when the solver hands one back. Week 3 §7.2 explains why — `Balance['Q3'] cannot hold` tells you something, `c7 cannot hold` does not.

6. **Submit the notebook** — a shared link or an uploaded `.ipynb`. Before you submit, use **Runtime → Restart and run all** and confirm it runs clean from top to bottom on a fresh runtime. A notebook that only works in the order you happened to click is not a working notebook.

7. Due date posted in the course LMS.

---

## Problem 1 · Machining capacity at a contract shop

*Topic: resource allocation. Model family: Week 2 §5.1.*

Kirkland Tool & Die machines three products for hydraulic equipment builders: a **valve body**, a **manifold**, and a **coupler**. Each product passes through turning, milling, and finishing, and each consumes those departments in different proportions. Capacity is fixed for the coming week. A distributor holds a standing order for at least 150 couplers per week, which the shop honors regardless of margin.

| Product | Contribution margin (\$/unit) | Turning (h/unit) | Milling (h/unit) | Finishing (h/unit) |
|---|---|---|---|---|
| Valve body | 34 | 0.6 | 0.9 | 0.2 |
| Manifold | 58 | 1.1 | 0.7 | 0.5 |
| Coupler | 21 | 0.3 | 0.4 | 0.2 |
| **Available next week** | — | **480 h** | **470 h** | **190 h** |

**The formulation.** Let $P$ be the set of products and $D$ the set of departments.

*Data.* $c_p$ is the contribution margin on product $p$; $a_{dp}$ the hours of department $d$ consumed per unit of product $p$; $b_d$ the hours of department $d$ available next week; and $\ell_p$ the contractual floor on product $p$, zero where there is none.

*Decision.* $x_p$ = units of product $p$ produced next week.

$$\max \;\; \sum_{p \in P} c_p \, x_p$$

subject to

$$\sum_{p \in P} a_{dp} \, x_p \;\le\; b_d \qquad \text{for all } d \in D \qquad \text{(department capacity, hours)}$$

$$x_p \;\ge\; \ell_p \qquad \text{for all } p \in P \text{ with } \ell_p > 0 \qquad \text{(contract, units)}$$

$$x_p \;\ge\; 0 \qquad \text{for all } p \in P$$

**Symbols to AMPL names.** Use these names in your files.

| Symbol | AMPL | Meaning |
|---|---|---|
| $P$, $D$ | `PRODUCTS`, `DEPTS` | the two index sets |
| $c_p$ | `margin` | \$ per unit |
| $a_{dp}$ | `usage` | hours per unit, department by product |
| $b_d$ | `capacity` | hours available |
| $\ell_p$ | `minmake` | contractual floor, units |
| $x_p$ | `Make` | the decision variable |
| — | `Capacity`, `Contract` | the two constraint families |

**(a)** Write `p1.mod`. Declare both sets, all four parameters, the variable with its non-negativity as a bound, the objective, and the two constraint families. Use a conditional index on the contract constraint so that it is generated only for products that have a floor, and give `minmake` a `default` so the data file need not mention the other two products.

**(b)** *The data file `p1.dat` is given complete in the starter notebook, as a worked example of the four data patterns.* Read it against the table above and confirm every number, then state in one sentence which of the four patterns the `usage` table uses and why the row and column order in the file is not a free choice.

**(c)** Solve. Report the solve status, the objective value, the production plan, and the hours consumed in each department.

---

## Problem 2 · A dairy ration at least cost

*Topic: blending. Model family: Week 2 §5.2.*

Sandwich Feed & Grain mixes a 2,000-pound batch of dairy ration from four ingredients: shelled corn, soybean meal, dehydrated alfalfa, and a purchased mineral supplement. The finished batch must analyze **at least 16% crude protein**, **at most 9% crude fiber**, and **at least 0.6% calcium**. The mill has limited quantities of the first three ingredients on hand and can obtain at most 100 pounds of the mineral supplement before the batch is due.

| Ingredient | Cost (\$/lb) | Protein | Fiber | Calcium | Available (lb) |
|---|---|---|---|---|---|
| Shelled corn | 0.13 | 9.0% | 3.0% | 0.02% | 1,400 |
| Soybean meal | 0.29 | 47.0% | 7.0% | 0.30% | 800 |
| Dehydrated alfalfa | 0.11 | 17.0% | 28.0% | 1.30% | 900 |
| Mineral supplement | 0.42 | 0.0% | 0.0% | 30.00% | 100 |

**The formulation.** Let $I$ be the set of ingredients and $N$ the set of nutrients.

*Data.* $c_i$ is the cost per pound of ingredient $i$; $q_{ni}$ the fraction of nutrient $n$ in ingredient $i$; $s_i$ the pounds of $i$ in stock; $B$ the batch size in pounds; and $L_n$, $U_n$ the lower and upper specification limits on nutrient $n$, as fractions of the batch.

*Decision.* $x_i$ = pounds of ingredient $i$ charged into the batch.

$$\min \;\; \sum_{i \in I} c_i \, x_i$$

subject to

$$\sum_{i \in I} x_i \;=\; B \qquad \text{(batch size, an equality, pounds)}$$

$$\sum_{i \in I} q_{ni} \, x_i \;\ge\; L_n B \qquad \text{for each } n \in N \text{ with a lower limit}$$

$$\sum_{i \in I} q_{ni} \, x_i \;\le\; U_n B \qquad \text{for each } n \in N \text{ with an upper limit}$$

$$0 \;\le\; x_i \;\le\; s_i \qquad \text{for all } i \in I$$

Note that the specification constraints are written **in pounds of nutrient on both sides**, not in percent: $q_{ni}$ is a fraction, so $\sum_i q_{ni} x_i$ is pounds of nutrient, and the right-hand side must be pounds too. That is what the $B$ in $L_n B$ is doing, and it is what keeps the constraint linear.

**Symbols to AMPL names.**

| Symbol | AMPL | Meaning |
|---|---|---|
| $I$, $N$ | `INPUTS`, `NUTRIENTS` | the two index sets |
| $c_i$ | `cost` | \$ per lb |
| $q_{ni}$ | `content` | fraction of the nutrient in the ingredient, nutrient by ingredient |
| $s_i$ | `avail` | lb in stock |
| $B$ | `batch` | lb in the finished batch |
| $L_n$, $U_n$ | `minpct`, `maxpct` | specification limits, as fractions |
| $x_i$ | `Use` | the decision variable |
| — | `Batch`, `Lower`, `Upper` | the three constraint families |

**(a)** Write `p2.mod`. Put the availability limits in the variable's bounds rather than writing them as constraints. Use `default` values on `minpct` and `maxpct` so that a nutrient with only one limit needs only one entry in the data file, and use conditional indexing so that no vacuous constraint is generated.

**(b)** Write `p2.dat`. Two sets, four parameters, one of them a 3 × 4 table.

**(c)** Solve. Report the solve status, the cost of the batch, the pounds of each ingredient, and the achieved percentage of each of the three nutrients.

---

## Problem 3 · Staffing a 24-hour dispatch desk

*Topic: covering. Model family: Week 2 §5.3.*

The DeKalb County emergency dispatch center runs around the clock. The day is divided into six four-hour blocks. Every dispatcher works an eight-hour shift, which is **two consecutive blocks**, and shifts may start at the beginning of any block — including the last block of the day, in which case the shift wraps past midnight into the first block of the next day.

| Block | Hours | Dispatchers required | Cost of a shift starting here (\$) |
|---|---|---|---|
| B1 | 00:00–04:00 | 3 | 430 |
| B2 | 04:00–08:00 | 2 | 405 |
| B3 | 08:00–12:00 | 7 | 340 |
| B4 | 12:00–16:00 | 8 | 350 |
| B5 | 16:00–20:00 | 6 | 375 |
| B6 | 20:00–24:00 | 4 | 400 |

**The formulation.** Let $K$ be the ordered set of blocks, indexed by $k$.

*Data.* $d_k$ is the number of dispatchers required in block $k$; $c_k$ the cost of one dispatcher whose shift starts at block $k$.

*Decision.* $x_k$ = the number of dispatchers whose shift **starts** at block $k$. Note what this is not: it is not the number on duty during block $k$, which is a different quantity and is what the constraint below computes.

A dispatcher is on duty in block $k$ if the shift started at $k$ or at the block immediately before $k$. Writing $k^-$ for the block before $k$, with $\text{B1}^- = \text{B6}$:

$$\min \;\; \sum_{k \in K} c_k \, x_k$$

subject to

$$x_k + x_{k^-} \;\ge\; d_k \qquad \text{for all } k \in K \qquad \text{(coverage, dispatchers)}$$

$$x_k \;\ge\; 0 \qquad \text{for all } k \in K$$

**Symbols to AMPL names.**

| Symbol | AMPL | Meaning |
|---|---|---|
| $K$ | `BLOCKS` | the ordered index set |
| $d_k$ | `need` | dispatchers required in the block |
| $c_k$ | `shiftcost` | \$ for one shift starting at the block |
| $x_k$ | `Start` | the decision variable |
| $k^-$ | `prev(k, BLOCKS)`, wrapped | the block before $k$ |
| — | `Payroll`, `Cover` | the objective and the constraint family |

**(a)** Write `p3.mod`. Declare `BLOCKS` as an **ordered** set, which is what makes `prev`, `first` and `last` available. The wrap-around is the only subtlety in this problem: the block before `B1` is `B6`, and `prev(B1, BLOCKS)` does not exist. The Quick Reference Guide §1.6 covers the ordered-set functions; one clean way to write the coverage constraint is

```
subject to Cover {b in BLOCKS}:
    Start[b] + Start[if ord(b) = 1 then last(BLOCKS) else prev(b, BLOCKS)] >= need[b];
```

**(b)** Write `p3.dat`. One ordered set and two parameters.

**(c)** Solve. Report the solve status, the total cost, the number of shifts starting in each block, the total headcount, and the coverage actually achieved in each block alongside the requirement.

**A note on the answer you will get.** This model has no integrality requirement, so the solver may in principle return fractional dispatchers. With this data it does not. If it had, the honest report would be that the LP answer is a lower bound on what a real schedule costs — the reason integer models get their own two weeks later in the term.

---

## Problem 4 · A model that does not solve

*Topic: diagnosis. Week 3 §8.*

**Both files are written for you in the starter notebook. Do not rewrite them before part (b).**

Genoa Cabinet Works plans production of a single cabinet line over four quarters. Regular capacity is 1,200 units a quarter at \$260 each. Beyond that the plant subcontracts, at \$310 a unit, up to a limit set by its contract with the subcontractor. Holding inventory costs \$15 per unit per quarter, charged on what is left at the end of each quarter. The plant starts the year with 150 units on hand and must finish it with at least 100. Backorders are not allowed.

| Quarter | Q1 | Q2 | Q3 | Q4 |
|---|---|---|---|---|
| Demand (units) | 800 | 1,200 | 2,600 | 1,000 |

**The formulation.** Let $T$ be the ordered set of quarters, indexed by $t$.

*Data.* $d_t$ is the demand in quarter $t$; $r$ and $R$ the regular-time unit cost and the regular capacity per quarter; $s$ and $S$ the subcontract unit cost and the subcontract limit per quarter; $h$ the holding cost per unit per quarter; $I_0$ the starting inventory; and $E$ the minimum closing inventory.

*Decisions.* $x_t$ = units produced on regular time in quarter $t$; $y_t$ = units subcontracted in quarter $t$; $I_t$ = inventory on hand at the **end** of quarter $t$.

$$\min \;\; \sum_{t \in T} \left( r\, x_t + s\, y_t + h\, I_t \right)$$

subject to

$$I_{t-1} + x_t + y_t - d_t \;=\; I_t \qquad \text{for all } t \in T \qquad \text{(inventory balance, units)}$$

where $I_{t-1}$ is read as $I_0$ when $t$ is the first quarter, and

$$I_{|T|} \;\ge\; E, \qquad 0 \le x_t \le R, \qquad 0 \le y_t \le S, \qquad I_t \ge 0$$

**Symbols to AMPL names.**

| Symbol | AMPL | Meaning |
|---|---|---|
| $T$ | `QUARTERS` | the ordered index set |
| $d_t$ | `demand` | units demanded in the quarter |
| $r$, $R$ | `reg_cost`, `reg_cap` | regular-time \$ per unit, units per quarter |
| $s$, $S$ | `sub_cost`, `sub_cap` | subcontract \$ per unit, units per quarter |
| $h$ | `hold_cost` | \$ per unit per quarter, on closing inventory |
| $I_0$, $E$ | `inv_start`, `inv_end_min` | opening inventory, minimum closing inventory |
| $x_t$, $y_t$, $I_t$ | `Reg`, `Sub`, `Inv` | the three decision variables |
| — | `Cost`, `Balance`, `EndStock` | the objective and the two constraints |

The two files provided implement exactly this. Run them and the model does not solve.

**(a)** Run the two files as given. Report the solve status and **quote the solver's message exactly as it appears**, including the constraint it names and the numbers in it.

**(b)** Exactly one of the two files is wrong. Say which, and justify it in three or four sentences. Your justification must do two things:

- **Establish that the other file is correct.** Read the suspect declarations of `p4.mod` against the formulation printed above, and say what you checked.
- **Account for the message.** The solver names a constraint for one particular quarter. Show, with a running cumulative calculation of demand against the inventory and capacity available up to each quarter, that the quarter it names is **not** the quarter that runs out. Explain in one sentence why the solver reports the one it does, and confirm that the shortfall you compute is the same number the message reports.

**(c)** The planner has checked with the subcontractor: the contract allows **400 units a quarter**, not the figure in the file. Make the one-number repair in the file you identified in part (b), re-solve, and report the solve status, the total cost, and the full four-quarter plan — regular production, subcontracted units, and ending inventory for each quarter.

**Do not repair this by deleting or loosening a constraint.** A model that solves because a requirement was removed is not a solved model, and the plan it returns is not a plan anyone can run.

---

### Before you submit

For each of the four models:

1. **Units.** Every term in a constraint carries the same unit. Problem 2 is where this bites: pounds of nutrient on both sides, not percent.
2. **Read the `.mod` against the formulation printed here**, declaration by declaration. Index sets, index order on the two-dimensional parameters, and the sense of every inequality.
3. **Status before numbers.** Confirm that every solve cell prints `solve_result` first.
4. **Restart and run all** on a fresh runtime, top to bottom, clean.

**AI disclosure.** The last cell of the notebook is a disclosure template. Name every tool and model you used and link to the complete chat history, or state that you used none.
