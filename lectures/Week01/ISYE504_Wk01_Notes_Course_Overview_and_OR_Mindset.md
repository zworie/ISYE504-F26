# ISYE 504: Operations Research Models for ISYE Applications — Lecture Notes

## Week 1: Course Overview and the Operations Research Mindset

**Northern Illinois University — Department of Industrial & Systems Engineering** | Fall 2026

**Instructor:** Dr. Ziteng Wang | **Week of:** August 24, 2026 | **Reading:** none — these notes are the reading.

**Learning objective:** Define operations research, identify the parts of an optimization model in a verbal problem, and know how the course runs.

*This lecture note was prepared with the assistance of Claude (Anthropic). The instructor is responsible for all content and any errors.*

---

## 1  What Operations Research Is

Every operational decision has three parts: something you get to choose, something being maximized or minimized, and something off limits — a budget, a capacity, a contract, a promise. Operations research is writing those three things down precisely enough that a computer can search the possibilities you cannot search by hand.

> **Definition.** Operations research represents a decision as a mathematical model — decisions, an objective, and constraints — and uses computation to find and defend the best available course of action.

Three words in that definition matter. **Decision:** OR tells you what to *do*, not what will happen (that is forecasting). **Best available:** the honest claim is always "the best plan my model can see," not "the best conceivable." **Defend:** an unexplainable recommendation is worthless in an organization, however optimal.

### 1.1  What it is not

| It is not… | That field answers… | Where they meet |
|---|---|---|
| **Forecasting** | *What will happen?* | Forecasts supply the parameters an OR model consumes. |
| **Data analytics** | *What is going on in this data?* | Analytics ends with a dashboard; OR ends with a decision. |
| **Simulation** | *How would this system behave if I ran it?* | Simulation evaluates a design you propose; optimization searches for one. |
| **Statistics** | *What can I infer from a sample?* | Week 10 (Bayesian) sits closest, but the object is still a decision. |
| **Machine learning** | *What pattern can I learn from examples?* | Learning fits a function to data; optimization chooses an action subject to rules. |

One test decides which field you are in: **is there something I get to choose?** If not, it is a forecasting or estimation problem. If yes, it is an operations research problem.

---

## 2  Six Decisions, Six Model Families

Six decisions from six corners of an organization. Each is a standard model with a name, and each is a week of this course. For each, ask: *What is being chosen? What is maximized or minimized? What is off limits?* The settings below are illustrative — the decisions, not the companies, are the point — and each is worked in full in the week noted, not here.

### 2.1  What should the plant make next month?

A contract machine shop outside Rockford runs three CNC cells and makes four parts — two steel mounting brackets and two aluminum housings — for automotive and appliance customers. Each part earns a different margin and needs a different mix of cell time, bar stock, and a skilled setup operator whose hours are the real bottleneck in a busy week. The two aluminum housings both draw on one grade of extruded stock the supplier currently has on allocation, so they compete for a shared, limited input. And the plant manager has promised a standing weekly quantity of the lowest-margin bracket to an appliance customer she cannot afford to lose. Every Monday she must decide how many of each part to schedule so the week earns the most without breaking any of those limits.

| Component | In this decision |
|---|---|
| Decisions | Units of each of the four parts to make |
| Objective | Maximize total contribution margin |
| Limits | Cell hours, bar stock, setup-operator hours, the allocated aluminum stock, the volume promise |
| Why it is hard | The parts compete for the same resources in different proportions, so good plans are not obvious |

**Model family:** Linear optimization. **Weeks 2–4** build this in full; the two-product Carpenter's Dilemma in §3.6 is the warm-up.

### 2.2  Which capital projects get funded?

A regional hospital's capital committee meets each fall with more good ideas than money. This year: eleven requests against a budget that will fund perhaps four — a second MRI, an HVAC replacement for an aging wing, a parking structure, a nurse-call system, and more. Two of the requests are competing bids for the same electronic-records module, so at most one can be funded. Another — fitting out the new outpatient wing — makes no sense unless the backup-generator replacement is approved first. Each request promises a different return in patient throughput or avoided cost, and each draws on the budget in a different fiscal year. The committee is not choosing *how much* of each to buy; every request is simply in or out.

| Component | In this decision |
|---|---|
| Decisions | For each project, fund it or not — no partial funding |
| Objective | Maximize total projected value |
| Limits | Budget per fiscal year, mutual exclusivity, prerequisites |
| Why it is hard | Decisions are yes-or-no; forbidding fractional answers changes the mathematics substantially |

**Model family:** Integer optimization. **Weeks 5–6.**

### 2.3  What ships from where?

A beverage distributor supplies forty convenience-store and grocery accounts across northern Illinois from three distribution centers — DeKalb, Joliet, and Rockford. Every center-to-store lane has its own delivery cost that depends on distance and route; each center starts the week with a limited quantity of each product; each store has placed a firm order that must arrive complete. One lane is capped by a third-party carrier contract that limits how many pallets can move on it per week. The dispatcher decides how much of each store's order to fill from which center so the whole week's freight bill is as low as possible while every order is still filled.

| Component | In this decision |
|---|---|
| Decisions | How much to ship on each center-to-store lane |
| Objective | Minimize total freight cost |
| Limits | Supply at each center, each store's order, the capped lane |
| Why it is hard | Nothing, mathematically — this *network* structure is unusually easy to solve and unusually common, so it gets its own treatment |

**Model family:** Network models. **Weeks 7–8.**

### 2.4  The defect rate looks high — is the process actually broken?

An electronics contract manufacturer receives panels of circuit boards from an overseas supplier. History says about **4%** of incoming lots are genuinely out of spec. The automated optical inspection on the receiving dock catches a truly bad lot **90%** of the time, but it also false-alarms on a good lot about **8%** of the time. This morning a lot is flagged, and the line lead must decide: quarantine it, re-test, or release it to the floor. The instinct in the room is that a flagged lot is almost certainly bad, because the inspection "is 90% accurate." The actual probability tells a different story:

$$\frac{(0.04)(0.90)}{(0.04)(0.90) + (0.96)(0.08)} = \frac{0.036}{0.1128} \approx 0.32.$$

**About 32%, not 90%.** Two out of three flagged lots are fine. The intuition is off by a factor of three, and it fails predictably — people ignore how rare the condition is to begin with.

| Component | In this decision |
|---|---|
| Decisions | Quarantine, re-test, or release |
| Objective | Minimize expected cost |
| Limits | What the evidence supports |

**Model family:** Bayesian modeling. **Week 10.**

### 2.5  Replace the machine now, or run it another month?

The spindle on a CNC machining center wears with use. Right now it runs true, but over months it drifts from good, to visibly worn, to the edge of failure — and a failure mid-cut scraps the part and costs a shift to repair. The maintenance lead can replace the spindle during any planned weekend at a known cost, or gamble on a few more weeks of production. The choice comes back every month, and today's choice changes the condition the machine is in next month. So what the lead really needs is not a single call but a standing **policy**: for each condition the spindle can be in, run it or replace it, chosen so the long-run average cost per month is as low as possible.

| Component | In this decision |
|---|---|
| Decisions | A policy: for each spindle condition, run or replace |
| Objective | Minimize long-run average cost per month |
| Limits | Which conditions follow which, and with what probability |
| Why it is hard | Today's action changes tomorrow's situation, so no single choice can be evaluated in isolation |

**Model family:** Markov chains, then Markov decision processes. **Weeks 11–12.**

### 2.6  How many people belong at the service desk?

A shared-services IT help desk fields walk-ups and tickets for a mid-size company. There is a line at 9 a.m., when everyone logs in, and nobody at 3 p.m. Adding a technician costs a salary; not adding one costs waiting time, paid by everyone in the queue. The counterintuitive part is in the numbers. A single-server desk with arrivals of 9 per hour and service of 10 per hour is busy 90% of the time; the average number in the system is **9** and the average time is **60 minutes**. Drop arrivals to 5 per hour (50% utilization) and those fall to **1** and **12 minutes**. Halving the load cut congestion ninefold — nobody worked faster.

| Component | In this decision |
|---|---|
| Decisions | How many technicians to staff, and when |
| Objective | Balance staffing cost against waiting cost |
| Limits | Budget, available staff, a service-level promise |
| Why it is hard | Congestion is wildly nonlinear in utilization, so "we are at 90%, so 10% from trouble" is catastrophically wrong |

**Model family:** Queuing systems. **Week 13.**

### 2.7  What the six have in common

Six decisions — production, finance, logistics, quality, maintenance, service — and in every case the same four moves:

1. **Recognize.** What kind of decision is this?
2. **Model.** Write down what you choose, what you want, and what you cannot do.
3. **Solve.** Hand it to a computer.
4. **Interpret.** Turn the output into a recommendation, with its assumptions attached.

Step 3 is a commodity — solvers are excellent and free to you here. Steps 1, 2, and 4 are where the value and the danger live, and they are what fifteen weeks are for.

---

## 3  The Anatomy of a Model

> **Before §3.6:** attempt `ISYE504_Wk01_Exercise_Carpenters_Dilemma.md` first — fifteen minutes, any tool including AI — and, if enrolled, post your answer in the course discussion forum. Section 3.6 solves that exact problem.

Every model in this course is built from four objects and judged by two words.

### 3.1  Decision variables

The quantities you get to choose — the things the solver may change. Identifying them is the first move in every model, and the one people skip.

> **Rule.** Every decision variable is defined in words, with units and time period, *before* it appears in any equation. Not "let $x$ and $y$ be tables and chairs," but "let $T$ = the number of oak dining tables produced next week."

This is enforced: on an exam, a model whose variables are not defined in words scores zero. Nearly every serious formulation error traces to a variable whose meaning was never pinned down, so it meant *produced* in the objective and *sold* in a constraint.

### 3.2  The objective function

The single quantity to maximize or minimize, in terms of the decision variables. Two things go wrong. **Direction:** minimizing cost and maximizing profit are not always the same recommendation, and a flipped objective produces a plausible answer to the wrong question. **Multiplicity:** real decisions have several objectives; part of modeling is deciding which one is *the* objective and which become constraints.

### 3.3  Constraints

Everything you are not allowed to do. Constraints are not only resources. In the carpenter problem of §3.6, four constraints come from four different places:

| Constraint | Where it comes from |
|---|---|
| Lumber available | A physical limit |
| Labor hours available | A workforce limit |
| At least four chairs per table | A **sales policy** — nothing physical |
| Whole units only | Common sense about furniture |

The constraints from policy, contract, or regulation are the ones most often left out, because they appear on no capacity report. When a model returns an answer a manager rejects as impossible, the usual cause is a missing constraint of this kind.

### 3.4  Parameters

The numbers you do not choose: margins, hours available, freight rates.

> **Rule.** If changing a number changes the *answer the model gives*, it is a parameter. If a number *is* the answer, it is a variable.

Where a parameter came from is part of your formulation. A model can be flawless and built on a number someone guessed in 2019, so you are expected to state the source. ("The case provided it" is acceptable only because these are teaching problems.)

### 3.5  Feasible and optimal

> **Definitions.** A **feasible** solution satisfies every constraint. An **optimal** solution is feasible and beaten by no other feasible solution on the objective.

Feasibility you can check yourself in a minute; optimality you cannot. When anyone hands you a plan — colleague, consultant, chatbot — "is this even legal?" is always answerable without help, and it catches a large share of bad recommendations.

### 3.6  Worked example: the Carpenter's Dilemma

A workshop makes two products from oak and sets next week's plan to maximize profit.

| | Profit/unit | Oak lumber | Skilled labor |
|---|---|---|---|
| Table | $100 | 20 board-feet | 5 hours |
| Chair | $30 | 5 board-feet | 2 hours |
| **Available** | — | **200 board-feet** | **40 hours** |

For every table, at least four chairs must be produced (the shop sells dining sets). Extra chairs are fine; production must be in whole units.

**Variables.** $T$ = tables produced next week; $C$ = chairs produced next week.

**Objective.** $\max \; 100\,T + 30\,C.$

**Constraints** — English first, then mathematics:

- Lumber limited: $20\,T + 5\,C \le 200.$
- Labor limited: $5\,T + 2\,C \le 40.$
- At least four chairs per table (a ratio, cleared of division): $C \ge 4\,T.$
- Whole units, nonnegative: $T,\; C \ge 0$ and integer.

Five conditions in English, five in the model — that correspondence is a check on the model.

**Solve.** $T = 3,\quad C = 12,\quad \text{profit} = \$660.$

### 3.7  Reading the solution

The plan is the least interesting output. Three facts are worth more.

**The lumber is not the binding limit.** The plan uses 120 of 200 board-feet; 40% goes untouched. Add fifty board-feet and nothing changes. The limit that matters is **labor**. The sales policy is satisfied *exactly* (twelve chairs for three tables) and makes "make only tables" illegal — but relaxing it to three chairs per table buys nothing, because labor, not the policy, blocks a shift toward tables. A constraint can be tight without being worth loosening; Week 3 tells the two apart.

**Labor is worth \$30 an hour at the margin.** Add one hour and the best plan is 3 tables, 13 chairs, \$690. That value — what one more unit of a limited resource is worth — is a **shadow price**, and it is the most useful thing an optimization model gives a manager. But it is local: add *ten* hours and profit rises to \$810, which is \$15 an hour, not \$30. Week 3 finds the range over which the price holds.

**Whole furniture costs about \$17.** Allowing fractions, the best plan is $T = 3.08$, $C = 12.31$, worth \$676.92. Requiring whole units costs $16.92 (2.5%) and changes the mathematics — will be addressed in "Integer programming models".

> **Extension.**
> **(a)** Overtime labor is available at \$18/hour, up to 10 hours. Given the shadow-price behavior above, should the shop buy it, and how much?
> **(b)** A distributor will take *dining sets only* — one table with exactly four chairs. Write the model. Predict whether profit rises or falls before solving.
> **(c)** If the policy changed to "at least three chairs per table," which of the three facts above would change, and how?

---

## 4  The Modeling Cycle

$$\text{situation} \rightarrow \text{model} \rightarrow \text{solve} \rightarrow \text{interpret} \rightarrow \text{act}$$

— then usually back to *model*, because interpreting the first answer shows what it was missing. Expect two or three loops; the second is much shorter than the first. An answer that feels wrong is the cycle working.

The effort is not distributed as the diagram suggests:

| Step | Share of real effort | Why |
|---|---|---|
| Situation → model | Most | Deciding what matters, what to leave out, where numbers come from |
| Solve | Almost none | One line of code, someone else's algorithm |
| Interpret → act | Large | Sensitivity, robustness, a recommendation someone acts on |

This is why the course grades formulation and interpretation far more heavily than computation.

**Model and solver are different things.** The **model** is the logic — variables, objective, constraints. The **solver** is the algorithm that searches for the best feasible point. You write models in **AMPL**, a modeling language built to look like the mathematics; you do not write solvers. **Gurobi**, a leading commercial engine provided to the class free through a course license, does the searching. That separation is why a working professional can do real optimization in four hours a week.

> **The Week 1 failure mode.** A solver returns the optimal solution to **the model you gave it**, not to the problem you have — quickly, confidently, and with no sign the two differ. That is the most common way an OR project fails. Section 7 is the discipline that catches it.

---

## 5  What the Course Covers, and What It Does Not

| Week | Topic | The question it answers |
|---|---|---|
| 1 | Course overview and the OR mindset | What is this, and what will I do? |
| 2 | Introduction to linear optimization | How do I turn a verbal problem into a model? |
| 3 | Solving linear optimization models | What is the solver doing, and what is its output worth? |
| 4 | More linear optimization models | How do I handle a model too big to type by hand? |
| 5 | Integer optimization models | What about yes-or-no decisions? |
| 6 | Solving integer models | When is "good enough" the right answer, on purpose? |
| 7 | Introduction to network models | What if the problem is a network? |
| 8 | Solving network models; midterm review | Flows, paths, and project schedules |
| 9 | *Midterm week — no lecture, lab, or homework* | — |
| 10 | Bayesian modeling | How should evidence change what I believe? |
| 11 | Markov chains | How does a system move between conditions over time? |
| 12 | Markov decision processes | What is the best *policy*, not just decision? |
| 13 | Queuing systems | Why does waiting explode as utilization rises? |
| 14 | Miscellaneous topics | *To be announced* |
| 15 | Course review | Given a decision, which model applies? |

---
## 6  Summary — the Vocabulary of Week 1

| Term | Meaning | In the carpenter model |
|---|---|---|
| Decision variable | What you choose | $T$, $C$ |
| Objective function | The one quantity to max or min | $100T + 30C$, maximized |
| Constraint | Something you cannot do | Lumber, labor, four-chair policy, integrality |
| Parameter | A number you supply | 100, 30, 20, 5, 200, 40, 4 |
| Feasible solution | Satisfies every constraint | $T=2$, $C=8$ — legal, $440 |
| Optimal solution | Feasible, unbeaten on the objective | $T=3$, $C=12$ — $660 |
| Tight constraint | Satisfied with no room to spare | The sales policy: $C = 4T$ exactly |
| Binding constraint | Tight *and* worth loosening | Labor — not the sales policy |
| Shadow price | What one more unit of a limited resource is worth | \$30 per labor hour; $0 per board-foot |
| Model | The logic — variables, objective, constraints | Written in AMPL |
| Solver | The algorithm that searches | Gurobi, which you do not write |

---

## Practice: Recognizing Operations Research Problems

For each scenario, write: **(a)** what is chosen, **(b)** the objective, **(c)** two constraints including one that is *not* a physical resource, **(d)** which model family from §2 applies, **(e)** one engineering question the model could answer. Ungraded, no computation — recognition is the skill.

**1.** A regional bakery supplies four grocery chains from one plant. Each line uses oven time, mixer time, and overnight refrigerated storage. One chain's contract requires a minimum weekly quantity regardless of profitability. Set next week's schedule.

**2.** A water utility must choose which six of nineteen aging pump stations to rehabilitate this year. Each has a cost and an estimated risk reduction. Two projects are alternatives for the same station; one cannot proceed unless a transmission main is replaced first.

**3.** A hospital's sterile processing tracks each instrument tray as *clean*, *in use*, *soiled*, or *in reprocessing*, moving daily between them. How many trays must it own to be confident of never running short in a normal week?

**4.** An automotive supplier learns its steel supplier had a furnace problem. Historically 6% of shipments are out of spec; a rapid test flags an out-of-spec coil 85% of the time and an in-spec coil 12% of the time. This shipment came back flagged.

**5.** A university IT help desk staffs two technicians. During finals, ticket volume doubles and the backlog grows through the day. Add a third technician for two weeks, extend hours, or triage differently?


---

## Sources and References

These notes were written for ISYE 504 and adapt the instructor's own materials from ISYE 671 (Linear Optimization and Network Flows) and ISYE 371 (Probabilistic Operations Research). No passage is copied from a textbook; the wording is original. What is *borrowed* is the standard subject matter of operations research — its definition, the model families, and the named results below — which is covered in any of the three reference texts. The company scenarios in §2 and the Practice section are invented to illustrate the ideas and are not drawn from any source.

**Standard material (found in the reference texts).** The definition of operations research and the phases of an OR study (§1, §4); linear programming, feasibility and optimality, sensitivity analysis and shadow prices (§3, §3.7); integer programming (§2.2); network-flow models (§2.3); Markov chains and Markov decision processes (§2.5); and queuing / waiting-line models (§2.6) are all standard, and are treated in the linear-programming, integer-programming, network, Markov-process, and queuing chapters of the reference texts. None is required reading for this course.

**Specific results and tools.**

- §2.4 — the posterior probability is a direct application of **Bayes' theorem** (standard probability). The reasoning error it exposes — judging a flagged lot by the test's accuracy while ignoring how rare defects are — is the **base-rate fallacy**, documented by Tversky & Kahneman (1974). The figures (4%, 90%, 8%) are illustrative.
- §2.6 — the waiting figures are computed from the standard single-server (M/M/1) results: average number in system $L = \rho/(1-\rho)$ and **Little's Law** $W = L/\lambda$ (Little, 1961). The example is adapted from the instructor's ISYE 371 notes.
- §3.6 — the Carpenter's Dilemma is a product-mix linear program, a textbook staple, adapted from an in-class exercise in the instructor's ISYE 671 course.
- §4 — **AMPL** is the modeling language of Fourer, Gay & Kernighan (2003); **Gurobi** is a commercial solver from Gurobi Optimization, LLC.

**Reference texts** (optional; all named in the syllabus).

- Hillier, F. S., & Lieberman, G. J. (2021). *Introduction to Operations Research* (11th ed.). McGraw-Hill Education.
- Taha, H. A. (2023). *Operations Research: An Introduction* (11th ed.). Pearson.
- Rardin, R. L. (2017). *Optimization in Operations Research* (2nd ed.). Pearson.

**Cited sources.**

- Little, J. D. C. (1961). A proof for the queuing formula: $L = \lambda W$. *Operations Research, 9*(3), 383–387.
- Tversky, A., & Kahneman, D. (1974). Judgment under uncertainty: Heuristics and biases. *Science, 185*(4157), 1124–1131.
- Fourer, R., Gay, D. M., & Kernighan, B. W. (2003). *AMPL: A Modeling Language for Mathematical Programming* (2nd ed.). Duxbury / Brooks–Cole.
- Gurobi Optimization, LLC. *Gurobi Optimizer Reference Manual.* https://www.gurobi.com
