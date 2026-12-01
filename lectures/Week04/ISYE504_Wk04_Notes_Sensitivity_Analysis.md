# ISYE 504: Operations Research Models for ISYE Applications — Lecture Notes

## Week 4: Sensitivity Analysis of Linear Programs

**Northern Illinois University — Department of Industrial & Systems Engineering** | Fall 2026

**Instructor:** Dr. Ziteng Wang | **Week of:** September 14, 2026 | **Reading:** these notes, then the lab notebook.

**Learning objective:** Read the shadow prices, right-hand-side ranges and objective-coefficient ranges that a solver reports for a linear program, state what each one licenses a manager to conclude, and re-solve the model when the report is not enough.

*This lecture note was prepared with the assistance of Claude (Anthropic). The instructor is responsible for all content and any errors. Every figure below was produced by AMPL with Gurobi and cross-checked with an independent solver.*

---

## 1  The Answer Is Not the End

Week 3 closed with a solved model: Kishwaukee Fabrication should make 200 brackets, 150 housings and 60 drive frames next week, for a contribution margin of \$15,700. That plan is correct for the numbers in `allocation.dat`. None of those numbers is certain. The margins rest on cost allocations, the capacities on attendance and machine availability, and every one of them will be different next week.

A plan that is optimal for one set of estimates is therefore only half an answer. The other half is a statement of how the answer depends on the estimates, and it is what a plant manager actually asks for:

1. **Which resource is worth more of, and how much more?** Overtime, a second shift and a rented machine all have a price. The model can say what an additional hour is worth.
2. **How far can a number move before that answer stops holding?**
3. **How wrong can a margin be before the plan itself should change?**

*Sensitivity analysis* is the name for answering these questions from a solved model. For a linear program the solver computes most of what is needed at no additional cost, as a by-product of finding the optimum, and reports it on request. This week covers two families of that output: what happens when a **right-hand side** changes — a capacity, a demand, a contract quantity — and what happens when an **objective coefficient** changes — a margin or a cost.

The model is the Week 2 §5.1 formulation, unchanged:

$$
\begin{aligned}
\max\quad & 20x_1 + 42x_2 + 90x_3 && \text{(\$ per week)}\\
\text{s.t.}\quad & 0.5x_1 + 0.8x_2 + 2.0x_3 \le 340 && \text{(machining, hours)}\\
& 0.2x_1 + 0.6x_2 + 1.0x_3 \le 190 && \text{(welding, hours)}\\
& 0.1x_1 + 0.2x_2 + 0.5x_3 \le 80 && \text{(inspection, hours)}\\
& x_1 \ge 120 && \text{(contract, brackets)}\\
& x_1,\, x_2,\, x_3 \ge 0
\end{aligned}
$$

with $x_1$, $x_2$, $x_3$ the brackets, housings and frames produced next week. In the general form of Week 2, $c_j$ is the margin on product $j$, $a_{rj}$ the use of resource $r$ per unit of product $j$, and $b_r$ the amount of resource $r$ available.

---

## 2  Binding Constraints and Slack

The first question to put to any solution is which constraints it presses against.

| Constraint | Right-hand side | Used by the plan | Slack |
|---|---|---|---|
| Machining (h) | 340 | 340 | 0 |
| Welding (h) | 190 | 190 | 0 |
| Inspection (h) | 80 | 80 | 0 |
| Contract (brackets) | 120 | 200 | 80 |

A constraint is **binding** when the plan uses all of it: its slack is zero. All three departments are binding. The contract is not; the plan makes 80 more brackets than the customer requires. For a $\le$ constraint the unused amount is called *slack*; for a $\ge$ constraint the excess over the requirement is called *surplus*. AMPL reports both under the single name `slack`.

The distinction matters because only a binding constraint is holding the objective back. Loosening a non-binding constraint changes nothing: the contract could be cut from 120 brackets to zero and the plan would stay at 200 brackets and \$15,700. Every question about what additional resource is worth is therefore a question about the binding constraints.

---

## 3  Shadow Prices

**The shadow price of a constraint is the change in the optimal objective value per unit increase in its right-hand side, all other data held fixed.** Solvers also call it the *dual value* or *dual*; the three terms mean the same number. This course writes it $\pi_r$ for constraint $r$.

For Kishwaukee:

| Constraint | Shadow price $\pi_r$ | Reading |
|---|---|---|
| Machining | \$20 per hour | One more machining hour raises weekly margin by \$20 |
| Welding | \$30 per hour | One more welding hour raises weekly margin by \$30 |
| Inspection | \$40 per hour | One more inspection hour raises weekly margin by \$40 |
| Contract | \$0 per bracket | Changing the contract quantity by one bracket changes nothing |

Three properties follow from the definition.

**A shadow price has units, and they are the objective's units divided by the constraint's units.** Machining is worth \$20 *per hour*, not \$20. The distinction is not pedantic: a rate reported as if it were a total is the form in which shadow prices are most often misused.

**A non-binding constraint has a shadow price of zero.** The contract has 80 brackets of surplus, so a small change in it cannot affect the plan. The converse does not hold, and it is a common error: a binding constraint *can* report a zero shadow price, which then says nothing about what happens if that constraint is tightened.

**The sign is set by the direction in which the objective moves.** In a maximization, more of a scarce resource can only help, so a binding capacity constraint has a positive shadow price. In a minimization, raising a requirement — a demand that must be met, a specification that must be achieved — raises cost, and the shadow price is positive; raising an amount available — a supply, a budget — lowers cost, and the shadow price is negative. The reading rule never changes: the shadow price is the rate of change of the objective as the right-hand side increases.

**What a shadow price is for.** It is the most that should be paid for one more unit of the resource. Overtime in the welding department is worth buying at any price below \$30 an hour, and not at any price above it. A shadow price is a price ceiling for a purchase decision, stated in the objective's own currency.

---

## 4  How Far a Shadow Price Holds: Right-Hand-Side Ranging

A shadow price is a rate, and like any rate it holds only over an interval. The solver reports that interval as a **right-hand-side range**: the lowest and highest values of $b_r$ over which $\pi_r$ stays constant.

| Constraint | Current $b_r$ | Shadow price | RHS range | Allowable decrease | Allowable increase |
|---|---|---|---|---|---|
| Machining (h) | 340 | \$20 | 332 to 370 | 8 | 30 |
| Welding (h) | 190 | \$30 | 160 to 220 | 30 | 30 |
| Inspection (h) | 80 | \$40 | 75.71 to 82 | 4.29 | **2** |

Inspection is the most valuable resource per hour, and also the one whose value runs out fastest.

### 4.1  The rate expires: an inspection sweep

The meaning of the range is clearest when the model is re-solved for a sequence of inspection capacities, one hour apart, with everything else fixed.

| Inspection hours | 76 | 77 | 78 | 79 | **80** | 81 | 82 | 83 | 84 | 86 |
|---|---|---|---|---|---|---|---|---|---|---|
| Optimal margin (\$) | 15,540 | 15,580 | 15,620 | 15,660 | **15,700** | 15,740 | 15,780 | 15,780 | 15,780 | 15,780 |
| Gain from the previous hour (\$) | — | 40 | 40 | 40 | 40 | 40 | 40 | 0 | 0 | 0 |

The margin climbs a straight line at \$40 an hour and then goes flat at exactly 82 hours, the upper end of the reported range. The reason is visible in the plan. To use additional inspection time with machining and welding still full, the plan shifts production away from brackets and housings and toward frames: at 82 hours it makes 120 brackets, 130 housings and 88 frames. Brackets have then reached the contract floor of 120, and the shift can go no further. Beyond that point additional inspection hours cannot be used and are worth nothing.

The general statement: **the endpoints of a right-hand-side range are the values at which the set of binding constraints changes.** Inside the range the same constraints bind and the same rate applies. At the endpoint something new binds, or something stops binding, and the rate changes.

### 4.2  Why the range matters: twenty extra hours

Kishwaukee is offered 20 additional hours in one department of its choosing. The shadow prices rank inspection first. Multiplying through and then checking by re-solving:

| Department | Shadow price | Prediction (20 h × price) | Allowable increase | Actual gain (re-solved) |
|---|---|---|---|---|
| Machining | \$20 | \$400 | 30 | \$400 |
| Welding | \$30 | \$600 | 30 | **\$600** |
| Inspection | \$40 | \$800 | 2 | **\$80** |

Where the offer lies inside the range, the prediction is exact. Where it does not, the prediction is wrong by a factor of ten, and the ranking inverts: welding, not inspection, is the right place for the hours. **A shadow price multiplied by a quantity is valid only if the quantity lies within the allowable range.** Checking the range is the step that makes the multiplication legitimate.

### 4.3  The range is not symmetric

The allowable decrease on inspection is 4.29 hours, not 2. Below 75.71 hours the loss per hour rises to \$180: losing six inspection hours, from 80 to 74, costs \$480, not the \$240 that six times \$40 suggests. Outside its range a shadow price **overstates the gain** from adding a resource and **understates the loss** from removing one. Both errors point in the same direction — toward optimism — which is why they survive review.

---

## 5  Objective-Coefficient Ranging

The second question concerns the margins. For each variable the solver reports an **objective-coefficient range**: the interval over which $c_j$ can move, all other data held fixed, without changing the optimal plan.

| Product | Current margin $c_j$ | Units in plan | Objective-coefficient range |
|---|---|---|---|
| Bracket | \$20 | 200 | \$18.00 to \$21.00 |
| Housing | \$42 | 150 | \$36.00 to \$46.00 |
| Frame | \$90 | 60 | \$87.14 to \$100.00 |

Two things change when a margin moves, and the range governs only one of them.

**Inside the range, the plan does not change, but the objective value does.** A housing margin of \$44 instead of \$42 leaves the plan at 200, 150 and 60 and raises the weekly margin by $2 \times 150 = \$300$, to \$16,000. Within the range the objective changes at a rate equal to the variable's value in the plan.

**Outside the range, the plan changes.** A sweep of the housing margin makes the boundaries concrete:

| Housing margin (\$) | 34 | 36 | 37 | 40 | **42** | 44 | 46 | 47 |
|---|---|---|---|---|---|---|---|---|
| Brackets | 200 | 200 | 200 | 200 | **200** | 200 | ‡ | 371.4 |
| Housings | 0 | ‡ | 150 | 150 | **150** | 150 | ‡ | 192.9 |
| Frames | 120 | ‡ | 60 | 60 | **60** | 60 | ‡ | 0 |
| Weekly margin (\$) | 14,800 | 14,800 | 14,950 | 15,400 | **15,700** | 16,000 | 16,300 | 16,492.86 |

*‡ At exactly \$36 and \$46 two plans earn the same margin, and the solver may report either.*

Below \$36 housings are not worth making at all and frames take their place; above \$46 frames drop out. The width of the range is a statement of how much confidence the plan requires in the margin estimate. Brackets are the delicate case here: their range is \$18 to \$21, so an overhead allocation that is uncertain by more than a dollar upward is enough to change the recommended schedule.

**Reduced cost.** Every product in Kishwaukee's plan is made, so the question of a product that is *not* made does not arise here; it does in the exercise and in Homework 3. For a variable at zero, the solver reports a **reduced cost**: the amount by which its objective coefficient must improve before the variable would enter the plan. A product with a margin of \$300 and a reduced cost of −\$32 enters the plan at a margin of \$332, and the same figure appears as the upper end of that product's objective-coefficient range. The two are one fact reported twice. For a variable already in the plan the reduced cost is zero.

---

## 6  Sensitivity Output in AMPL

The model files do not change. One option line, added before the solve, asks Gurobi to compute the sensitivity information:

```python
m.option["gurobi_options"] = "sensitivity=1"
```

Each quantity is then read by name, with a suffix attached to the constraint or variable:

| Quantity | Symbol | AMPL | Applies to |
|---|---|---|---|
| Shadow price | $\pi_r$ | `Capacity.dual` | constraints |
| Slack or surplus | — | `Capacity.slack` | constraints |
| RHS range, lower and upper ends | — | `Capacity.down`, `Capacity.up` | constraints |
| Optimal value | $x_j$ | `Make.val` (or `Make`) | variables |
| Reduced cost | — | `Make.rc` | variables |
| Objective-coefficient range | — | `Make.down`, `Make.up` | variables |
| Margin, capacity | $c_j$, $b_r$ | `margin`, `capacity` | parameters in the `.dat` file |

The same suffixes `.down` and `.up` mean different things on the two kinds of entity: on a constraint they bracket the right-hand side, on a variable they bracket the objective coefficient. A whole family is read in one call:

```python
print(m.get_data("Capacity.dual, Capacity.slack, Capacity.down, Capacity.up").to_pandas().astype(float).round(2))
print(m.get_data("Make.val, Make.rc, Make.down, Make.up").to_pandas().astype(float).round(2))
```

The `.astype(float)` is a display matter only: `amplpy` returns whole-number results as integers, and without the conversion a no-limit value prints as a 101-digit integer rather than as `1e+100`.

Three features of the output are worth knowing before reading it.

- **A block of lines beginning `suffix ... OUT;`** appears when the solve runs. It is AMPL declaring the additional outputs Gurobi is about to return, and it is not an error.
- **`1e+100` means no limit** in that direction. Paper at Batavia Print & Bindery, in the exercise, has an RHS range whose upper end is `1e+100`: more paper is never worth anything to a plan that already has 120 thousand sheets unused.
- **A constraint on a single variable** — Kishwaukee's contract, $x_1 \ge 120$ — may report a range of `0` to `0`. The solver has treated it as a bound on $x_1$ rather than as a constraint and computed no range for it. Its dual and its slack are still correct; the range must be found from the slack, or by re-solving.

---

## 7  When the Report Is Not Enough: Re-Solve

Every question in §§4–5 whose answer lay outside a reported range was answered the same way: change one number, solve again, compare. Because the model and the data are in separate files, this requires no change to the model. The number can be edited in the `.dat` file, or overridden in Python after the data are read:

```python
m.get_parameter("capacity").set("inspection", 100)
```

A re-solve is always correct and takes a second. The sensitivity report is a shortcut that avoids it, valid inside its ranges and silent outside them. The discipline is to know which situation applies before multiplying: **inside the range, the report answers the question; outside it, only a re-solve does.** A sweep — the same re-solve repeated over a sequence of values, as in §4.1 — is the general tool when the question is where the answer changes.

---

## 8  Sensitivity Output and AI Tools

Two failures are characteristic, and both produce confident, well-formatted answers.

**Multiplication past the range.** Asked what 40 additional welding hours are worth to Kishwaukee, a tool given the report will commonly answer $40 \times \$30 = \$1{,}200$. The shadow price is correct and the arithmetic is correct. The allowable increase on welding is 30 hours; re-solving at 230 hours gives a gain of \$980. The error is always in the optimistic direction (§4.3).

**A zero read as free in both directions.** A tool told that a constraint has a shadow price of \$0 will often conclude that the constraint can be changed at no cost. That is true only within its range, or for a non-binding constraint, only up to its slack. Kishwaukee's contract is free to raise from 120 to 200 brackets; it is not free to raise to 250.

The audit in both cases is the same: locate the range, or the slack, and compare the quantity in the question against it.

---

## 9  Summary — the Vocabulary of Week 4

| Term | Meaning |
|---|---|
| **Sensitivity analysis** | How the optimal solution and objective depend on the data. |
| **Binding constraint** | A constraint with zero slack at the optimum. |
| **Slack / surplus** | Unused amount of a $\le$ constraint / excess over a $\ge$ requirement. AMPL: `.slack`. |
| **Shadow price (dual value)** | Change in the optimal objective per unit increase in a right-hand side. Carries units. AMPL: `.dual`. |
| **Right-hand-side range** | Interval of $b_r$ over which the shadow price is constant. AMPL: constraint `.down`, `.up`. |
| **Allowable increase / decrease** | Distance from the current $b_r$ to the upper / lower end of that range. |
| **Objective-coefficient range** | Interval of $c_j$ over which the optimal plan is unchanged. AMPL: variable `.down`, `.up`. |
| **Reduced cost** | For a variable at zero, the improvement in $c_j$ needed before it enters the plan. AMPL: `.rc`. |
| **Re-solve / sweep** | Changing a parameter and solving again; the answer when the question lies outside a range. |

The two rules that carry most of the weight: **check the range before multiplying a shadow price by a quantity**, and **inside an objective-coefficient range the plan holds but the objective value still moves.**

---

## Practice — Before the Lab

1. State the shadow price of Kishwaukee's welding constraint with its units, and give the most the plant should pay for one additional welding hour.

2. Machining capacity will fall from 340 to 335 hours next week because of scheduled maintenance. Using the report alone, state the effect on weekly margin, and say how the allowable decrease justifies using the report.

3. The same maintenance is extended and machining falls to 320 hours. Say what the report can and cannot conclude, and in which direction the true loss differs from 20 × \$20.

4. The bracket margin is revised from \$20 to \$20.50. State whether the plan changes and what the new weekly margin is.

5. The frame margin is revised from \$90 to \$85. State whether the plan changes, and what must be done to find the new plan.

6. A colleague argues that because the contract has a shadow price of \$0, Kishwaukee could accept a contract for 300 brackets at no cost. Identify the number that refutes this.

---

## Sources and References

These notes were prepared with the assistance of Claude (Anthropic) and draw on the instructor's own ISYE 671 (Spring 2026) course materials, re-leveled for this course. No passage is copied from a textbook; the wording is original. The subject matter is standard operations research, and the optional reference texts treat it at the locations listed below. None is required reading.

**Where the reference texts treat this material.**

- Sensitivity analysis, shadow prices and ranging: Hillier & Lieberman, §§7.1–7.2; Rardin, §§6.2–6.6; Taha, Ch. 3.

**Specific results, methods, data and tools.**

- Sensitivity output is read from AMPL with the Gurobi solver (Fourer, Gay & Kernighan, 2003).
- All companies and data are constructed for teaching.

**References.**

- Hillier, F. S., & Lieberman, G. J. (2021). *Introduction to Operations Research* (11th ed.). McGraw-Hill Education.
- Rardin, R. L. (2017). *Optimization in Operations Research* (2nd ed.). Pearson.
- Taha, H. A. (2023). *Operations Research: An Introduction* (11th ed.). Pearson.
- Fourer, R., Gay, D. M., & Kernighan, B. W. (2003). *AMPL: A Modeling Language for Mathematical Programming* (2nd ed.). Duxbury / Brooks–Cole.
- Gurobi Optimization, LLC. *Gurobi Optimizer Reference Manual.* https://www.gurobi.com
