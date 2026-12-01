# ISYE 504: Operations Research Models for ISYE Applications — Lecture Notes

## Week 5: Integer Optimization Models

**Northern Illinois University — Department of Industrial & Systems Engineering** | Fall 2026

**Instructor:** Dr. Ziteng Wang | **Week of:** September 21, 2026 | **Reading:** these notes; no lab this week.

**Learning objective:** Recognize decisions that are whole-number or yes-or-no, express logical conditions with binary variables, and formulate five standard integer model families: capital budgeting, covering, fixed charge, facility location and rostering.

*This lecture note was prepared with the assistance of Claude (Anthropic). The instructor is responsible for all content and any errors. Every figure below was computed with HiGHS (through SciPy) and confirmed by exhaustive enumeration wherever the model is small enough; all companies and data are constructed for this course.*

---

## 1  Decisions that come in whole units

The linear programs of Weeks 2 through 4 allow every decision variable to take any value in a range. A plan that makes 1,050.4 bezels or schedules 7.6 hours of overtime is acceptable to a linear program, and for many production and blending decisions the fraction is harmless: 1,050 bezels and 1,050.4 bezels are the same plan for practical purposes.

Many management decisions do not have this property. A warehouse is leased or it is not. A project is funded or it is not. A worker is hired as a whole person. When a decision is of this kind, the model must say so, and an **integer optimization model** is a linear model in which some or all of the variables are required to take whole-number values. Three cases are distinguished:

- A **pure integer program** requires every variable to be an integer.
- A **mixed-integer program** requires some variables to be integers and allows the rest to be continuous.
- A **binary program** restricts every variable to the values 0 and 1. Binary variables also appear in mixed-integer models alongside continuous ones, and most of this week's models are of that kind.

The objective and the constraints keep the linear form of Weeks 2–4. Only the permitted values of the variables change. That single change is responsible for everything new this week: it allows a model to express *logic*—either this or that, not both, only if—rather than only quantity. How a solver copes with the change, and why it can take far longer than a linear program, is the subject of Week 6. This week concerns formulation only.

### 1.1  Why rounding a linear-programming answer is not a method

The natural first idea is to solve the linear program and round. A small example shows why this fails.

**Earlville Trailer Works** builds two products in eight assembly bays, each bay holding one trailer for the week. A utility trailer earns \$700 and uses 4 welder-days; an enclosed trailer earns \$1,200 and uses 7 welder-days. The shop has 49 welder-days per week. With $u$ utility trailers and $e$ enclosed trailers, measuring profit in hundreds of dollars:

$$
\begin{aligned}
\max\quad & 7u + 12e \\
\text{s.t.}\quad & u + e \le 8 && \text{(bays)} \\
& 4u + 7e \le 49 && \text{(welder-days)} \\
& u,\ e \ge 0 \text{ and integer.}
\end{aligned}
$$

Dropping the integer requirement gives the linear-programming answer $u = 2\tfrac{1}{3}$, $e = 5\tfrac{2}{3}$, with a profit of \$8,433 per week. Rounding each value to the nearest whole number gives $(2, 6)$, which needs $4(2) + 7(6) = 50$ welder-days: one more than the shop has. Rounding both values down gives $(2, 5)$, which is feasible and earns \$7,400.

The integer optimum is $(0, 7)$: seven enclosed trailers, no utility trailers, and \$8,400 per week. It is \$1,000 a week better than the rounded-down plan and only \$33 below the linear-programming figure. The second-best integer plan, $(3, 5)$, earns \$8,100.

Two lessons follow. First, the nearest rounded point can be infeasible, and the nearest feasible rounded point can be far from optimal. Second, and more important for management, the integer optimum is not a small adjustment of the continuous one: it recommends a different product mix altogether. When the decisions are whole units, the model must be told so.

In this example rounding at least begins from quantities. In most of this week's models the integer variables are yes-or-no switches. A "rounded" answer to such a model has no meaning at all: a value of 0.7 for "lease this warehouse" does not round to a decision.

---

## 2  Binary variables as switches

A binary variable is a switch: $y = 1$ if an action is taken and $y = 0$ if it is not. Two properties make switches useful. A sum of switches counts how many actions are taken, and a switch multiplied by a constant can turn a quantity on or off. Linear constraints built on these two properties express the logical conditions that management states in words, such as "at most four," "only if," and "nothing without the setup."

---

## 3  Capital budgeting — Marengo Controls

**The decision.** Marengo Controls, a maker of industrial control panels, is reviewing eight capital projects for the next two fiscal years. Each project is either funded in full or not at all. Each requires a known spend in each year and returns a known net present value (NPV). All figures are in thousands of dollars.

| $j$ | Project | Year 1 spend | Year 2 spend | NPV |
|---|---|---|---|---|
| 1 | Robotic welding cell | 300 | 100 | 420 |
| 2 | Electrical service upgrade | 120 | 0 | 60 |
| 3 | ERP system, vendor A | 200 | 150 | 380 |
| 4 | ERP system, vendor B | 150 | 150 | 330 |
| 5 | Paint line retrofit | 0 | 250 | 300 |
| 6 | Warehouse racking | 80 | 40 | 110 |
| 7 | Vision inspection system | 150 | 60 | 240 |
| 8 | Machine guarding program | 60 | 30 | 70 |

The capital budget is \$650,000 in Year 1 and \$450,000 in Year 2. Three further conditions come from the operating side of the business:

1. The robotic cell cannot run on the existing electrical service; it requires the upgrade.
2. Only one ERP system will be bought.
3. The engineering staff can lead at most four projects in the two-year window.

**Variables.** $x_j = 1$ if project $j$ is funded, $0$ otherwise, for $j = 1, \dots, 8$.

**Formulation.** Writing $a_{1j}$ and $a_{2j}$ for the spend in each year and $v_j$ for the NPV:

$$
\begin{aligned}
\max\quad & \sum_{j=1}^{8} v_j x_j \\
\text{s.t.}\quad & \sum_{j=1}^{8} a_{1j} x_j \le 650 && \text{(Year 1 budget)} \\
& \sum_{j=1}^{8} a_{2j} x_j \le 450 && \text{(Year 2 budget)} \\
& x_1 \le x_2 && \text{(robotic cell requires the upgrade)} \\
& x_3 + x_4 \le 1 && \text{(one ERP system)} \\
& \sum_{j=1}^{8} x_j \le 4 && \text{(engineering staff)} \\
& x_j \in \{0, 1\}, \quad j = 1, \dots, 8.
\end{aligned}
$$

A model with only a budget constraint is the **knapsack** structure: items of known value and size are chosen to fill a limited capacity. With one budget row per year, as here, it is a multidimensional knapsack. The three operating conditions are the logic that makes it a portfolio model rather than a ranking.

**Reading the logic.** The constraint $x_3 + x_4 \le 1$ counts the ERP systems funded and allows at most one. Changing the relation or the right-hand side gives the other counting conditions: $\sum_{j \in G} x_j \ge k$ requires at least $k$ of a group $G$, and $\sum_{j \in G} x_j = k$ requires exactly $k$. The staffing limit is the same construction applied to all eight projects.

The dependency $x_1 \le x_2$ forces $x_1 = 0$ when $x_2 = 0$, and leaves $x_1$ free when $x_2 = 1$. Its direction is the most common error in this family: $x_2 \le x_1$ would state that the electrical upgrade requires the robotic cell. A reliable check is to substitute the one case the sentence forbids, here $x_1 = 1$ and $x_2 = 0$, and confirm that the constraint rejects it.

**The answer.** The optimal portfolio funds the robotic cell, the electrical upgrade, the paint line retrofit and the vision system, for a total NPV of \$1,020,000. It spends \$570,000 in Year 1 and \$410,000 in Year 2. The optimum is unique. The next-best feasible portfolio is worth \$920,000.

The plan leaves \$80,000 of Year 1 money and \$40,000 of Year 2 money unspent, and the reason is the staffing limit. Each of the three operating conditions changes the answer, and the way each one changes it shows what the condition is protecting against:

| Condition removed | Portfolio the model would choose | NPV | What is wrong with it |
|---|---|---|---|
| Robotic cell requires the upgrade | 1, 5, 6, 7 | \$1,070,000 | Funds a robotic cell with no power to run it |
| One ERP system | 3, 4, 6, 7 | \$1,060,000 | Buys two ERP systems |
| At most four projects | 1, 2, 5, 6, 7 | \$1,130,000 | Requires engineering leadership the firm does not have |

Every one of these wrong models solves without complaint and reports a *higher* value than the correct one. A missing logical constraint does not make a model fail. It makes the model optimistic. The last row is the one worth raising with management: the staffing limit costs \$110,000 in NPV, which is an argument for a fifth project lead and not merely a modeling detail.

**A benefit that requires both projects.** Suppose the robotic cell and the vision system could share a fixture worth an additional \$50,000, but only if both were funded. A new binary variable $z$, meant to equal 1 exactly when $x_1 = x_7 = 1$, adds $50z$ to the objective, together with

$$ z \le x_1, \qquad z \le x_7, \qquad z \ge x_1 + x_7 - 1. $$

The first two constraints prevent the model from claiming the benefit unless both projects are funded. The third forces $z = 1$ when both are. Because $z$ carries a positive value in a maximization, the solver already sets $z$ as large as the first two constraints permit, so those two suffice here. The third is required when $z$ carries a cost.

---

## 4  Covering — Mendota Farm Equipment

**The decision.** Mendota Farm Equipment services dealers across ten sales territories in north-central Illinois. It will lease service depots at some of seven candidate sites, labeled A through G. A territory is *covered* if a depot is within 45 minutes' drive. The table lists, for each territory, the candidate sites that cover it, together with each site's annual lease cost.

| Territory | Covered by sites | | Site | Annual lease (\$K) |
|---|---|---|---|---|
| 1 | A, D | | A | 40 |
| 2 | A, B | | B | 35 |
| 3 | A, C | | C | 60 |
| 4 | B, D | | D | 45 |
| 5 | B, C, G | | E | 40 |
| 6 | C, E | | F | 50 |
| 7 | C, E, G | | G | 45 |
| 8 | D, F | | | |
| 9 | E, F | | | |
| 10 | F, G | | | |

Writing $N_i$ for the set of sites that cover territory $i$ (so $N_1 = \{A, D\}$), the table is the entire data of the model.

### 4.1  Minimum-cost cover

**Variables.** $x_j = 1$ if a depot is leased at site $j$.

**Formulation.** With $c_j$ the lease cost of site $j$:

$$
\begin{aligned}
\min\quad & \sum_{j} c_j x_j \\
\text{s.t.}\quad & \sum_{j \in N_i} x_j \ge 1 && \text{for each territory } i = 1, \dots, 10 \\
& x_j \in \{0, 1\}.
\end{aligned}
$$

Territory 1, for example, contributes the constraint $x_A + x_D \ge 1$. There is one constraint per territory, and each reads "at least one of the sites that can reach this territory is open."

**The answer.** The least-cost cover leases sites A, B, E and F, at \$165,000 per year. It is unique. The next-cheapest cover, A, D, E and G, costs \$170,000.

Site C is not in the answer, even though it covers four territories, more than any other site. In the optimal cover, A and B are already open for territories 1, 2 and 4, and together they reach C's territories 3 and 5. Site E, at \$40,000, reaches C's other two territories, 6 and 7, and also territory 9, which C cannot reach. The cheapest cover that includes C costs \$185,000. Ranking candidate sites by how much each one covers, which is a common manual approach, would have opened C first.

### 4.2  Three constraint types with one shape

The covering constraint has two close relatives that differ only in the relation sign:

- **Covering**, $\sum_{j \in N_i} x_j \ge 1$: at least one. Each territory is served at least once.
- **Packing**, $\sum_{j \in N_i} x_j \le 1$: at most one. For example, no two selected activities may use the same resource.
- **Partitioning**, $\sum_{j \in N_i} x_j = 1$: exactly one. For example, each order is assigned to exactly one truck.

Choosing among the three is a modeling judgment, and the wrong choice changes the question. A covering requirement written as a partition, for instance, forbids a territory from being reached by two depots. For the Mendota data that version has no feasible solution at all. For other data it may solve and return a needlessly expensive plan.

### 4.3  Maximum coverage under a depot limit

Suppose the budget allows only **two** depots. Complete coverage is then impossible, and the question becomes which territories to leave uncovered. The territories differ in importance. Last year's service calls were:

| Territory | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Calls | 120 | 80 | 150 | 90 | 200 | 110 | 170 | 60 | 130 | 100 | 1,210 |

**Variables.** $x_j = 1$ if site $j$ is leased. $z_i = 1$ if territory $i$ is counted as covered.

**Formulation.** With $w_i$ the call volume of territory $i$:

$$
\begin{aligned}
\max\quad & \sum_{i=1}^{10} w_i z_i \\
\text{s.t.}\quad & z_i \le \sum_{j \in N_i} x_j && \text{for each territory } i \\
& \sum_{j} x_j \le 2 \\
& x_j,\ z_i \in \{0, 1\}.
\end{aligned}
$$

The first constraint generalizes the dependency of §3 to several sites: a territory may be counted as covered only if at least one site that reaches it is open.

**The answer.** Sites C and F cover 920 of the 1,210 calls, and the optimum is unique. Territories 1, 2 and 4 are left uncovered, which is 290 calls. Site C, the site the minimum-cost model rejected, is now the first choice: when depots are scarce, the site that reaches the most demand is exactly what matters. The two models ask different questions of the same data, and neither answer is a modification of the other.

---

## 5  Fixed charge: make or buy — Somonauk Plastics

**The decision.** Somonauk Plastics molds three parts for an appliance customer: a housing, a bezel and a clip. Each part can be molded in-house or bought from an outside molder. Molding a part in-house in a given week requires setting up its tooling, which incurs a fixed setup cost however many units are made. The press is available 120 hours per week.

| Part $p$ | Weekly demand $d_p$ | In-house cost $c_p$ (\$/unit) | Purchase price $q_p$ (\$/unit) | Press hours $a_p$ (h/unit) | Setup cost $f_p$ (\$/week) |
|---|---|---|---|---|---|
| Housing | 800 | 2.10 | 3.40 | 0.06 | 600 |
| Bezel | 1,500 | 0.90 | 1.60 | 0.04 | 700 |
| Clip | 3,000 | 0.20 | 0.45 | 0.01 | 500 |

**Why a linear program cannot state this.** The in-house cost of part $p$ is $f_p + c_p x_p$ if $x_p > 0$ units are made and zero if none are made. That cost function jumps at zero. A linear objective has no way to represent a jump, but a binary switch does.

**Variables.** $x_p$ = units made in-house, $w_p$ = units bought, and $y_p = 1$ if part $p$ is tooled this week.

**Formulation.**

$$
\begin{aligned}
\min\quad & \sum_{p} \left( c_p x_p + q_p w_p + f_p y_p \right) \\
\text{s.t.}\quad & x_p + w_p = d_p && \text{for each part } p \text{ (meet demand)} \\
& \sum_{p} a_p x_p \le 120 && \text{(press hours)} \\
& x_p \le M_p\, y_p && \text{for each part } p \text{ (no production without setup)} \\
& x_p,\ w_p \ge 0, \quad y_p \in \{0, 1\}.
\end{aligned}
$$

The constraint $x_p \le M_p y_p$ links a quantity to a switch. When $y_p = 0$ it forces $x_p = 0$. When $y_p = 1$ it reads $x_p \le M_p$, which should not restrict production at all. The number $M_p$ is a **linking constant**, and in this course "big-M" refers only to this constant. The objective charges $f_p$ whenever $y_p = 1$, and the linking constraint forces $y_p = 1$ whenever any units are made. The model is never tempted to set $y_p = 1$ without producing, because doing so only adds cost.

**Choosing $M_p$.** The linking constant must be large enough never to cut off a plan the business would accept, and no larger than necessary, since an oversized constant makes the model much harder to solve (Week 6). The standard choice is the smallest value guaranteed not to bind, derived from the data. Two bounds on $x_p$ are available here. In-house production can never usefully exceed demand, so $x_p \le d_p$. It also cannot exceed the press capacity, so $x_p \le 120 / a_p$. For housings these bounds are 800 and 2,000, and the smaller one, $M_{\text{Housing}} = 800$, is the right linking constant. The same reasoning gives $M_{\text{Bezel}} = 1{,}500$ and $M_{\text{Clip}} = 3{,}000$.

**A minimum run.** If a part, once tooled, had to be run for at least $\ell_p$ units, the linking constraint would gain a lower companion:

$$ \ell_p\, y_p \le x_p \le M_p\, y_p. $$

Production is then either zero or between $\ell_p$ and $M_p$. The same form expresses a minimum order quantity or a minimum throughput for an open facility.

**The answer.** The optimal plan molds all 800 housings and all 1,500 bezels in-house and buys all 3,000 clips. The weekly cost is \$5,680, against \$6,470 for buying everything. The press is used 108 of its 120 hours. The tooling decision is unique: every other combination of setups costs more.

The clip is the part with the largest saving per press hour: $(0.45 - 0.20)/0.01 = \$25.00$ per hour, against \$21.67 for housings and \$17.50 for bezels. It is nonetheless bought. After housings and bezels, 12 press hours remain, enough for 1,200 clips, which would save \$300 against a \$500 setup. Making room for more clips means cutting bezel production, and the next paragraph shows that this costs more too. A ranking of parts by savings per hour, the natural linear-programming logic, points to the wrong part.

That point can be made exact. If the setup costs are ignored, the model becomes a linear program. It makes all housings, 1,050 bezels and all 3,000 clips, and reports a variable cost of \$3,945. That plan requires all three setups, however, and once they are charged it costs \$5,745: \$65 a week more than the integer optimum.

**Why the switch must be binary.** If $y_p$ is allowed to take fractional values, the model reports \$5,535 with $y_{\text{Bezel}} = 0.7$. It has paid 70 percent of a setup to make 1,050 bezels. No plan corresponds to that figure. The integer requirement is what makes the setup cost behave like a setup cost.

**What a wrong $M$ does.** Suppose the linking constant for housings is set at 500, perhaps copied from a typical batch size. The model still solves. It returns a plan that makes 500 housings, buys the other 300, and, with press time freed, now tools and makes all 3,000 clips. The plan looks reasonable, and the cost is \$5,820: \$140 a week more than necessary. Nothing in the problem limits housings to 500. The cap exists only because $M$ was chosen without checking it against the data. This is the characteristic failure of big-M models: an invented restriction, delivered silently, in a plan that looks plausible.

---

## 6  Facility location — Plano Distribution

**The decision.** Plano Distribution will serve six customer regions from a network of warehouses. Four candidate sites are available, each with an annual fixed operating cost and an annual throughput capacity. Demand is in thousands of units per year, and shipping costs are in dollars per unit.

| Site $i$ | Fixed cost $f_i$ (\$K/yr) | Capacity $u_i$ (K units/yr) |
|---|---|---|
| Aurora | 90 | 900 |
| Joliet | 70 | 700 |
| Rockford | 60 | 600 |
| Peoria | 50 | 500 |

| Shipping cost $c_{ij}$ (\$/unit) | R1 | R2 | R3 | R4 | R5 | R6 |
|---|---|---|---|---|---|---|
| Aurora | 0.10 | 0.12 | 0.20 | 0.25 | 0.30 | 0.18 |
| Joliet | 0.14 | 0.08 | 0.10 | 0.22 | 0.28 | 0.24 |
| Rockford | 0.22 | 0.26 | 0.30 | 0.08 | 0.15 | 0.20 |
| Peoria | 0.30 | 0.28 | 0.18 | 0.24 | 0.10 | 0.12 |
| **Demand $d_j$ (K units/yr)** | 200 | 250 | 150 | 300 | 180 | 220 |

Facility location is the transportation model of Week 2 (§5.5) with a fixed-charge decision attached to each source. The transportation part decides how goods flow. The binary part decides which sources exist.

**Variables.** $y_i = 1$ if site $i$ is opened. $x_{ij}$ = thousands of units shipped from site $i$ to region $j$ per year.

**Formulation.**

$$
\begin{aligned}
\min\quad & \sum_{i} f_i y_i + \sum_{i}\sum_{j} c_{ij} x_{ij} \\
\text{s.t.}\quad & \sum_{i} x_{ij} = d_j && \text{for each region } j \text{ (meet demand)} \\
& \sum_{j} x_{ij} \le u_i\, y_i && \text{for each site } i \text{ (capacity, only if open)} \\
& x_{ij} \ge 0, \quad y_i \in \{0, 1\}.
\end{aligned}
$$

The capacity constraint does two jobs at once. It is a linking constraint in the sense of §5, with the site's capacity serving as its natural linking constant, and it is also the capacity limit of an open site. Because the units are thousands of items and the costs are dollars per item, the objective is in thousands of dollars.

**The answer.** The optimal network opens Joliet and Rockford, at an annual cost of \$292,000: \$130,000 in fixed costs and \$162,000 in shipping. Joliet serves regions R1, R2 and R3 in full and 100,000 units of R6. Rockford serves R4 and R5 in full and the remaining 120,000 units of R6. The optimal flows are unique. The next-best choice of sites, Joliet, Rockford and Peoria, costs \$311,400.

Joliet and Rockford together have exactly 1,300,000 units of capacity, which equals total demand, so both run full. Two full sites leave no slack, so one region has to take whatever capacity remains on each side. The model chooses R6, the region where the two sites' shipping costs are closest (\$0.24 against \$0.20 per unit), so dividing it costs the least.

**Single sourcing.** Many firms require each customer region to be served from one warehouse, for reasons of accountability, lead-time consistency and simpler order handling. The flow variables then become assignments: $z_{ij} = 1$ if region $j$ is served entirely from site $i$. The model changes in two places:

$$
\sum_{i} z_{ij} = 1 \ \text{ for each region } j, \qquad \sum_{j} d_j\, z_{ij} \le u_i\, y_i \ \text{ for each site } i,
$$

with shipping cost $c_{ij} d_j z_{ij}$ in the objective. The first constraint is a partition in the sense of §4.2. Under single sourcing, the optimal network opens a third site, Peoria, and costs \$311,400 per year, which is \$19,400 more. Joliet and Rockford could still serve every region whole, but only by moving regions to more expensive lanes, at \$346,000 per year. A third site is the cheaper way to comply. The split of R6 was not a modeling accident. It was worth \$19,400 a year, and a single-sourcing policy is a decision to pay that amount for its operating benefits. The model puts a price on the policy. It does not decide whether the policy is worth having.

---

## 7  Shift rostering — Belvidere Cold Storage

The covering model of Week 2 (§5.3) staffed an inbound dock by shift start, and its answer happened to come out in whole people; the notes there warned that other requirements could produce fractional staff, and that rounding up is feasible but frequently not optimal. This section supplies the model that settles the question.

**The decision.** Belvidere Cold Storage runs its warehouse seven days a week. Each full-time employee works five consecutive days followed by two days off. The number of employees required on each day is:

| | Mon | Tue | Wed | Thu | Fri | Sat | Sun |
|---|---|---|---|---|---|---|---|
| Required $r_t$ | 10 | 9 | 11 | 13 | 17 | 14 | 13 |

The firm wants the smallest workforce that meets every day's requirement.

**Variables.** $x_i$ = number of employees whose five-day stretch *starts* on day $i$. These are general integers, not binaries: they count people.

Choosing start days as the variables, rather than "workers on Monday," is the formulation step that makes the model work. Headcount on a given day is not a decision in its own right. It is the consequence of how many people started on each of the five days ending on that day.

**Formulation.**

$$
\begin{aligned}
\min\quad & \sum_{i} x_i \\
\text{s.t.}\quad & \sum_{i \,\in\, S_t} x_i \ge r_t && \text{for each day } t \\
& x_i \ge 0 \text{ and integer},
\end{aligned}
$$

where $S_t$ is the set of start days whose five-day stretch includes day $t$. The week wraps around, and the constraints must reflect that. As in the dock model of Week 2, where the 2:00 a.m. crew also covered the 6:00 a.m. block, Monday is worked by employees who started on Thursday, Friday, Saturday, Sunday or Monday:

$$ x_{\text{Thu}} + x_{\text{Fri}} + x_{\text{Sat}} + x_{\text{Sun}} + x_{\text{Mon}} \ge 10. $$

A formulation that stops each stretch at Sunday, so that a Friday starter is treated as working only Friday through Sunday, is the characteristic error in this model. It solves, and it recommends far more staff than necessary.

**The answer.** The requirements total 87 worker-days, and each employee supplies 5. Any roster therefore needs at least $87/5 = 17.4$ employees, and since employees are whole people, at least 18. The linear-programming version of the model reports exactly 17.4. The integer model finds a roster with 18, so 18 is optimal. One such roster is:

| Start day | Mon | Tue | Wed | Thu | Fri | Sat | Sun | Total |
|---|---|---|---|---|---|---|---|---|
| Employees starting | 2 | 1 | 7 | 2 | 5 | 0 | 1 | 18 |
| Employees on duty | 10 | 9 | 11 | 13 | 17 | 15 | 15 | |

The roster supplies 90 worker-days against 87 required: one extra person on Saturday and two on Sunday. Other 18-person rosters exist. The optimal headcount is unique, but the roster that achieves it is not, which leaves management free to choose among equally efficient schedules on grounds the model does not see, such as employee preference.

A continuous answer of 17.4 employees is not a staffing plan. In this example the rounded-up bound happens to be achievable, but that is a property of these data. Nothing guarantees it in general, and a roster built by rounding each start-day value independently can overshoot considerably. The integer model is what establishes that 18 suffices.

---

## 8  Recognizing the structure

Most integer models encountered in practice are one of the five families above, or a combination of them. The first question to ask of a new problem is what kind of yes-or-no decision it contains.

| The decision sounds like… | Family | Binary variable means | Signature constraint |
|---|---|---|---|
| "Which of these projects do we fund?" | Capital budgeting (knapsack) | Project funded | Budget: $\sum a_j x_j \le b$, plus logic |
| "Where do we put service points so everyone is reached?" | Covering | Site opened | $\sum_{j \in N_i} x_j \ge 1$ per customer |
| "Do we tool up for this, or buy it?" | Fixed charge | Setup incurred | $x \le M y$ |
| "Which warehouses do we open, and who do they serve?" | Facility location | Site opened | $\sum_j x_{ij} \le u_i y_i$ |
| "How many people start on each shift?" | Rostering | (General integer) | Coverage by start-time pattern |

The families also combine. Facility location is fixed charge attached to a transportation model.

### 8.1  Where integer formulations go wrong

The errors below share one property: the model still solves. Each one therefore needs to be checked deliberately, following the Five-Minute Verification Routine from Week 1, rather than discovered from solver output.

1. **A logical condition is missing.** Every sentence of the problem statement that begins "only if," "not both," "at most," or "requires" should map to at least one constraint, and every constraint should trace back to a sentence. A missing one makes the model optimistic, as §3 shows.
2. **A dependency points the wrong way.** $x_B \le x_A$ and $x_A \le x_B$ say opposite things. The test is to substitute the forbidden case and confirm that the constraint rejects it (§3).
3. **The linking constant is too small.** A big-M below the largest sensible value of the quantity it controls is an invented cap (§5). Each $M$ should be traced to a demand, a capacity or a budget in the data.
4. **The switch has no cost.** A binary variable that turns on capacity must carry its fixed cost in the objective. Otherwise opening is free. The model may then open sites it does not need, and it reports a cost that omits their fixed charges.
5. **The wrong relation sign on a set constraint.** A covering requirement written as a partition, or a packing condition written as a cover, changes the question being asked (§4.2).
6. **A cyclic structure is cut at the boundary.** In rostering and other repeating schedules, the last period feeds the first. Writing out one boundary constraint in full, as for Monday in §7, is the check.
7. **Integrality has been left off, or an answer has been rounded.** A fractional switch, such as 70 percent of a setup (§5) or 17.4 workers (§7), is not a plan. Nor is a rounded continuous answer guaranteed to be feasible or near optimal (§1.1).

---

## 9  Summary — the Vocabulary of Week 5

| Term | Meaning |
|---|---|
| **Integer variable** | A variable restricted to whole numbers, such as a headcount. |
| **Binary variable** | An integer variable restricted to 0 or 1; a yes-or-no switch. |
| **Pure / mixed-integer program** | All variables integer / some integer and some continuous. |
| **Knapsack** | Choosing items of known value and size to fill a limited capacity. |
| **Covering, packing, partitioning** | Set constraints requiring at least one, at most one, exactly one. |
| **Fixed charge** | A cost incurred once if an activity is used at any positive level. |
| **Linking constant (big-M)** | The constant $M$ in $x \le M y$; the smallest value guaranteed not to restrict any sensible plan. |
| **Relaxation** | The same model with integrality dropped; its value bounds the integer optimum. |

---

## Practice — Recognizing and Formulating

Ungraded, and intended before Homework 4. For each situation, name the family from §8, define the decision variables in words with their type, and write the one constraint that carries the logic. None needs to be solved.

1. A county must choose which of nine road projects to fund from a fixed bond issue; two of the projects are alternative designs for the same bridge.
2. A clinic network wants every ZIP code in its region within 20 minutes of a walk-in clinic, using as few clinics as possible.
3. A brewery can run a canning line next month only if it pays \$8,000 to lease the line; if it runs, it must produce at least 40,000 cans.
4. A food distributor must decide which of five cross-dock sites to open and which sites serve each of its 30 customer accounts.
5. A hospital pharmacy staffs a 24-hour operation with eight-hour shifts starting every four hours, and needs whole numbers of pharmacists.

---

## Sources and References

These notes were prepared with the assistance of Claude (Anthropic) and draw on the instructor's own ISYE 671 (Spring 2026) course materials, re-leveled for this course. No passage is copied from a textbook; the wording is original. The subject matter is standard operations research, and the optional reference texts treat it at the locations listed below. None is required reading.

**Where the reference texts treat this material.**

- Integer and binary programming formulations: Hillier & Lieberman, Ch. 12 (§12.2, applications of binary variables; §12.3, fixed charges); Rardin, Ch. 11; Taha, Ch. 9.
- Capital budgeting (Rardin, §11.2); covering (§11.3); fixed charges (§11.1); facility location (§11.6); shift rostering (§4.4).

**Specific results, methods, data and tools.**

- The figures were computed with the HiGHS solver (Huangfu & Hall, 2018) called through SciPy (Virtanen et al., 2020).
- All companies and data are constructed for teaching.

**References.**

- Hillier, F. S., & Lieberman, G. J. (2021). *Introduction to Operations Research* (11th ed.). McGraw-Hill Education.
- Rardin, R. L. (2017). *Optimization in Operations Research* (2nd ed.). Pearson.
- Taha, H. A. (2023). *Operations Research: An Introduction* (11th ed.). Pearson.
- Huangfu, Q., & Hall, J. A. J. (2018). Parallelizing the dual revised simplex method. *Mathematical Programming Computation, 10*(1), 119–142.
- Virtanen, P., et al. (2020). SciPy 1.0: Fundamental algorithms for scientific computing in Python. *Nature Methods, 17*, 261–272.
