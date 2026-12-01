# ISYE 504: Operations Research Models for ISYE Applications — Lecture Notes

## Week 4 Supplemental Reading: Four Linear Programs That Do Not Look Linear

**Northern Illinois University — Department of Industrial & Systems Engineering** | Fall 2026

**Instructor:** Dr. Ziteng Wang | **Week of:** September 14, 2026 | **Status:** optional; not covered in the video and not assessed. A lab notebook and two practice problems accompany it.

**Learning objective:** Recognize four management requirements that are not linear as first stated — balancing load across resources, a quality target stated as a ratio, money that moves between months, and a rule learned from data — rewrite each as a linear program, and solve it in AMPL.

*This lecture note was prepared with the assistance of Claude (Anthropic). The instructor is responsible for all content and any errors. Every figure below was produced by AMPL with Gurobi; all companies and data are constructed for this course.*

---

## 1  Linear Programs in Disguise

The five model families of Week 2 were linear as stated: a product uses a fixed number of hours per unit, and total hours are a sum. Many requirements that managers actually state are not written that way. *Keep every line under the same load.* *The blended defect rate must not exceed 2%.* *Repay the loan two months after drawing it.* *Find a rule that separates good parts from bad.* The first contains a maximum, the second a ratio of two sums, the third a delay, and the fourth a line through data. None of them looks like $\sum_j a_{j} x_{j} \le b$.

Each can nevertheless be written as a linear program, and in every case the translation uses one of two moves:

1. **Add a variable** that stands for the awkward quantity — the heaviest load, the error on a data point — and let constraints tie it to the quantities it describes.
2. **Rearrange** the requirement algebraically until only sums of variables times constants remain.

A translated model is solved by the same solver in the same way as any Week 3 model, and the solver's answer is exact. What changes is the check that the translation is correct. Both moves are valid only under stated conditions, and a translation that breaks a condition usually still solves — it returns a clean `solved` status and a wrong answer. Each section below states the condition alongside the model.

---

## 2  Balancing Load: Minimizing the Largest Utilization

### 2.1  The problem

Cortland Controls assembles three motor-control products — starters, drives and relays — on three assembly lines. Every product can be built on every line, but the lines differ in equipment and crew, so the time per unit differs. Each line has 4,800 minutes (80 hours) available next week.

| Product | Weekly demand (units) | Line 1 (min/unit) | Line 2 (min/unit) | Line 3 (min/unit) |
|---|---|---|---|---|
| Starter | 600 | 6 | 8 | 9 |
| Drive | 480 | 12 | 10 | 15 |
| Relay | 900 | 3 | 4 | 3.5 |
| **Available** | | **4,800 min** | **4,800 min** | **4,800 min** |

The obvious model minimizes total assembly time. It has the shape of the Week 2 transportation model — every unit of demand is sent to some line, and each line has a capacity — and its answer is:

| | Line 1 | Line 2 | Line 3 | Total |
|---|---|---|---|---|
| Minutes used | 4,800 | 4,800 | 1,750 | 11,350 |
| Utilization | **100%** | **100%** | 36.5% | |

It is the cheapest plan in minutes, and a production manager would reject it. Two lines have no time left for a breakdown, a changeover or a rush order, while the third is mostly idle. The requirement actually stated is different: **make the busiest line as lightly loaded as possible.**

### 2.2  The formulation

Let $P$ be the products and $L$ the lines. Data: $d_p$ is the weekly demand for product $p$, $t_{p\ell}$ the minutes per unit of product $p$ on line $\ell$, and $H_\ell$ the minutes available on line $\ell$. Decisions: $x_{p\ell} \ge 0$ is the number of units of product $p$ assigned to line $\ell$.

The utilization of line $\ell$ is $\sum_{p} t_{p\ell}\, x_{p\ell} / H_\ell$, and the objective as stated is to minimize the largest of the three. "The largest of" is not linear. **Add a variable** $u$ for it, and require $u$ to be at least every line's utilization:

$$
\begin{aligned}
\min\quad & u \\
\text{s.t.}\quad & \sum_{\ell \in L} x_{p\ell} = d_p && \text{for all } p \in P \quad \text{(demand met)}\\
& \sum_{p \in P} t_{p\ell}\, x_{p\ell} \le u\, H_\ell && \text{for all } \ell \in L \quad \text{(no line above } u\text{)}\\
& x_{p\ell} \ge 0
\end{aligned}
$$

The second family is the original utilization requirement multiplied through by $H_\ell$, a constant, so it is linear. The constraints alone say only that $u$ is *some* number at least as large as every utilization. The objective pushes $u$ down until it meets the largest one, and it can go no lower. At the optimum, therefore, $u$ *equals* the largest utilization.

**Symbols to AMPL names.**

| Symbol | AMPL | Meaning |
|---|---|---|
| $P$, $L$ | `PRODUCTS`, `LINES` | index sets |
| $d_p$ | `demand` | units per week |
| $t_{p\ell}$ | `minutes` | minutes per unit |
| $H_\ell$ | `avail` | minutes available per week |
| $x_{p\ell}$ | `Assign` | units of $p$ built on line $\ell$ |
| $u$ | `Peak` | the largest utilization |
| — | `Busiest`, `Demand`, `Load` | the objective and the two constraint families |

### 2.3  The answer

| | Line 1 | Line 2 | Line 3 | Total |
|---|---|---|---|---|
| Starters | 600 | 0 | 0 | 600 |
| Drives | 30 | 396 | 54 | 480 |
| Relays | 0 | 0 | 900 | 900 |
| Minutes used | 3,960 | 3,960 | 3,960 | 11,880 |
| Utilization | **82.5%** | **82.5%** | **82.5%** | |

The peak falls from 100% to **82.5%**, and every line now keeps 840 minutes — 14 hours — in reserve. The price is 530 additional minutes of total assembly time: relays leave Line 1 for Line 3, and some drives leave Line 2 for Lines 1 and 3, where each takes longer. That trade is the management decision, and the two models together are what make it visible: one reports the cheapest plan, the other the most balanced, and the difference between them is the cost of balance.

All three lines finish at exactly 82.5%. That is not accidental: every product can be built on every line, so if one line sat below the peak, work could be shifted onto it from the lines at the peak and the peak would fall. In this instance the assignment is the only one that reaches 82.5%. That is not true of minimax models in general: when several assignments tie at the peak, the peak is unique and the assignment the solver reports is one of several optimal ones.

### 2.4  The condition: the direction of the objective

The translation works because the objective pushes $u$ *down* against constraints that hold it *up*. Reverse either and it fails.

- **Maximizing the largest utilization** with the same constraints is not a hard problem but a meaningless one: $u$ has no upper limit, and the solver reports `unbounded`.
- **Minimizing the smallest utilization**, by the mirror-image trick $u \le$ every utilization, fails the same way.

The correct pairings are *minimize a maximum* and *maximize a minimum*. The second is the fairness version of the same idea — allocate scarce supply so that the worst-served customer is as well served as possible — and is written with $v \le$ each customer's share and $\max v$.

---

## 3  A Requirement Stated as a Ratio

### 3.1  The problem

Malta Implement needs **10,000 good cast bushings** next month for an assembly line. Four suppliers can provide them. They differ in price, monthly capacity and historical defect rate; defective bushings are scrapped on receipt, so Malta must buy more than 10,000 to end up with 10,000 good ones.

| Supplier | Price (\$/unit) | Capacity (units/month) | Defect rate |
|---|---|---|---|
| Apex | 4.10 | 6,000 | 1.0% |
| Bolt | 3.60 | 5,000 | 2.5% |
| Crest | 3.20 | 8,000 | 4.0% |
| Delta | 3.85 | 4,000 | 1.5% |

Quality engineering sets a second requirement: **the blended defect rate of everything received must not exceed 2.0%**, because scrap on the receiving dock costs inspection time that the price does not capture.

### 3.2  The formulation

Let $S$ be the suppliers. Data: $c_s$ is the price, $k_s$ the capacity and $\delta_s$ the defect rate of supplier $s$; $n = 10{,}000$ is the number of good units required and $q = 0.02$ the defect-rate target. Decisions: $x_s$ is the number of units bought from supplier $s$, with $0 \le x_s \le k_s$.

The good units received are $\sum_s (1 - \delta_s)\, x_s$, and the requirement on them is linear. The blended defect rate is defective units divided by units received:

$$
\frac{\sum_{s} \delta_s\, x_s}{\sum_{s} x_s} \;\le\; q .
$$

A ratio of two sums of variables is not linear. AMPL will accept the ratio written as a division, and Gurobi will solve this small instance, but as a nonlinear model: its log reports a branching node and a MIP gap, lines that do not appear when it solves a linear program. **Rearrange** instead: the denominator is positive whenever anything is bought, so both sides can be multiplied by it without reversing the inequality,

$$
\sum_{s} \delta_s\, x_s \;\le\; q \sum_{s} x_s
\qquad\Longleftrightarrow\qquad
\sum_{s} (\delta_s - q)\, x_s \;\le\; 0 .
$$

The right-hand form has a useful reading. Each supplier's coefficient $\delta_s - q$ is its defect rate relative to the target: Apex $-0.010$, Delta $-0.005$, Bolt $+0.005$, Crest $+0.020$. A supplier better than the target earns a credit per unit; one worse than the target draws on it; the constraint requires the account not to go negative. Crest, the cheapest supplier, is also the heaviest draw.

The complete model:

$$
\begin{aligned}
\min\quad & \sum_{s \in S} c_s\, x_s && \text{(\$ per month)}\\
\text{s.t.}\quad & \sum_{s \in S} (1-\delta_s)\, x_s \ge n && \text{(good units)}\\
& \sum_{s \in S} (\delta_s - q)\, x_s \le 0 && \text{(blended defect rate)}\\
& 0 \le x_s \le k_s && \text{for all } s \in S
\end{aligned}
$$

**Symbols to AMPL names.**

| Symbol | AMPL | Meaning |
|---|---|---|
| $S$ | `SUPPLIERS` | index set |
| $c_s$, $k_s$, $\delta_s$ | `price`, `cap`, `defect` | \$ per unit, units per month, fraction defective |
| $n$, $q$ | `need`, `target` | good units required, defect-rate target |
| $x_s$ | `Buy` | units bought from supplier $s$ |
| — | `Cost`, `GoodUnits`, `Quality` | the objective and the two constraints |

### 3.3  The answer

| | Apex | Bolt | Crest | Delta | Total | Cost | Blended rate |
|---|---|---|---|---|---|---|---|
| Without the quality constraint | 0 | 2,379.5 | 8,000 | 0 | 10,379.5 | \$34,166.15 | 3.66% |
| **With it** | **969.4** | **5,000** | **234.7** | **4,000** | **10,204.1** | **\$38,125.51** | **2.00%** |

Without the ratio, Malta buys everything it can from Crest and fills in from Bolt, and receives material at 3.66% defective. With it, Crest nearly leaves the plan, Bolt and Delta run at capacity, and Apex — the most expensive supplier and the only one well below the target — supplies the credit that makes Bolt's volume admissible. The quality requirement costs \$3,959.36 a month. The model has turned a quality policy into a price, which is the number a purchasing manager needs in order to argue about the policy.

### 3.4  The condition: the right denominator

The rearrangement is exact only if the denominator is the quantity the ratio is actually stated over. Here it is **units received**, $\sum_s x_s$, which is itself a decision — about 10,204 in the optimal plan, not 10,000.

A common shortcut replaces it with a constant: $\sum_s \delta_s x_s \le q\, n = 200$ defectives. That model solves cleanly. It returns \$38,230.00, buys 1,100 from Apex and 100 from Crest, and receives material at 1.96% defective. It is not the stated requirement — it caps defectives at 2% of the *good* units needed rather than 2% of the units received — and it costs Malta \$104.49 a month for a standard nobody set. In this model the shortcut always errs on the strict side, because units received always exceed good units needed; in a model where the constant is larger than the true denominator, the same shortcut is too loose. Whichever way it errs, the check is the same: **name the quantity below the fraction bar, and confirm the model multiplies by that quantity.**

The rearrangement also requires the denominator to be positive, which it is whenever anything is bought. A model in which buying nothing is feasible would satisfy $\sum_s (\delta_s - q)\, x_s \le 0$ trivially at zero; here the good-units requirement rules that out.

---

## 4  Money That Moves Between Months

### 4.1  The problem

Hinckley Tooling forecasts its net operating cash flow for the next six months, in thousands of dollars:

| Month | Jan | Feb | Mar | Apr | May | Jun |
|---|---|---|---|---|---|---|
| Net cash flow (\$000) | −60 | −80 | +30 | −50 | +90 | +120 |

The company starts January with \$40,000 and must keep at least \$20,000 on hand at the end of every month. Three instruments are available.

| Instrument | Terms |
|---|---|
| **Credit line** | Draw any amount up to \$80,000 in a month; repay it with 1.5% interest the following month. |
| **Two-month note** | Borrow up to \$60,000 in any month from January to April; repay it with 2.5% interest two months later. |
| **Money-market account** | Each month-end balance earns 0.5% and is available the following month. The opening \$40,000 is not a month-end balance and earns nothing in January. |

The objective is to finish June with as much cash as possible, having repaid all borrowing.

### 4.2  The formulation

Let $t = 1, \dots, 6$ index the months. Data: $f_t$ is the net cash flow in month $t$, $s_0$ the opening cash, $m$ the minimum balance; $r^{L}$, $r^{N}$ and $r^{I}$ are the line, note and investment rates; $\bar{b}$ and $\bar{n}$ are the line and note limits. Decisions: $b_t$ is the credit-line draw in month $t$, $n_t$ the note taken in month $t$, and $y_t$ the cash balance at the end of month $t$.

Every model of this kind rests on one family of constraints, a **cash balance** for each month:

$$
y_t \;=\; \underbrace{(1+r^{I})\, y_{t-1}}_{\text{last month's cash, with interest}} \;+\; f_t \;+\; \underbrace{b_t + n_t}_{\text{borrowed now}} \;-\; \underbrace{(1+r^{L})\, b_{t-1}}_{\text{line repaid}} \;-\; \underbrace{(1+r^{N})\, n_{t-2}}_{\text{note repaid}}
$$

for $t = 2, \dots, 6$. Month 1 has no previous month-end balance: the opening cash $s_0$ enters in place of $(1+r^I)\,y_{t-1}$ and earns no interest in that month, and every $b$ or $n$ indexed before month 1 is zero, so $y_1 = s_0 + f_1 + b_1 + n_1$. The model is linear — every term is a constant times one variable. What makes it harder than the Week 2 multi-period model is that **a decision in one month appears in the balance of a later month**, and the delay is different for each instrument: one month for the line, two for the note. The index $t-2$ on the note is the whole content of the phrase "repay two months later."

The remaining constraints close the horizon:

$$
y_t \ge m, \qquad 0 \le b_t \le \bar b, \qquad 0 \le n_t \le \bar n, \qquad b_6 = 0, \qquad n_5 = n_6 = 0,
$$

and the objective is $\max\; y_6$. The last three conditions exist because a draw in June would be repaid in July, and a note taken in May or June would be repaid after the horizon; without them, the model could borrow in the final months and never repay within the six months it can see.

**Symbols to AMPL names.**

| Symbol | AMPL | Meaning |
|---|---|---|
| $t$ | `MONTHS` | `1..T`, with `T = 6` |
| $f_t$, $s_0$, $m$ | `flow`, `start_cash`, `min_cash` | \$000 |
| $r^L$, $r^N$, $r^I$ | `line_rate`, `note_rate`, `invest_rate` | interest per term of each instrument |
| $\bar b$, $\bar n$ | `line_limit`, `note_limit` | \$000 per month |
| $b_t$, $n_t$, $y_t$ | `Line`, `Note`, `Cash` | \$000 |
| — | `EndCash`, `Balance` | the objective and the balance family |

In AMPL, the terms that refer to earlier months are written with a conditional, so month 1 does not reach for a month 0 or −1 that does not exist:

```
subject to Balance {t in MONTHS}:
    Cash[t] = (if t = 1 then start_cash else (1 + invest_rate) * Cash[t-1])
            + flow[t] + Line[t] + Note[t]
            - (if t > 1 then (1 + line_rate) * Line[t-1] else 0)
            - (if t > 2 then (1 + note_rate) * Note[t-2] else 0);
```

### 4.3  The answer

Hinckley ends June with **\$84,712.67**. One optimal schedule, in thousands of dollars:

| | Jan | Feb | Mar | Apr | May | Jun |
|---|---|---|---|---|---|---|
| Credit line drawn | 0 | 48.37 | 0 | 28.18 | 0 | 0 |
| Note taken | 40.00 | 31.53 | 60.00 | 54.04 | 0 | 0 |
| Cash at month end | 20.00 | 20.00 | 20.00 | 20.00 | 20.00 | 84.71 |

Two features of the schedule follow from the rates. The balance sits at exactly the \$20,000 minimum from January through May: holding idle cash earns 0.5% a month while every borrowed dollar costs at least 1.25% a month, so the model never borrows more than it needs. And the note, which costs 1.25% a month against the line's 1.5%, carries most of the borrowing.

The ending cash is unique, but the schedule is not. A dollar borrowed on the line in February and rolled into a note in March costs exactly what a February note rolled onto the line in April costs, because the two orders multiply the same interest factors. The solver reports one of these schedules; the figure to check against another run is the ending cash.

### 4.4  The condition: the timing is the model

A cash-flow model is correct only if every dollar enters and leaves in the month the contract says. An off-by-one error in a repayment index still produces a linear model that solves. If the note is written as repaid in month $t-3$ instead of $t-2$, Hinckley appears to end June with **\$147,480.65** — \$62,768 more — because the April note is now due in July, outside the horizon, and every earlier note gets a month free. Nothing in the solver's output flags it. The check is to trace one dollar: take one instrument, borrow one unit in one month, and confirm by reading the balance constraint which month it returns in and how much.

---

## 5  A Rule Learned from Data

### 5.1  The problem

Shabbona Castings inspects cast housings with two automated gauges: a **porosity** reading (percent void volume) and a **wall-thickness deviation** (mm from nominal). Fourteen recent parts were also pressure-tested, which settles whether each was good or defective.

| Part | P01 | P02 | P03 | P04 | P05 | P06 | P07 | P08 | P09 | P10 | P11 | P12 | P13 | P14 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Porosity (%) | 1.0 | 1.5 | 2.0 | 1.2 | 2.5 | 1.8 | 3.0 | 3.5 | 4.0 | 2.8 | 4.5 | 3.2 | 2.2 | 2.6 |
| Wall deviation (mm) | 0.2 | 0.4 | 0.1 | 0.6 | 0.3 | 0.8 | 0.5 | 0.9 | 0.4 | 1.2 | 1.0 | 1.4 | 1.1 | 0.6 |
| Pressure test | good | good | good | good | good | good | good | def. | def. | def. | def. | def. | def. | def. |

Pressure testing is slow and destroys the part. Quality engineering wants a rule that uses the two gauge readings alone to flag a part as likely defective: a weighted score, compared against a cutoff.

### 5.2  The formulation

A rule of the form "flag the part if $a_1 p_i + a_2 w_i > c$" is a straight line in the plane of the two readings. The weights $a_1$, $a_2$ and the cutoff $c$ are the decisions; the fourteen parts are the data. This inverts the pattern of every earlier model: the data are fixed observations, and the LP chooses the parameters of a rule.

Let $I$ be the parts, $F \subset I$ those that failed the pressure test and $G = I \setminus F$ those that passed; $p_i$ and $w_i$ are part $i$'s readings. A perfect rule would put every defective part on one side of the line and every good part on the other. When no line can do that, each part that lands on the wrong side should be charged for how far it lands there. **Add a variable** $e_i \ge 0$ for that error, one per part:

$$
\begin{aligned}
\min\quad & \sum_{i \in I} e_i \\
\text{s.t.}\quad & a_1 p_i + a_2 w_i - c \;\ge\; 1 - e_i && \text{for all } i \in F \quad \text{(defective side)}\\
& a_1 p_i + a_2 w_i - c \;\le\; -1 + e_i && \text{for all } i \in G \quad \text{(good side)}\\
& e_i \ge 0; \quad a_1,\, a_2,\, c \ \text{unrestricted in sign}
\end{aligned}
$$

A part on its correct side by at least the margin of 1 needs no error: $e_i = 0$. A part on the wrong side of the line, or on the correct side but within the margin, can satisfy its constraint only by taking a positive $e_i$, and the objective makes it take no more than necessary, so at the optimum $e_i$ measures exactly how far the part's score falls short of the margin. This is the same move as in §2 — a variable held up by a constraint and pushed down by the objective — applied once per data point.

Two details of the formulation matter. The weights and cutoff are **unrestricted in sign**: a line may tilt either way, and in AMPL this is a `var` declared with no bound at all. And the right-hand sides are **1 and −1, not 0**. With zeros, the rule $a_1 = a_2 = c = 0$ puts every part exactly on the line, satisfies every constraint with zero error, and is useless. The $\pm 1$ requires every part to clear the line by a margin; because the weights can be scaled freely, the particular value 1 costs nothing and only rules out the empty answer.

**Symbols to AMPL names.**

| Symbol | AMPL | Meaning |
|---|---|---|
| $I$, $F$, $G$ | `PARTS`, `DEFECTIVE`, `GOOD` | `GOOD` is declared as `PARTS diff DEFECTIVE` |
| $p_i$, $w_i$ | `poro`, `wall` | gauge readings |
| $a_1$, $a_2$, $c$ | `A1`, `A2`, `C` | weights and cutoff, free variables |
| $e_i$ | `Err` | error on part $i$ |
| — | `TotalError`, `DefectSide`, `GoodSide` | the objective and the two constraint families |

### 5.3  The answer

The solver returns $a_1 = 3.333$, $a_2 = 13.333$, $c = 17.667$ and a total error of **2**. Dividing through by 3.333 gives a rule a gauge operator can apply:

$$
\text{flag the part as likely defective if} \quad p + 4w > 5.3 .
$$

Thirteen of the fourteen parts fall on the correct side. The exception is **P14**: defective, but with a score of $2.6 + 4(0.6) = 5.0$, identical to the good part P07. No line of any tilt can separate the fourteen parts, which is why the minimum error is not zero; the two gauges do not see whatever made P14 fail. The rule weights wall deviation four times as heavily as porosity, which is a finding the data supplied, not an assumption the model imposed.

Like the other models in these notes, this one has alternative optima: other lines reach the same total error of 2, and any cutoff between 5.0 and 5.6 on the score $p + 4w$ misclassifies the same single part. The line the solver reports happens to sit midway between the highest-scoring good parts, P06 and P07 at 5.0, and the lowest-scoring defective part other than P14, P09 at 5.6.

### 5.4  What the model is, and is not

This is a small instance of what statistical learning calls a *linear classifier*, and the error variables are the same device used in §2. It is fitted to fourteen parts. Whether $p + 4w > 5.3$ is a good rule for next month's castings is a question the LP cannot answer: that requires testing the rule on parts that were not used to fit it. The model supplies the best line for the data it was given, and nothing more.

---

## 6  Where These Translations Go Wrong

Each section ended with a condition. They share a feature: breaking one does not stop the solver.

| Model | The error | What the solver does | The check |
|---|---|---|---|
| Minimax | Objective in the wrong direction | Reports `unbounded` | Minimize a maximum; maximize a minimum |
| Ratio | Wrong or constant denominator | Solves; wrong plan | Name the quantity below the fraction bar |
| Cash flow | Repayment one month late | Solves; inflated cash | Trace one dollar through the balance |
| Classifier | Right-hand sides 0 instead of ±1 | Solves; all weights zero | Confirm the rule is not trivial |

Only the first failure announces itself. The other three return `solved` and a number that is more attractive than the correct one, or — in the ratio case — merely different from it. That is the failure mode that matters when an AI tool writes the translation. A tool asked to "write the blended defect rate as a linear constraint" can rearrange it correctly and still multiply by the requirement instead of by the quantity received. Asked to write a cash balance, it can get the structure right and still place a repayment in the wrong month. In both cases the code looks right. **The audit is the check in the right-hand column, applied to the code the tool produced**, not a re-reading of its explanation.

---

## 7  Summary — the Vocabulary of the Supplemental Reading

| Term | Meaning |
|---|---|
| **Minimax objective** | Minimize the largest of several quantities. Linear with an added variable $u$ and constraints $u \ge$ each quantity. |
| **Maximin objective** | Maximize the smallest of several quantities; the mirror image, with $v \le$ each quantity. |
| **Ratio constraint** | A requirement on (sum of variables) / (sum of variables). Linear after multiplying through by a positive denominator. |
| **Cash balance** | End-of-period balance = previous balance with interest + inflows − outflows, with each instrument entering and leaving in its own period. |
| **Horizon condition** | A constraint that forbids a decision whose consequence falls after the last period the model can see. |
| **Error variable** | A nonnegative variable measuring how far one data point falls on the wrong side of a rule. |
| **Free (unrestricted) variable** | A variable with no sign restriction. AMPL: `var A1;` with no bound. |
| **Alternative optima** | Several solutions with the same optimal objective value. The value is unique; the solution reported is one of them. |

The rule that carries most of the weight: **every translation holds under a condition, and a model that breaks the condition usually still solves.** Check the condition, not the status.

---

## Practice — Before the Supplemental Lab

1. In the Cortland model, write the constraint that holds Line 2 at or below the peak utilization, with the data substituted.

2. Cortland adds a fourth product that can be built only on Line 1. State what must change in the data file, and why nothing in the model file changes.

3. A regional distributor must divide 5,000 units among four stores, each with its own demand, and wants the store with the lowest fill rate (units received divided by demand) to be as well served as possible. Write the objective and the constraint family.

4. Malta adds a requirement that no single supplier may provide more than 45% of units received. Write it as a linear constraint, and state its denominator in words.

5. Hinckley's bank adds a three-month note at 3.6%, available January through March. Write the term it adds to the right-hand side of month $t$'s balance, and state the horizon condition it needs.

6. In the Shabbona model, a colleague removes the error variables from the constraints but keeps them in the objective. State what the solver reports and why.

## Further Practice

Two longer problems with starter files — a quality ratio with a supply-risk share (Waterman Pump) and a six-month cash plan (Maple Park Machine) — are in `ISYE504_Wk04_Supplement_Practice.md` and its starter notebook.

---

## Sources and References

These notes were prepared with the assistance of Claude (Anthropic) and draw on the instructor's own ISYE 671 (Spring 2026) course materials, re-leveled for this course. No passage is copied from a textbook; the wording is original. The subject matter is standard operations research, and the optional reference texts treat it at the locations listed below. None is required reading.

**Where the reference texts treat this material.**

- Ratio (blending-type) requirements: Rardin, §4.2.
- Money that moves between periods: Rardin, §4.5 (time-phased models).
- Minimizing the largest of several quantities: Rardin, §4.6 (models with linearizable nonlinear objectives).
- Further linear programming models: Taha, Ch. 7.

**Specific results, methods, data and tools.**

- §5 — the classification rule fitted by linear programming, with a margin of 1 and a nonnegative error variable for each observation, is closely related to the robust linear programming discrimination model of Bennett & Mangasarian (1992).
- All companies and data are constructed for teaching.

**References.**

- Rardin, R. L. (2017). *Optimization in Operations Research* (2nd ed.). Pearson.
- Taha, H. A. (2023). *Operations Research: An Introduction* (11th ed.). Pearson.
- Bennett, K. P., & Mangasarian, O. L. (1992). Robust linear programming discrimination of two linearly inseparable sets. *Optimization Methods and Software, 1*(1), 23–34.
- Fourer, R., Gay, D. M., & Kernighan, B. W. (2003). *AMPL: A Modeling Language for Mathematical Programming* (2nd ed.). Duxbury / Brooks–Cole.
- Gurobi Optimization, LLC. *Gurobi Optimizer Reference Manual.* https://www.gurobi.com
