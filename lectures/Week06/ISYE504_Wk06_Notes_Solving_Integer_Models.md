# ISYE 504: Operations Research Models for ISYE Applications — Lecture Notes

## Week 6: Solving Integer Models

**Northern Illinois University — Department of Industrial & Systems Engineering** | Fall 2026

**Instructor:** Dr. Ziteng Wang | **Week of:** September 28, 2026 | **Reading:** these notes, then the lab notebook.

**Learning objective:** Explain why an integer model is harder to solve than a linear program, read the incumbent, the bound and the optimality gap that a solver reports, set a gap tolerance or a time limit deliberately, and audit an integer model before acting on its answer.

*This lecture note was prepared with the assistance of Claude (Anthropic). The instructor is responsible for all content and any errors. Every figure below was produced by AMPL with Gurobi 13.0.3; all companies and data are constructed for this course. Solve times depend on the computer and are quoted as orders of magnitude.*

---

## 1  Why an integer model is harder

A linear program of the size seen in Weeks 2–4 solves in a fraction of a second, and a linear program with a hundred thousand variables usually solves in seconds. The solver's method moves through the feasible region in a way that never has to examine more than a small part of it. Integer models do not share this property.

The difficulty is one of counting. Plano Distribution's location model from Week 5 §6 has four candidate sites, and therefore $2^4 = 16$ possible sets of open sites. Each set can be checked in an instant, so sixteen of them are no burden. Plano's regional expansion, used throughout this week, has fifty candidate sites. The number of possible sets of open sites is then $2^{50}$, which is about $1.1 \times 10^{15}$. A computer that checked a million sets per second would need about 36 years to check them all, and that count ignores the 250 customer zones that must also be assigned.

No commercial solver examines every combination. What a solver does instead is the subject of §3. The important point for management is the consequence: the effort required to solve an integer model can grow very quickly with its size, and two models of similar size can differ in solve time by a factor of a thousand. A solver may find an excellent answer early and then spend most of its running time establishing that no better answer exists. That distinction, between *finding* a good answer and *proving* that it is the best, is what this week is about.

---

## 2  The linear-programming relaxation

### 2.1  Definition

The **linear-programming relaxation** of an integer model is the same model with the whole-number requirements removed. Every variable keeps its bounds, so a binary variable may take any value between 0 and 1, but fractions are permitted. The relaxation is a linear program, and it solves as quickly as the linear programs of Weeks 2–4.

The relaxation matters because of one fact. Removing a requirement can only enlarge the set of permitted plans, and a larger set of plans can only contain a plan at least as good. Therefore:

- in a **maximization** model, the relaxation's objective value is an **upper bound** on the integer optimum;
- in a **minimization** model, the relaxation's objective value is a **lower bound** on the integer optimum.

A **bound** in this sense is a value that the best integer plan cannot beat. It is not itself a plan: the relaxation's solution is usually fractional and cannot be carried out. Its use is that it limits how good the unknown integer optimum can be.

### 2.2  Two examples

**Earlville Trailer Works** (Week 5 §1.1) maximizes weekly profit. The relaxation gives $u = 2\tfrac{1}{3}$, $e = 5\tfrac{2}{3}$ and \$8,433. The integer optimum is \$8,400. The bound is \$33 above the integer optimum, a difference of 0.4%.

**Plano Distribution with single sourcing** (Week 5 §6) minimizes annual cost. The integer optimum opens Joliet, Rockford and Peoria at \$311,400. The relaxation reports \$253,400, which is \$58,000 or 18.6% below it. The relaxation reaches that figure by opening fractions of warehouses: 0.22 of Aurora, 0.57 of Joliet, 0.50 of Rockford and 0.80 of Peoria. Each fraction pays the same fraction of the site's fixed cost and supplies the same fraction of its capacity, which is exactly enough for the regions assigned to it. A fractional warehouse cannot be leased, which is why the bound is so far from the answer.

The distance between the relaxation and the integer optimum varies from model to model and is the main reason some integer models are much harder than others. When the relaxation is close to the integer optimum, as at Earlville, the solver can recognize the best plan quickly. When it is far away, as in the Plano single-sourcing model, the solver must do considerably more work to close the distance. §6.2, an optional section, returns to what the modeler can do about it.

### 2.3  Requesting the relaxation in AMPL

AMPL solves the relaxation of any model with one option, set before the solve:

```python
m.option["relax_integrality"] = 1
```

Nothing in the `.mod` or `.dat` file changes. Setting the option back to 0 restores the integer model. The relaxation is a quick way to see how far an integer model is from its continuous version, and its value is a bound that holds before the integer solve has begun.

---

## 3  The branch tree

### 3.1  The idea

A solver for integer models works by dividing the problem into smaller problems and using the relaxation of each to decide which ones are worth further work. The method is called **branch and bound**. Its operation is not assessed in this course and is never carried out by hand. It is shown once, on the smallest possible example, because it explains the two numbers that every integer solver reports.

The method begins by solving the relaxation. If the relaxation's answer happens to be whole-numbered, it is the integer optimum and the work is done. Otherwise the solver picks a variable with a fractional value and divides the problem in two. At Earlville the relaxation has $e = 5\tfrac{2}{3}$. Every integer plan has either $e \le 5$ or $e \ge 6$, because no whole number lies between 5 and 6. The solver therefore creates two smaller problems, one with each added condition, and solves the relaxation of each. Each smaller problem is called a **node**, and the growing diagram of nodes is the **branch tree**.

Each node ends in one of three ways:

- its relaxation is **whole-numbered**, so it yields an actual plan. The best such plan found so far is called the **incumbent**;
- its relaxation is **infeasible**, or its value is **no better than the incumbent**, so nothing inside it can improve on what is already known. The node is closed, or *pruned*, without further work;
- otherwise it is **divided again** on another fractional variable.

### 3.2  Earlville's tree

Figure 1 shows the complete tree for Earlville.

![Figure 1. The branch tree for Earlville Trailer Works.](ISYE504_Wk06_Fig1_Earlville_Branch_Tree.png)

*Figure 1. The branch tree for Earlville Trailer Works. Each box gives the condition that defines the node, its relaxation's answer, and its weekly profit.*

The tree is read from the top.

1. Node 1 is the relaxation of the whole problem: \$8,433, with $e$ fractional.
2. Splitting on $e$ produces Node 2 ($e \le 5$) and Node 3 ($e \ge 6$). Node 2's relaxation is $(3, 5)$, which is whole-numbered and earns \$8,100. It becomes the first incumbent. Node 3's relaxation earns \$8,425, but with $u = 1\tfrac{3}{4}$.
3. Node 3 is better than the incumbent, so it may contain a better plan, and it is split on $u$. Node 5 ($u \ge 2$ with $e \ge 6$) needs at least $4(2) + 7(6) = 50$ welder-days, one more than the shop has, and is closed as infeasible. Node 4 ($u \le 1$) earns \$8,414 with $e$ fractional again.
4. Node 4 is split on $e$. Node 6 ($e \le 6$) gives $(1, 6)$ at \$7,900, which is whole-numbered but worse than the incumbent. Node 7 ($e \ge 7$) gives $(0, 7)$ at \$8,400, which is whole-numbered and better than the incumbent. It becomes the new incumbent.
5. No node remains open. The incumbent, \$8,400, is the integer optimum, and the tree is the proof: every integer plan lies in one of the closed nodes, and none of them can beat \$8,400.

The order in which nodes are split here was chosen to make the figure readable. A commercial solver chooses its own order, adds strengthening constraints of its own (called *cuts*), and runs search routines (*heuristics*) that look for good plans directly. On a model this small Gurobi does not branch at all. The logic of incumbent and bound, however, is the same in every solver.

### 3.3  Two numbers that close on each other

At every moment during the search, the solver knows two numbers.

- The **incumbent** is the value of the best actual plan found so far. At Earlville it rises: none at first, then \$8,100 at Node 2, then \$8,400 at Node 7.
- The **bound** is the best value that any plan still inside an open node could possibly reach: the best relaxation value among the open nodes. At Earlville it falls: \$8,433 at the start, \$8,425 once Node 2 is closed, \$8,414 once Node 3 is split, and \$8,400 when the last node closes.

The integer optimum always lies between the two. In a maximization model the incumbent is below it and the bound above; in a minimization model the order is reversed. The search ends when the two numbers meet. Everything a solver reports about an integer model is a statement about these two numbers.

---

## 4  Incumbent, bound and gap on a real-sized model

### 4.1  Plano's Midwest expansion

Plano Distribution is planning a regional network to serve 250 customer zones across a territory roughly 200 by 300 miles. Fifty candidate warehouse sites are under consideration. Each site has an annual fixed cost between \$407,000 and \$799,000 and a capacity between 720,000 and 1,070,000 units per year. Annual demand by zone ranges from 10,000 to 60,000 units, 8.9 million units in total. Shipping costs \$0.05 per unit plus \$0.002 per unit per mile, which places lane costs between about \$0.05 and \$0.74 per unit. Plano requires single sourcing: each zone is served by one warehouse.

The model is the single-sourcing model of Week 5 §6 without change. With $y_i = 1$ if site $i$ is opened and $z_{ij} = 1$ if zone $j$ is served from site $i$,

$$
\begin{aligned}
\min\quad & \sum_{i} f_i y_i + \sum_{i}\sum_{j} c_{ij} d_j z_{ij} \\
\text{s.t.}\quad & \sum_{i} z_{ij} = 1 && \text{for each zone } j \text{ (one source per zone)} \\
& \sum_{j} d_j z_{ij} \le u_i\, y_i && \text{for each site } i \text{ (capacity, only if open)} \\
& y_i,\ z_{ij} \in \{0, 1\}.
\end{aligned}
$$

Demand is in thousands of units, so the objective is in thousands of dollars per year. The model has 50 site variables, $50 \times 250 = 12{,}500$ assignment variables, and 300 constraints. The lab builds it in AMPL under the following names.

| Symbol | AMPL | Meaning |
|---|---|---|
| $y_i$ | `Open` | 1 if site $i$ is leased |
| $z_{ij}$ | `Assign` | 1 if zone $j$ is served from site $i$ |
| $f_i$ | `fixed` | \$K per year to operate site $i$ |
| $u_i$ | `capacity` | K units per year that site $i$ can ship |
| $d_j$ | `demand` | K units per year required by zone $j$ |
| $c_{ij}$ | `cost` | \$ per unit from site $i$ to zone $j$ |

The relaxation of this model solves in a tenth of a second and gives \$5,546,848 per year, a lower bound on every network Plano could build.

### 4.2  One solve, watched from start to finish

Figure 2 follows the two numbers of §3.3 through a single Gurobi solve of the Midwest model on a two-core computer.

![Figure 2. Incumbent and bound during one solve.](ISYE504_Wk06_Fig2_Incumbent_and_Bound.png)

*Figure 2. Incumbent and bound during one Gurobi solve of the Midwest model. Both are annual costs in thousands of dollars. The lab, Part 4, redraws this figure from each student's own run.*

Four moments in the solve are worth separating.

1. **Within a fraction of a second** the incumbent falls from an initial guess of over \$33 million to \$5,882,703, while the bound rises above the relaxation value of §4.1 as Gurobi adds cuts. The two are then within 5% of each other.
2. **At about 24 seconds** the incumbent is \$5,798,430 and the bound has risen far enough that they are within 1%.
3. **At about 93 seconds** Gurobi finds a network costing \$5,760,032. This is the best network the solve ever finds.
4. **At about 158 seconds** the bound reaches the incumbent to within Gurobi's default tolerance, and the solve ends with the report "optimal solution."

Between the third and fourth moments the incumbent does not change. The final 65 seconds, about 40% of the running time, produced no better network. They produced a *proof* that no better network exists. Over the whole solve Gurobi examined 218,125 nodes of the branch tree.

### 4.3  The optimality gap

The **optimality gap** compares the incumbent with the bound. Gurobi computes it as

$$
\text{gap} = \frac{|\,\text{incumbent} - \text{bound}\,|}{|\,\text{incumbent}\,|}.
$$

At the first moment above, the gap is $(5{,}882.703 - 5{,}588.634)/5{,}882.703 = 5.0\%$. The gap has a precise meaning that managers can use directly. Because the optimum lies between the incumbent and the bound, the incumbent can exceed the optimum by at most the difference between the two. A 5% gap on this model is therefore a guarantee: the network in hand costs no more than \$294,069 per year above the best possible network. It is not an estimate of how far from optimal the network actually is. It is a ceiling on that distance.

The actual distances are known here only because the solve was allowed to finish. The first two rows come from separate runs stopped at those settings, so their bounds differ slightly from the bounds in the log of the full solve at the same moments (§5.3).

| Stopped when | Time | Sites open | Annual cost | Bound | Gap | Guaranteed excess at most | Actual excess |
|---|---|---|---|---|---|---|---|
| gap ≤ 5% | 0.2 s | 10 | \$5,882,703 | \$5,588,634 | 5.0% | \$294,069 | \$122,671 |
| gap ≤ 1% | 24 s | 10 | \$5,798,430 | \$5,746,870 | 0.89% | \$51,560 | \$38,398 |
| proven optimal | 158 s | 9 | \$5,760,032 | \$5,759,456 | 0.01% | \$576 | — |

Three observations follow from the table.

- **The guarantee is often pessimistic.** The 5% answer was actually 2.1% from optimal, and the 1% answer 0.67%. In this solve the bound was the slower of the two numbers to move, so the gap overstated the true distance. That is common but not a rule, and the true distance cannot be known without closing the gap.
- **A small gap in cost does not imply a similar network.** The optimal network opens nine sites. The 5%-gap network opens ten, and shares seven of them with the optimum; the 1%-gap network opens ten and shares five. Many quite different networks cost nearly the same. When a manager's question is about a particular site rather than about total cost, the gap does not answer it.
- **Stopping early saved little time in absolute terms.** The difference between the first and last rows is about two and a half minutes of computing, against \$122,671 a year. §6 takes up when that trade is worth making.

Gurobi divides by the incumbent, as above. Some texts and solvers divide by the bound instead, which gives a slightly different figure. For gaps of a few percent the difference is immaterial.

---

## 5  Reading what the solver reports

### 5.1  Two settings that stop the search early

Two Gurobi settings end a solve before the gap is closed.

- **`mipgap`** sets a target gap. With `mipgap=0.01` Gurobi stops as soon as the gap falls to 1% or less. The default is `mipgap=0.0001`, or 0.01%, which is what "optimal" means in Gurobi's reports.
- **`timelim`** sets a limit on running time in seconds. With `timelim=60` Gurobi stops after one minute and returns the incumbent it has at that moment, whatever the gap.

Both are passed through AMPL in the same option line used for sensitivity output in Week 4, and they may be combined; the solve ends at whichever condition is met first.

```python
m.option["gurobi_options"] = "mipgap=0.01 timelim=60 mip:bestbound=1 return_mipgap=3"
```

The last two settings in the line ask Gurobi to send the bound and the gap back to AMPL, where they are read by name after the solve:

```python
print("STATUS:", m.get_value("solve_result"))
print("Cost  :", m.get_value("TotalCost"))
print("Bound :", m.get_value("TotalCost.bestbound"))
print("Gap   :", m.get_value("TotalCost.relmipgap"))
```

`TotalCost` is the name of the objective in the `.mod` file, so the suffixes `.bestbound` and `.relmipgap` attach to it in the same way that `.dual` attached to a constraint in Week 4. The setting must be written in full as `mip:bestbound=1`. A shortened `bestbound=1` is accepted without complaint but is interpreted as a different option, and the bound is then unavailable.

### 5.2  The status: "solved" and "limit"

Week 3 established that `solve_result` is read before anything else. For integer models two values matter.

| `solve_result` | Meaning for an integer model | What the reported plan is |
|---|---|---|
| `solved` | The gap reached the target set by `mipgap` (by default 0.01%). | The incumbent, **within the stated gap** of optimal. |
| `limit` | The time limit, or another work limit, was reached first. | The incumbent at the moment the solve stopped, if one exists. The gap must be read to know its quality. |
| `infeasible` | No plan satisfies every constraint. | None. |

A run that ends at the time limit with an incumbent prints, for example, `time limit, feasible solution` as its message. A run that ends at the time limit before any incumbent exists has no plan to report at all, and the values printed for the variables are not a plan. A notebook written to stop whenever the status is not `solved` will discard every time-limited answer, including good ones. The lab's notebook accepts both `solved` and `limit` and then reads the gap.

**`solved` does not mean optimal.** When `mipgap=0.05` is set, Gurobi stops at a 5% gap, AMPL reports `solve_result` as `solved`, and Gurobi's message reads `optimal solution; objective 5882.703`. The word "optimal" in that message means optimal *within the tolerance requested*. A reader who sees only the status and the message, and not the settings or the gap, will take a network that is \$122,671 a year from the best as the best. This is a common misreading of integer solver output, and an AI tool given only the printed output can easily repeat it.

### 5.3  The log *(optional reading)*

*This subsection is reference material for reading Gurobi's own output. It is not assessed and is not covered in the video; everything needed from the log is also available through the status, bound and gap of §5.1–§5.2.*

When `outlev=1` is added to the options, Gurobi prints a log as it works. Most of the log can be ignored. The lines below are condensed from the Midwest solve of Figure 2; the columns not shown concern the solver's internal work.

```
Root relaxation: objective 5.546848e+03, 825 iterations, 0.01 seconds

    Nodes    |  Objective Bounds        |
 Expl Unexpl |  Incumbent    BestBd   Gap |  Time

     0     0  33421.9740 5546.84807  83.4%     0s
H    0     0   5882.7030 5546.84807  5.71%     0s
     0     0   5882.7030 5591.39369  4.95%     0s
H 1340   394   5798.4300 5642.12253  2.70%     6s
 10185  2094   5798.4300 5758.14890  0.69%    25s
H125362 31819  5760.0320 5758.95650  0.02%    93s
 206429 35781 5760.0320 5759.39250  0.01%   150s

Explored 218125 nodes (1567357 simplex iterations) in 157.52 seconds
Optimal solution found (tolerance 1.00e-04)
Best objective 5.760032000000e+03, best bound 5.759456070039e+03, gap 0.0100%
```

Four columns carry the information of §4: **Incumbent**, **BestBd** (the bound), **Gap**, and **Time**. A line beginning with `H` records a new incumbent found by a heuristic. **Expl** counts the nodes explored so far. The last three lines state the outcome: how many nodes were explored, whether the target gap was met, and the final incumbent, bound and gap. Those three lines are the part of the log worth keeping with a result.

---

## 6  When is a gap good enough?

### 6.1  Four considerations

The gap tolerance is a decision, not a technicality, and it belongs to the person responsible for the result. Four considerations bear on it.

**What the decision is worth.** On a \$5.8 million annual cost, a 2% gap is up to \$116,000 a year. Plano's network will be in place for years, and the solve that closes the gap takes under three minutes. For a strategic decision of this kind there is no reason to stop early. A daily dispatch plan that must be issued by 6:00 am is different: a time limit and the best plan found within it are the right design, and the gap is reported alongside the plan.

**How accurate the data are.** Plano's zone demands are forecasts, and a forecast accurate to within 10% is a good one. Forecast error and the gap are different kinds of uncertainty. The gap is a known, bounded shortfall of the network in hand against the best network *for the data as given*, and it is the one source of error that more computing time removes. Forecast error is unknown, and no amount of computing removes it. Part of it is common to every candidate network: if demand runs 10% high in every zone, every network's cost rises roughly alike, and the comparison between networks is barely affected. Part of it is specific to individual zones or sites, and that part can change which network is best. When the specific part is large compared with the gap, a smaller gap buys little, because the best network for the forecast may not be the best network for the demand that actually arrives. Two conclusions follow. Data uncertainty is a good reason not to spend days chasing the last 0.1%. It is not, by itself, a reason to accept a 5% gap when three minutes would close it, because closing the gap is cheap and certain while the effect of forecast error is neither. Whether a network holds up under different forecasts is a separate question, answered by re-solving with changed data, as in Week 4, and not by the gap.

**Whether the question is about cost or about structure.** §4.3 showed that networks within 1% of each other in cost can differ in half their sites. If the manager's question is "what will the network cost?", a 1% answer serves. If it is "should we sign the lease on site 16?", the 1% answer does not settle it. The direct test is to solve again with that site forced closed (or open) and compare the two costs, the same re-solving habit as in Week 4.

**Who will read the result.** A result stated without its status, settings and gap cannot be judged by anyone else. A complete statement reads, for example: *"The recommended network costs \$5,798,430 per year. The solver stopped at a 1% tolerance; no network can cost less than \$5,746,870, so this one is within \$51,560 of the best possible."*

### 6.2  Why some models are slow, and what can be done *(optional reading)*

*Not assessed and not covered in the video.*

Three features make an integer model slow to solve.

- **Size.** More switches mean a larger tree. The Midwest model has 12,550 binary variables; the original Plano model has 28.
- **A weak relaxation.** When the relaxation is far from the integer optimum, as in the Plano single-sourcing model of §2.2 (18.6%), the bound starts far from the answer and has a long way to rise. The Midwest relaxation is 3.7% below its optimum, and most of Figure 2's running time is spent closing that distance.
- **Many plans of nearly equal value.** At the end of the Midwest solve Gurobi had ten different networks within about \$6,500 of each other. Each must be ruled out by the bound before the best can be declared, and the bound must rise to within a few hundred dollars of the incumbent to do it.

The modeler has three responses. The first is to formulate tightly: choose the smallest valid linking constant (Week 5 §5) and avoid constraints that permit fractional plans the real problem would never allow. The second is to accept a gap deliberately, chosen by the considerations of §6.1 and reported. The third is to impose a time limit and report the gap the solver achieved. What the modeler should not do is report a time-limited or tolerance-limited answer as "the optimum."

---

## 7  Auditing an integer model

### 7.1  The routine, with one check added

The five-minute verification routine handed out in Week 1 applies to integer models without change: units, variable definitions, constraint count, a tiny instance, and one perturbed input. Integer models add a sixth check, made after the solve and before the answer is used.

6. **Status and gap.** Read `solve_result`, the settings passed to the solver, and the gap. State which of the three applies: proven optimal at the default tolerance, solved to a stated gap, or stopped at a limit with a stated gap. A report that says "optimal" without the other two is incomplete.

The first five checks catch a wrong model. The sixth catches a right model whose answer is being described as better than it is.

### 7.2  A worked audit

An AI tool was asked to write the AMPL model for Plano's single-sourcing problem of Week 5 §6. The response, constructed for this course, read in part:

> *Here is a clean single-sourcing facility location model. `Open[i]` is 1 if warehouse i is opened, and `Assign[i,j]` is 1 if region j is served from warehouse i. The capacity constraint ensures that no warehouse ships more than it can handle, and the solver will open only the warehouses needed.*
>
> ```
> subject to ServeOnce {j in REGIONS}: sum {i in SITES} Assign[i,j] = 1;
> subject to Capacity {i in SITES}:
>     sum {j in REGIONS} demand[j] * Assign[i,j] <= capacity[i];
> ```

The objective was written correctly. Solved on the Plano data, the model returns `solved` and a cost of \$123,400 per year, less than half the correct \$311,400.

The routine finds the error in three of its checks.

- **Check 2, variable definitions.** `Open[i]` is defined as "warehouse $i$ is leased." The reported plan has every `Open` value equal to 0, yet ships goods from all four sites. A site that is not leased is shipping. The variable does not mean in the model what the response says it means.
- **Check 3, constraint count.** The constraints written in English for Week 5 §6 were: each region is served once; a site ships no more than its capacity; *a site ships nothing unless it is open*. That is three conditions. The model expresses two. The capacity constraint lacks the factor `Open[i]` on its right-hand side, which is the linking constant of Week 5 §5 and the only connection between the two sets of variables.
- **Check 4, tiny instance.** The Plano instance is itself small enough to check, and its answer is known from Week 5: \$311,400. A model reporting \$123,400 on it is not to be believed.

Check 6 would *not* have caught this error. The status was `solved` and the gap was zero. The solver had found the true optimum of the model it was given, which was the wrong model. The sixth check guards against overstated results; only the first five guard against wrong models, and an integer model needs both.

The correction is the one missing factor: `<= capacity[i] * Open[i]`. With it, the model returns \$311,400 and the three-site network of Week 5.

---

## 8  Summary — the Vocabulary of Week 6

| Term | Meaning |
|---|---|
| **LP relaxation** | The integer model with the whole-number requirements removed. Solves as a linear program. |
| **Bound** | A value the integer optimum cannot beat: an upper bound when maximizing, a lower bound when minimizing. The relaxation provides the first one. |
| **Branch tree** | The set of smaller problems a solver creates by splitting on fractional variables. Each is a **node**. |
| **Incumbent** | The best whole-numbered plan found so far. |
| **Optimality gap** | $\lvert \text{incumbent} - \text{bound} \rvert / \lvert \text{incumbent} \rvert$. A ceiling on how far the incumbent can be from optimal. |
| **`mipgap`** | The target gap at which the solver stops. Default 0.0001 (0.01%). |
| **`timelim`** | The running time, in seconds, after which the solver stops and returns its incumbent. |
| **`solved`** | The target gap was met. Optimal only to the stated tolerance. |
| **`limit`** | A time or work limit was reached first. The gap states the quality of the plan returned. |

Three points carry the week.

1. An integer solver's work consists of finding good plans and proving that no better plan exists. The second often takes longer than the first.
2. The gap is a guarantee on cost, stated in the same units as the objective. It says nothing about how similar the plan is to the optimal one.
3. A result is reported with its status, its settings and its gap, or it cannot be judged.

---

## Practice — Reading Integer Solver Output

Ungraded, and intended before Homework 5. Each item can be answered from these notes without a computer.

1. A maximization model's relaxation gives \$412,000. A solve stopped at a time limit reports an incumbent of \$398,500 and a bound of \$405,200. State the gap, the most the incumbent could be below the optimum, and what the relaxation value adds to what is already known.
2. A colleague reports: *"Gurobi says optimal, \$1.84 million."* List the three pieces of information needed before the claim can be accepted, and say how each is found in an AMPL notebook.
3. In Figure 2, between 93 and 158 seconds the incumbent did not change. What was the solver doing in that interval, and what would a manager have lost by stopping it at 93 seconds?
4. Explain, without reference to any algorithm, why the relaxation of a minimization model can never cost more than the integer optimum.
5. A warehouse-location model has been solved to a 1% gap. The regional director asks whether site S16 must be in the network. Describe how to answer the question with two solves.

---

## Sources and References

These notes were prepared with the assistance of Claude (Anthropic) and draw on the instructor's own ISYE 671 (Spring 2026) course materials, re-leveled for this course. No passage is copied from a textbook; the wording is original. The subject matter is standard operations research, and the optional reference texts treat it at the locations listed below. None is required reading.

**Where the reference texts treat this material.**

- Relaxations and branch and bound: Hillier & Lieberman, Ch. 12; Rardin, §§12.2–12.4; Taha, Ch. 9.

**Specific results, methods, data and tools.**

- Branch and bound for integer programs originates with Land & Doig (1960).
- Solver output, incumbents, bounds and gaps are as reported by Gurobi through AMPL.
- All companies and data are constructed for teaching.

**References.**

- Hillier, F. S., & Lieberman, G. J. (2021). *Introduction to Operations Research* (11th ed.). McGraw-Hill Education.
- Rardin, R. L. (2017). *Optimization in Operations Research* (2nd ed.). Pearson.
- Taha, H. A. (2023). *Operations Research: An Introduction* (11th ed.). Pearson.
- Land, A. H., & Doig, A. G. (1960). An automatic method of solving discrete programming problems. *Econometrica, 28*(3), 497–520.
- Fourer, R., Gay, D. M., & Kernighan, B. W. (2003). *AMPL: A Modeling Language for Mathematical Programming* (2nd ed.). Duxbury / Brooks–Cole.
- Gurobi Optimization, LLC. *Gurobi Optimizer Reference Manual.* https://www.gurobi.com
