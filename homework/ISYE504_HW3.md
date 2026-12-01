# ISYE 504 — Operations Research Models for ISYE Applications

## Homework 3 — Sensitivity Analysis

Northern Illinois University · Fall 2026 · Dr. Ziteng Wang

*This assignment was prepared with the assistance of Claude (Anthropic). The instructor is responsible for all content and any errors.*

**Learning objective.** Read a solver's sensitivity report — shadow prices, right-hand-side ranges, objective-coefficient ranges and reduced costs — decide when it answers a management question, and re-solve the model when it does not.

---

### What is different about this assignment

Homework 1 graded formulation and Homework 2 graded the AMPL. This set gives you both: **the formulation is stated below and the `.mod` and `.dat` files are written for you in the starter notebook.** The work is what happens after the solve — reading the report, checking a range before using a shadow price, and re-solving when a question falls outside what the report covers.

All three problems concern one company, so the model is solved once and then questioned.

---

### AI use

**Permitted, and you must disclose it** per the syllabus policy — name the tool and model and include a sharable link to the complete chat and prompt history. A statement that you used none is also a disclosure, and is fine.

Week 4 §8 names the two ways AI tools most often go wrong on sensitivity output. Problem 3 is built on one of them. Whatever a tool tells you, the evidence graded on this set is **your notebook's output**: a range you read from the report, or a re-solve you ran.

You remain responsible for everything you submit and you must be able to defend it in office hours without your notes.

---

### Instructions — read before you start

1. **Use the starter notebook**, `ISYE504_HW3_Starter.ipynb`. It carries the setup cells, both model files, and a cell for each part. Do not edit `rochelle.mod` or `rochelle.dat`; every change in this assignment is a one-number override in Python, as in the Week 4 lab.
2. **Print `solve_result` first** on every solve.
3. **State every shadow price with its units.** "\$30" is not an answer; "\$30 per assembly hour" is.
4. **When you use a shadow price or a range to answer a question, say which number in the report licenses it.** When you re-solve instead, say why the report was not enough.
5. **Report answers in the result cells** provided. The numbers there must be the numbers your notebook produced.
6. **Submit the notebook** — a shared link or an uploaded `.ipynb`. Run **Runtime → Restart and run all** first and confirm it runs clean on a fresh runtime.
7. **100 points**: Problem 1, 40; Problem 2, 35; Problem 3, 25. Due date posted in the course LMS.

---

## The company

Rochelle Outdoor Furniture builds three cedar products — a **garden bench**, a **picnic table** and an **Adirondack chair** — and plans production one month at a time. Every unit passes through cutting, assembly and finishing, and consumes cedar lumber. Everything built in a month sells in that month.

| Product | Contribution margin (\$/unit) | Cutting (h/unit) | Assembly (h/unit) | Finishing (h/unit) | Lumber (board-ft/unit) |
|---|---|---|---|---|---|
| Garden bench | 70 | 1.0 | 2.0 | 1.0 | 20 |
| Picnic table | 115 | 2.0 | 3.0 | 2.5 | 35 |
| Adirondack chair | 45 | 0.8 | 1.5 | 1.0 | 12 |
| **Available next month** | — | **400 h** | **600 h** | **400 h** | **6,950 board-ft** |

*The company and its data are constructed for this assignment.*

**The formulation.** Let $P$ be the set of products and $R$ the set of resources.

*Data.* $c_p$ is the contribution margin on product $p$; $a_{rp}$ the amount of resource $r$ used per unit of product $p$; $b_r$ the amount of resource $r$ available next month.

*Decision.* $x_p$ = units of product $p$ built next month.

$$\max \;\; \sum_{p \in P} c_p \, x_p \qquad \text{subject to} \qquad \sum_{p \in P} a_{rp} \, x_p \;\le\; b_r \;\; \text{for all } r \in R, \qquad x_p \ge 0 \;\; \text{for all } p \in P$$

**Symbols to AMPL names.**

| Symbol | AMPL | Meaning |
|---|---|---|
| $P$, $R$ | `PRODUCTS`, `RESOURCES` | the two index sets |
| $c_p$ | `margin` | \$ per unit |
| $a_{rp}$ | `usage` | resource per unit, resource by product |
| $b_r$ | `avail` | amount available next month |
| $x_p$ | `Make` | the decision variable |
| $\pi_r$ | `Capacity.dual` | shadow price of resource $r$ |
| — | `Margin`, `Capacity` | the objective and the constraint family |

---

## Problem 1 · What is capacity worth? (40 points)

*Topic: shadow prices and right-hand-side ranging. Week 4 notes §§2–4.*

**(a) (10 pts)** Solve the model with sensitivity output turned on. Report the solve status, the monthly margin and the production plan, and complete the table in the result cell: for each of the four resources, its shadow price, its slack, and the lower and upper ends of its right-hand-side range.

**(b) (10 pts)** Name the binding resources. In one sentence each and with units, state what the assembly and finishing shadow prices mean. Then explain why the cutting and lumber shadow prices are zero, and state what the slack on each says about the value of acquiring more of it.

**(c) (10 pts)** A staffing agency offers **40 hours of assembly labor next month at \$22 an hour**. Using the report alone, decide whether Rochelle should take the offer and by how much it comes out ahead or behind. Show the arithmetic, and **state the number in the report that makes the arithmetic valid.** Then confirm by re-solving with 640 assembly hours, and report the new monthly margin.

**(d) (10 pts)** The agency will instead sell only a **block of 120 hours at \$22 an hour**. State what the report licenses you to conclude about this offer and what it does not. Re-solve with 720 assembly hours and report the solve status, the monthly margin and the production plan. Should Rochelle buy the block? In one sentence, explain why the direction of the error in $120 \times \pi_{\text{assembly}}$ could have been predicted before re-solving.

---

## Problem 2 · How sure must the margins be? (35 points)

*Topic: objective-coefficient ranging and reduced cost. Week 4 notes §5.*

**(a) (10 pts)** From the report, give the objective-coefficient range for the garden bench and for the picnic table. State in one sentence, in terms a sales manager would accept, what the bench range means — and what it does *not* mean about the monthly margin.

**(b) (15 pts)** Two proposals would change the bench margin. For each, state whether the new margin lies inside the bench range, whether the production plan changes, and what the new monthly margin is. Use the report where it is sufficient and re-solve where it is not, and say which you did.

- **(i)** A lumber surcharge lowers the bench margin to **\$65**.
- **(ii)** A price increase raises the bench margin to **\$78**, with no loss of volume.

For (ii), also state what a manager who assumed the plan stays the same would have estimated, and what the re-solved plan implies for the picnic-table line.

**(c) (10 pts)** The plan builds no Adirondack chairs. Report the chair's reduced cost and state, with units, the margin at which chairs would enter the plan. Identify the **two** places in the report where that figure appears.

---

## Problem 3 · Part C Trap — auditing an AI answer (25 points)

*Topic: using a shadow price outside its range. Week 4 notes §4.3 and §8.*

One of Rochelle's two finishers will be on leave next month, which removes **150 hours** from finishing (400 → 250). A temporary finisher would cost **\$2,400** for the month and would restore those 150 hours. The plant manager pasted the sensitivity report from Problem 1 into an AI assistant and asked whether the hire is worth it. The reply is below.

*This reply is constructed for the assignment. It is representative of what such tools commonly produce, but it is not a transcript of a specific product.*

> **Manager:** One of our finishers is out next month, so we lose 150 finishing hours. A temp would cost \$2,400 and cover all 150. Using the attached report, should we hire?
>
> **Assistant:** Good question — the sensitivity report answers it directly. Finishing has a shadow price of \$10 per hour, which is the margin each finishing hour contributes. Losing 150 hours therefore reduces monthly margin by
>
> $$150 \text{ h} \times \$10/\text{h} = \$1{,}500.$$
>
> The temp costs \$2,400, which is \$900 more than the margin the lost hours would have earned. **Recommendation: do not hire the temp.** Absorb the shortfall and let the optimizer rebalance the product mix, which will keep monthly margin near \$20,500.

**(a) (10 pts)** Identify the error. Name the number in the report that shows the assistant's calculation is not licensed, and state, before re-solving, whether the true loss is larger or smaller than \$1,500.

**(b) (10 pts)** Re-solve with 250 finishing hours. Report the solve status, the monthly margin, the production plan and the true loss against Problem 1's margin.

**(c) (5 pts)** In two or three sentences addressed to the plant manager, give the corrected recommendation and the net monthly effect of following it.

---

### Before you submit

1. **Status before numbers** on every solve.
2. **Units** on every shadow price.
3. **A range or a re-solve behind every conclusion** — and a sentence saying which.
4. **Restart and run all** on a fresh runtime, top to bottom, clean.

**AI disclosure.** The last cell of the notebook is a disclosure template. Name every tool and model you used and link to the complete chat history, or state that you used none.
