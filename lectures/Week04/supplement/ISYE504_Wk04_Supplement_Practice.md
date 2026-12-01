# ISYE 504 — Operations Research Models for ISYE Applications

## Week 4 Supplemental Practice — Linear Programs That Do Not Look Linear

Northern Illinois University · Fall 2026 · Dr. Ziteng Wang

*This assignment was prepared with the assistance of Claude (Anthropic). The instructor is responsible for all content and any errors.*

**Learning objective.** Write a ratio requirement and a multi-month cash balance as linear constraints, solve them, and check the translation.

**Status.** Optional and ungraded. These two problems accompany the supplemental reading *Four Linear Programs That Do Not Look Linear* (`ISYE504_Wk04_Supplement_Advanced_LP_Models.md`) and its lab. Neither the reading nor these problems is assessed in homework or exams.

---

### Working the problems

1. **Use the starter notebook**, `ISYE504_Wk04_Supplement_Practice_Starter.ipynb`. It carries the setup cells, the model files and a cell for each part.
2. In `waterman.mod` and `maple.mod`, **edit only the lines marked `# TODO`**; Problem 1(c) calls for two further model files. Neither `.dat` file is edited.
3. **Print `solve_result` first** on every solve.
4. **Show the step** between each requirement as stated and its linear form.

**AI use.** Permitted. The supplemental reading, §6, names the ways AI tools most often go wrong on these translations; Problems 1(d) and 2(d) are built on them.

---

*The companies and data are constructed for this course.*

## Problem 1 · Two requirements stated as ratios

*Topic: ratio constraints and their denominators. Supplemental reading, §3.*

Waterman Pump needs **8,000 good impellers** next month. Defective impellers are scrapped on receipt, so Waterman must buy more than 8,000. Four suppliers can provide them:

| Supplier | Price (\$/unit) | Capacity (units/month) | Defect rate |
|---|---|---|---|
| North | 5.20 | 5,000 | 0.8% |
| Prairie | 4.60 | 4,000 | 2.0% |
| River | 4.10 | 6,000 | 3.5% |
| Summit | 4.85 | 3,000 | 1.2% |

Purchasing must meet two policies in addition to the 8,000 good units:

- **Quality.** The blended defect rate of all impellers received must not exceed **1.8%**.
- **Supply risk.** No single supplier may provide more than **40% of all impellers received**.

**The formulation, as far as it is given.** Let $S$ be the suppliers. Data: $c_s$, $k_s$ and $\delta_s$ are the price, capacity and defect rate of supplier $s$; $n = 8{,}000$ is the number of good units required; $q = 0.018$ is the defect-rate target; $h = 0.40$ is the largest share allowed from one supplier. Decision: $x_s$ = impellers bought from supplier $s$.

$$
\min \; \sum_{s \in S} c_s\, x_s
\qquad \text{s.t.} \qquad
\sum_{s \in S} (1-\delta_s)\, x_s \ge n, \qquad 0 \le x_s \le k_s \;\; \text{for all } s \in S,
$$

plus the two policies, which are Problem 1's work.

| Symbol | AMPL | Meaning |
|---|---|---|
| $S$ | `SUPPLIERS` | index set |
| $c_s$, $k_s$, $\delta_s$ | `price`, `cap`, `defect` | \$ per unit, units per month, fraction defective |
| $n$, $q$, $h$ | `need`, `target`, `share_max` | good units, defect-rate target, largest share |
| $x_s$ | `Buy` | units bought from supplier $s$ |
| — | `Cost`, `GoodUnits`, `Quality`, `Share` | the objective and the constraints |

**(a)** Write each policy first as the ratio it is stated as, and then as a **linear** constraint in the symbols above, showing the step between the two. For each, state in words what the denominator is.

**(b)** Add both constraints to `waterman.mod`, named `Quality` and `Share`, and solve. Report the solve status, the monthly cost, the purchase from each supplier, the total units received, the blended defect rate and the largest single-supplier share.

**(c)** Re-solve twice more: with neither policy, and with the quality policy only. Report the cost of each, and state what the quality policy costs Waterman per month and what the supply-risk policy costs on top of it.

**(d)** A colleague wrote the two policies as

```
subject to Quality:
    sum {s in SUPPLIERS} defect[s] * Buy[s] <= target * need;

subject to Share {s in SUPPLIERS}:
    Buy[s] <= share_max * need;
```

and reports a cost of \$38,219.81. State what each of the colleague's constraints actually requires, whether the colleague's plan violates either of Waterman's stated policies, and what the error costs.

---

## Problem 2 · A cash plan across six months

*Topic: multi-period balances and timing. Supplemental reading, §4.*

Maple Park Machine forecasts its net operating cash flow for July through December, in thousands of dollars:

| Month | Jul | Aug | Sep | Oct | Nov | Dec |
|---|---|---|---|---|---|---|
| $t$ | 1 | 2 | 3 | 4 | 5 | 6 |
| Net cash flow (\$000) | −45 | −70 | +25 | −40 | +60 | +110 |

The company starts July with \$30,000 and must hold at least \$15,000 at the end of every month. It can:

- draw on a **credit line**, up to \$60,000 in any month, repaid with **1.4%** interest the following month;
- take a **two-month note**, up to \$50,000 in any month from July through October, repaid with **2.4%** interest two months later;
- hold its month-end balance in a **money-market account** that earns **0.4%** and is available the following month. The opening \$30,000 is not a month-end balance and earns nothing in July.

The objective is to end December with as much cash as possible, with all borrowing repaid.

**The formulation, as far as it is given.** Data: $f_t$, $s_0$, $m$, $r^L$, $\bar b$, $r^N$, $\bar n$, $r^I$ as in the supplemental reading, §4.2. Decisions: $b_t$ (line drawn in month $t$), $n_t$ (note taken in month $t$), $y_t$ (cash at the end of month $t$).

$$
\max \; y_6 \qquad \text{s.t.} \qquad
y_t \ge m, \quad 0 \le b_t \le \bar b, \quad 0 \le n_t \le \bar n, \quad b_6 = 0, \quad n_5 = n_6 = 0,
$$

plus a cash balance for each month, which is Problem 2's work. The AMPL names are those of the Hinckley model in the supplemental reading (`Line`, `Note`, `Cash`, `flow`, `start_cash`, `line_rate`, `note_rate`, `invest_rate`, …).

**(a)** Write the cash balance for a general month $t$ in symbols. State what the balance for month 1 becomes, and which terms vanish in months 1 and 2 and why.

**(b)** Write the balance in `maple.mod` as the constraint family `Balance`, and solve. Report the solve status, the cash at the end of December, and the line draw, the note and the month-end cash in each month.

**(c)** Maple Park takes a \$1 note in September. Reading only your `Balance` constraint, state the month in which it is repaid and the amount repaid, and identify the term of the constraint that says so.

**(d)** A colleague asked an AI tool to write the same model. The tool's `Balance` constraint is

```
subject to Balance {t in MONTHS}:
    Cash[t] = (if t = 1 then start_cash else (1 + invest_rate) * Cash[t-1])
            + flow[t] + Line[t] + Note[t]
            - (if t > 1 then (1 + line_rate) * Line[t-1] else 0)
            - (if t > 3 then (1 + note_rate) * Note[t-3] else 0);
```

and the tool reported that Maple Park can end December with \$117,857.20. Identify the error. Then, using the tool's model — the cell is provided — report its schedule, and state **which borrowing is never repaid within the six months**, how much, and why the tool's model reports more cash than yours. Name the check that would have caught the error before anyone read the ending cash.

---

---

*ISYE 504, Fall 2026 · Northern Illinois University · Dr. Ziteng Wang*
