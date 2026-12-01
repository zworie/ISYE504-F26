# ISYE 504 — Operations Research Models for ISYE Applications

## Homework 1 — Formulating Linear Optimization Models

Northern Illinois University · Fall 2026 · Dr. Ziteng Wang

*This assignment was prepared with the assistance of Claude (Anthropic). The instructor is responsible for all content and any errors.*

**Learning objective.** Translate five verbal business decisions into linear optimization models, and defend each formulation in words.

---

### AI use

**Permitted, and you must disclose it** per the syllabus policy — name the tool and model (for example "Gemini 3", "ChatGPT 5.2", or "Claude Sonnet 4.5") and include a sharable link to the complete chat and prompt history. A statement that you used none is also a disclosure, and is fine.

Be aware of what you are doing when you use one here. Week 2 §7 lists the translation step as the place these tools are least reliable: they read "at least four per unit" as "exactly four," they drop a constraint that appeared only in the last sentence of a paragraph, and they return a clean, confident, well-formatted model of a problem adjacent to the one you asked about. An assignment made entirely of formulations is therefore an assignment made entirely of the step where the tool is weakest and where its output looks most convincing.

You remain responsible for everything you submit and you must be able to defend it in office hours without your notes.

---

### Instructions — read before you start

1. **Define every decision variable in words** before it appears in mathematics: the thing, the time period where there is one, and the unit of measure. A formulation with undefined variables earns no credit on that problem, however correct the algebra.

2. **Label every constraint** with what it represents, and confirm its units. Add up the units on the left side; they must match each other and the right side.

3. **State non-negativity explicitly.** Most solvers assume it. Some do not. Write it down.

4. **Typesetting is not required.** Typesetted documents, markdown, Microsoft WORD, or legible handwriting photographed are all acceptable. Make sure your submission is clearly viewable.

5. **Submit one document** — PDF or Word. There is no notebook for this assignment.

6. Each problem is worth **20 points**, for **100 total**.

---

## Problem 1 · Product mix under shared capacity (20 points)

*Topic: resource allocation — Week 2, §5.1.*

Sycamore Plastics extrudes and assembles three products for electrical contractors: a conduit body, a junction box, and a weatherproof enclosure. Every unit passes through extrusion and then assembly, and the two departments are the plant's only real constraints next week.

The enclosure is the most profitable product, but the plant's distributor will not take more than 150 of them in a week. Separately, a long-standing customer holds a supply agreement for at least 100 conduit bodies per week.

| Product | Contribution margin ($/unit) | Extrusion (h/unit) | Assembly (h/unit) |
|---|---|---|---|
| Conduit body | 16 | 0.4 | 0.3 |
| Junction box | 25 | 0.6 | 0.5 |
| Weatherproof enclosure | 43 | 1.0 | 0.4 |
| **Available next week** | — | **390 h** | **250 h** |

**(a) (14 pts)** Define the decision variables in words and formulate the model: objective function, all constraints, and non-negativity. Label each constraint and confirm its units.

**(b) (6 pts)** Rank the three products by contribution margin per extrusion hour, and then rank them again by contribution margin per assembly hour. Show both rankings. **The two rankings do not agree.** Explain in two or three sentences why that disagreement means the optimal product mix cannot be read off either ranking, and state what the model does that a ranking cannot.

---

## Problem 2 · Blending to a specification (20 points)

*Topic: blending — Week 2, §5.2.*

A grounds-maintenance supplier blends a 2,000-pound batch of turf fertilizer from three nutrient materials and an inert filler. Fertilizer is specified by the percentage by weight of nitrogen (N), available phosphate (P₂O₅), and soluble potash (K₂O) in the finished blend. The four inputs have the guaranteed analyses below. Filler contributes no nutrients and is there to make the batch weight and spread evenly.

The finished batch must contain at least 20% and no more than 22% nitrogen, at least 5% phosphate, and at least 10% potash. The supplier wants the cheapest batch that meets the specification.

| Input | Analysis (N–P₂O₅–K₂O) | Cost ($/lb) | Available (lb) |
|---|---|---|---|
| Material A | 45–0–0 | 0.44 | 1,000 |
| Material B | 20–50–0 | 0.58 | 600 |
| Material C | 0–0–50 | 0.40 | 500 |
| Filler D | 0–0–0 | 0.07 | unlimited |

**(a) (14 pts)** Define the decision variables in words and formulate the model.

For the nitrogen constraint, **write the ratio form first and then show the algebra that clears the denominator**, even though the batch weight is fixed here and you could shortcut it. Do not skip that step — the habit is what the problem is teaching, and the shortcut stops working the moment batch size becomes a decision.

**(b) (6 pts)** The specification allows nitrogen anywhere from 20% to 22%. Explain why a cost-minimizing model will sit at one end of that range rather than in the middle, and identify which end and why. Two or three sentences, referring to the cost figures. Do not solve the model to answer this.

---

## Problem 3 · Days-off scheduling (20 points)

*Topic: covering — Week 2, §5.3; the divisibility assumption — Week 2, §4.*

A campus facilities call center operates seven days a week. Every operator works five consecutive days and then has two consecutive days off, so an operator whose week begins on Thursday works Thursday through Monday. Staffing requirements differ by day. The manager wants the smallest total staff that meets every day's requirement.

| Day | Mon | Tue | Wed | Thu | Fri | Sat | Sun |
|---|---|---|---|---|---|---|---|
| Operators required | 17 | 13 | 15 | 19 | 14 | 16 | 11 |

**(a) (14 pts)** Define the decision variables in words and formulate the model.

Be careful about what the variable counts. "Operators working on Wednesday" is a consequence of the schedule, not a decision the manager makes. State clearly, for each day, which starting days cover it — this mapping is most of the work, and getting it wrong is the standard failure on this model.

**(b) (6 pts)** This model is a linear program, so its solution need not come out in whole operators. Name the linear-programming assumption that a staffing decision violates, explain in one sentence why rounding every variable up is always feasible for a model of this shape, and state in one sentence why the rounded-up schedule is not necessarily the cheapest whole-number schedule.

---

## Problem 4 · Production planning over four quarters (20 points)

*Topic: multi-period planning and inventory balance — Week 2, §5.4.*

A plant builds gearbox housings against a firm four-quarter order book. Regular-time capacity is 1,100 units per quarter at a production cost of \$340 per unit. Beyond that, the plant can place up to 400 units per quarter with a qualified subcontractor at \$395 per unit, delivered in the same quarter. Finished units held from one quarter to the next cost \$18 each in storage, insurance, and capital.

There are 200 finished units on hand at the start of Q1, and the plant has committed to end Q4 with at least 100 units on hand. Backorders are not permitted — every quarter's demand must be met in that quarter.

| | Q1 | Q2 | Q3 | Q4 |
|---|---|---|---|---|
| Demand (units) | 900 | 1,300 | 1,600 | 1,100 |
| Regular capacity | 1,100 | 1,100 | 1,100 | 1,100 |
| Subcontract capacity | 400 | 400 | 400 | 400 |

**(a) (14 pts)** Define the decision variables in words — you will need three per quarter — and formulate the model. Write the inventory balance constraint **explicitly for each quarter**, not once with a subscript, and state in one sentence why it is an equality rather than an inequality.

**(b) (6 pts)** A plan that produces more in Q1 than Q1 demands is not a mistake. Identify the two cost figures whose comparison decides whether building ahead is worth it, state the comparison as an inequality in dollars per unit, and say which way it comes out here. Three or four sentences. The data given is sufficient; do not solve the model.

---

## Problem 5 · Distribution across a service region (20 points)

*Topic: transportation — Week 2, §5.5.*

A building-controls distributor supplies four service territories from three regional warehouses. Next month's warehouse availability and territory requirements are firm, and shipping cost is proportional to the number of cases moved on each lane.

| Shipping cost ($/case) | North | West | Central | South |
|---|---|---|---|---|
| Rockford | 4.20 | 6.10 | 5.40 | 8.90 |
| Aurora | 5.80 | 3.70 | 4.10 | 6.50 |
| Joliet | 7.40 | 5.20 | 3.90 | 4.60 |

| Warehouse | Available (cases) | | Territory | Required (cases) |
|---|---|---|---|---|
| Rockford | 320 | | North | 280 |
| Aurora | 450 | | West | 310 |
| Joliet | 280 | | Central | 240 |
| | | | South | 250 |

**(a) (14 pts)** Define the decision variables in words and formulate the model to minimize total shipping cost. You will need two indices; say what each one ranges over before you use it.

**(b) (6 pts)** Before any solver is involved, determine whether this model has a feasible solution at all. Show the check — it is two sums and a comparison. If the model is infeasible, state the shortfall, name one change to the *formulation* that would let the model return a usable answer instead of an error, and say in one sentence what that change means for the distributor as a business decision. Do not change the data.

## Submission checklist

- [ ] Five formulations, each with decision variables defined in words, constraints labeled, units confirmed, and non-negativity stated.
- [ ] Five short reasoning answers — parts (b) — answering the questions actually asked.
- [ ] An AI disclosure statement naming every tool and model used, with a sharable link to the complete chat history — or a statement that you used none.
- [ ] **No solver output, no notebook, and no optimal values.**
