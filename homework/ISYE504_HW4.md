# ISYE 504 — Operations Research Models for ISYE Applications

## Homework 4 — Integer Formulation

Northern Illinois University · Fall 2026 · Dr. Ziteng Wang

*This assignment was prepared with the assistance of Claude (Anthropic). The instructor is responsible for all content and any errors.*

**Learning objective.** Formulate integer models with logical conditions, linking constraints and set constraints, check a proposed plan against a formulation by hand, and audit an AI-written integer model (Week 5).

---

This set is **formulation only**. No model is solved and no notebook is submitted. Each problem asks for a complete integer formulation written in algebraic symbols, in the style of the Week 5 notes. Some parts then ask for a written check of a proposed plan against that formulation. Four problems, 25 points each, 100 points in total. Due date posted in the course LMS.

**What each formulation must contain.**

- A definition of every decision variable, in words, with its units and its type (continuous, integer or binary).
- The objective, with a label.
- Every constraint, each labeled with the sentence of the problem statement it comes from.
- The value chosen for every linking constant (big-M), and the data it comes from.

Handwritten or plain-text mathematics is acceptable if it is legible.

**Use of AI.** AI tools may be used on any part of this set, under the course policy: disclose how each tool was used and include a shareable link to the complete chat history. Parts that check a specific plan against a formulation are graded on the reasoning shown, not only on the verdict. **Problem 4 is an audit of AI-generated work.** It is graded on whether the error is located and its consequence is explained correctly.

---

## Problem 1 — Byron Water Utility: capital plan with conditions (25 points)

*Topic: capital budgeting, logical constraints, a "both together" benefit.*

Byron Water Utility is choosing capital projects for the next two years. Each project is funded in full or not at all. All figures are in thousands of dollars.

| $j$ | Project | Year 1 spend | Year 2 spend | Value to the utility |
|---|---|---|---|---|
| 1 | Well 4 rehabilitation | 180 | 0 | 50 |
| 2 | Treatment plant option A: expand existing plant | 400 | 300 | 600 |
| 3 | Treatment plant option B: new membrane plant | 300 | 450 | 500 |
| 4 | SCADA controls, phase 1 | 120 | 60 | 180 |
| 5 | SCADA controls, phase 2 | 0 | 200 | 190 |
| 6 | Water main replacement | 250 | 150 | 310 |
| 7 | Water tower repainting | 90 | 40 | 160 |

The capital budget is \$700,000 in Year 1 and \$550,000 in Year 2. In addition:

- (i) The state requires a treatment upgrade, and the utility will build **exactly one** of the two treatment options.
- (ii) SCADA phase 2 cannot be funded unless SCADA phase 1 is also funded.
- (iii) The board requires **at least two** of the three distribution projects: well rehabilitation, main replacement and tower repainting.
- (iv) If both the main replacement and SCADA phase 1 are funded, their crews share trenching, which adds \$60,000 of value.

**(a)** (4 pts) Define the decision variables, including any variable needed for condition (iv).

**(b)** (12 pts) Write the complete formulation.

**(c)** (5 pts) The finance director proposes funding projects 1, 2, 5 and 7, which has a value of \$1,000,000. Check this plan against **each constraint** of your formulation in turn, showing the arithmetic for the two budget constraints. State which constraints it satisfies and which it violates.

**(d)** (4 pts) Condition (iv) can be written with two constraints or with three. State the constraints your formulation uses for it. Explain why, in this maximization model, the third constraint of the "both together" pattern can be omitted, and describe a situation in which it could not be.

---

## Problem 2 — Dixon Parts Distribution: single-source location (25 points)

*Topic: facility location, fixed charges, two-sided linking, single sourcing.*

Dixon Parts Distribution will serve five dealer regions from warehouses at one or more of three candidate towns. Company policy requires that **each region be served entirely from one warehouse**. Any warehouse that is opened must handle **at least 250,000 units per year**, or it will not be staffed. Demand is in thousands of units per year, and shipping costs are in dollars per unit.

| Site | Fixed cost (\$K/yr) | Capacity (K units/yr) |
|---|---|---|
| Dixon | 120 | 600 |
| Sterling | 90 | 450 |
| Freeport | 80 | 400 |

| Shipping cost (\$/unit) | R1 | R2 | R3 | R4 | R5 |
|---|---|---|---|---|---|
| Dixon | 0.20 | 0.15 | 0.25 | 0.30 | 0.35 |
| Sterling | 0.10 | 0.25 | 0.18 | 0.40 | 0.45 |
| Freeport | 0.40 | 0.35 | 0.30 | 0.12 | 0.15 |
| **Demand (K units/yr)** | 150 | 220 | 90 | 180 | 130 |

**(a)** (4 pts) Define the decision variables. State the type of each variable and explain why single sourcing determines that type.

**(b)** (12 pts) Write the complete formulation, minimizing total annual cost.

**(c)** (4 pts) Identify the constraint or constraints that link a warehouse's workload to its open-or-closed decision. State the linking constant each one uses, and explain why the minimum-throughput requirement cannot be expressed by the capacity constraint alone.

**(d)** (5 pts) A manager proposes serving R1, R2 and R3 from Dixon and R4 and R5 from Freeport, with Sterling closed. Check the plan against the capacity and minimum-throughput constraints, and compute its total annual cost (fixed plus shipping), showing the arithmetic.

---

## Problem 3 — Rock River Valley EMS: coverage with a double-coverage rule (25 points)

*Topic: covering, maximum coverage, a covering requirement of two.*

Rock River Valley EMS can staff **three** ambulance stations, chosen from six candidate sites labeled P through U. A town is covered by a site if the site can reach it within the response-time standard. Populations are in thousands.

| Town | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|
| Population (K) | 12 | 4 | 9 | 3 | 6 | 5 | 2 | 7 | 3 |
| Covered by sites | P, Q | P, R | Q, R, U | P, S | Q, S | R, T | R, U | S, T | T, U |

**(a)** (3 pts) Define the decision variables.

**(b)** (10 pts) Formulate the model that chooses three stations to **maximize the population covered**.

**(c)** (6 pts) Towns 1 and 3 hold the county's two hospitals and must each be covered by **at least two** stations. Add this requirement to your formulation. Then state what the requirement forces for town 1 specifically, using only the coverage table.

**(d)** (6 pts) A county commissioner proposes sites P, Q and T, which together cover 49,000 residents, every town except town 7. Check this proposal against your constraints from part (c) and state whether it is acceptable. In two or three sentences, explain what the double-coverage rule trades away, in terms a county board would understand.

---

## Problem 4 — Part C, The Trap: an AI-written roster (25 points)

*Topic: rostering with general integers; auditing an AI formulation.*

Hampshire Distribution staffs a seven-day warehouse. Every full-time employee works **five consecutive days and then has two days off**. The daily requirements are:

| | Mon | Tue | Wed | Thu | Fri | Sat | Sun |
|---|---|---|---|---|---|---|---|
| Required | 12 | 11 | 10 | 11 | 15 | 14 | 9 |

An operations analyst asked an AI assistant to build and solve the model. The relevant part of the response is reproduced below. **It contains exactly one substantive error.**

> **Decision variables.** Let $x_{\text{Mon}}, x_{\text{Tue}}, \dots, x_{\text{Sun}}$ be the number of employees who begin their five-day work stretch on each day. These are non-negative integers.
>
> **Objective.** Minimize total employees: $\min\ x_{\text{Mon}} + x_{\text{Tue}} + x_{\text{Wed}} + x_{\text{Thu}} + x_{\text{Fri}} + x_{\text{Sat}} + x_{\text{Sun}}$.
>
> **Constraints.** An employee who starts on a given day works that day and the following four days. The daily coverage constraints are:
>
> | Day | Employees on duty | Requirement |
> |---|---|---|
> | Mon | $x_{\text{Mon}}$ | $\ge 12$ |
> | Tue | $x_{\text{Mon}} + x_{\text{Tue}}$ | $\ge 11$ |
> | Wed | $x_{\text{Mon}} + x_{\text{Tue}} + x_{\text{Wed}}$ | $\ge 10$ |
> | Thu | $x_{\text{Mon}} + x_{\text{Tue}} + x_{\text{Wed}} + x_{\text{Thu}}$ | $\ge 11$ |
> | Fri | $x_{\text{Mon}} + x_{\text{Tue}} + x_{\text{Wed}} + x_{\text{Thu}} + x_{\text{Fri}}$ | $\ge 15$ |
> | Sat | $x_{\text{Tue}} + x_{\text{Wed}} + x_{\text{Thu}} + x_{\text{Fri}} + x_{\text{Sat}}$ | $\ge 14$ |
> | Sun | $x_{\text{Wed}} + x_{\text{Thu}} + x_{\text{Fri}} + x_{\text{Sat}} + x_{\text{Sun}}$ | $\ge 9$ |
>
> **Result.** The solver reports an optimal solution of **26 employees**: 12 starting on Monday and 14 starting on Friday. Every daily requirement is met. I recommend a workforce of 26.

**(a)** (10 pts) Locate the error. State which constraints are wrong and why, and write the **corrected Monday constraint** in full.

**(b)** (8 pts) The recommended plan satisfies every constraint in the AI's own model, so a check of the solution against the model would pass. Describe a check from the Five-Minute Verification Routine that exposes the problem *without solving anything*. Carry it out using the daily requirements above, and state what it shows about 26 employees.

**(c)** (7 pts) The corrected model's optimum is 17 employees, achieved, for example, by starting 3 on Monday, 2 on Tuesday, 3 on Wednesday, 3 on Thursday, 4 on Friday, 2 on Saturday and 0 on Sunday. Verify by hand that this roster meets every daily requirement. Is the AI's 26-employee plan *feasible* in reality? At a fully loaded cost of \$52,000 per employee per year, state how much more than necessary adopting the AI's recommendation would have cost the company each year.
