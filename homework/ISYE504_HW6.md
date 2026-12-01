# ISYE 504 — Operations Research Models for ISYE Applications

## Homework 6 — Network Models (Weeks 7 and 8)

Northern Illinois University · Fall 2026 · Dr. Ziteng Wang

*This assignment was prepared with the assistance of Claude (Anthropic). The instructor is responsible for all content and any errors.*

**Learning objective.** Formulate a distribution problem as a network of nodes and arcs, write its flow-conservation equations and arc capacities, solve it in AMPL with one model file, read the plan node by node, and judge what a capacity costs; then solve shortest-path and maximum-flow problems directly with `networkx`, and read a minimum cut as a bottleneck.

---

### What is different about this assignment

Homework 4 graded integer formulation on paper and Homework 5 graded reading solver output. This set covers both network weeks. Problems 1 and 3 grade the Week 7 material: **writing the network down** (nodes, arcs, net demands, flow-conservation equations and capacities) and **writing it as an AMPL data file** that the Week 7 `network.mod` solves unchanged. Problem 2 grades the Week 8 material: shortest path and maximum flow, solved with `networkx` and no AMPL. Every number you report must be one your notebook printed.

The set is issued in Week 7 and spans both network weeks: Problems 1 and 3 can be completed after the Week 7 lab, and Problem 2 after the Week 8 lab. The due date was posted in the course LMS. This is the last homework before the midterm.

---

### AI use

**Permitted, and you must disclose it** per the syllabus policy — name the tool and model and include a sharable link to the complete chat and prompt history. A statement that you used none is also a disclosure, and is fine.

Problem 3 audits an AI-written model that passes the check the Week 7 lab taught. Whatever a tool tells you, the evidence graded on this set is **your notebook's output** and your reasoning from it.

You remain responsible for everything you submit and you must be able to defend it in office hours without your notes.

---

### Instructions — read before you start

1. **Use the starter notebook**, `ISYE504_HW6_Starter.ipynb`. It carries the setup cells, `network.mod` exactly as in the Week 7 notes §2.4 and lab, the node-account cell from the lab, and a cell for each part. **Do not edit `network.mod`.** Problem 2 needs only `networkx`.
2. **Write formulations in algebraic symbols** (single letters with subscripts), and data files with the AMPL names. Each problem gives the symbol for each node.
3. **Print `solve_result` first** on every AMPL solve, and read the plan only if it is `solved`.
4. **Report answers in the result cells** provided. The numbers there must be the numbers your notebook produced.
5. **Submit the notebook** — a shared link or an uploaded `.ipynb`. Run **Runtime → Restart and run all** first and confirm it runs clean on a fresh runtime. Every solve takes under a second.
6. **100 points**: Problem 1, 40; Problem 2, 35; Problem 3, 25. About 90 minutes across the two weeks. Due date posted in the course LMS.

---

## Problem 1 · Hampshire Packaging: two plants, two cross-docks (40 points)

*Topic: transshipment, flow conservation, the dummy sink, reading a plan node by node, minimum-cost flow with lane limits. Week 7 notes §§2–4 and §6; Week 7 lab Part 2.*

Hampshire Packaging makes corrugated shipping cases at two plants and supplies five customers. Freight moves directly from a plant to a customer on three lanes; everything else passes through one of two cross-docks, at Huntley and at Bolingbrook. Trucks also run from Huntley to Bolingbrook. Quantities are in pallets per week and costs in dollars per pallet.

*The company and its data are constructed for this assignment.*

| Node | Symbol | AMPL name | Supply | Demand |
|---|---|---|---|---|
| Hampshire plant | $H$ | `Hampshire` | 450 | |
| Sandwich plant | $S$ | `Sandwich` | 400 | |
| Huntley cross-dock | $U$ | `Huntley` | | |
| Bolingbrook cross-dock | $B$ | `Bolingbrook` | | |
| Rockford customer | $R$ | `Rockford` | | 150 |
| Elgin customer | $E$ | `Elgin` | | 180 |
| Schaumburg customer | $M$ | `Schaumburg` | | 160 |
| Naperville customer | $N$ | `Naperville` | | 140 |
| Joliet customer | $J$ | `Joliet` | | 120 |

| Arc | \$/pallet | Arc | \$/pallet | Arc | \$/pallet |
|---|---|---|---|---|---|
| $H \to U$ | 0.40 | $U \to R$ | 0.90 | $B \to M$ | 0.80 |
| $H \to B$ | 1.10 | $U \to E$ | 0.40 | $B \to N$ | 0.30 |
| $S \to U$ | 1.20 | $U \to M$ | 0.60 | $B \to J$ | 0.40 |
| $S \to B$ | 0.60 | $U \to B$ | 0.70 | $H \to R$ | 1.20 |
| | | | | $S \to N$ | 1.00 |
| | | | | $S \to J$ | 1.10 |

Write $x_{ij}$ for the pallets per week on the arc from node $i$ to node $j$, so that $x_{HU}$ is the flow from Hampshire to Huntley.

**(a) (7 pts)** Classify each of the nine nodes as a supply, demand or transshipment node and give its net demand $b_k$. Compare total supply with total demand, and state what must be added to the network before flow conservation can hold at every node (notes §2.3), with its net demand and arcs. Then state how many decision variables and how many conservation equations the completed model has, and why.

**(b) (7 pts)** Write the conservation equations for **Huntley**, **Bolingbrook** and **Schaumburg** in full, in symbols, in the form *flow in − flow out = net demand* (notes §2.1). Then state in words what the Bolingbrook equation requires.

**(c) (10 pts)** Complete `hampshire.dat` in the starter, in the layout of the lab's `elburn.dat` and including the dummy sink, and solve it with `network.mod`. Report the status, the weekly cost, every arc with positive flow, and the node account. Confirm with `num_instances()` that the counts match your answer to (a).

**(d) (6 pts)** From the plan: (i) which plant has unused capacity, and how much? Read the answer from the dummy sink's arcs. (ii) How many pallets pass through each cross-dock, and to whom do they go? (iii) The arc $U \to B$ carries nothing. Explain why, using the costs of the routes into Bolingbrook.

**(e) (10 pts)** Two lanes now have weekly limits: Hampshire → Huntley can carry at most **250** pallets (the cross-dock's inbound door appointments), and Bolingbrook → Naperville at most **90** (one carrier). Write the limits in a second data file, `hampshire_limits.dat`, read after `hampshire.dat` as in the Week 7 lab (`hampshire.dat` itself stays unchanged; Problem 3 uses it), and re-solve. Report (i) the status, the weekly cost and its increase over (c); (ii) which limits are full; (iii) how the supply of Schaumburg and of Naperville changed, and why each change was the cheapest response; (iv) how much capacity each plant now leaves unused.

---

## Problem 2 · Leland Fire Protection District: a route and an evacuation (35 points)

*Topic: shortest path and maximum flow, solved with `networkx`; the bottleneck; the link to minimum-cost flow. Week 8 notes §§1–5; Week 8 lab.*

*The district, the streets and the fairgrounds are constructed for this assignment.*

**The route.** An ambulance leaves the district station for the hospital. The dispatch plan lists every street segment in the direction an ambulance may drive it, with the usual driving time in minutes. Several segments are one-way.

| Segment | Minutes | Segment | Minutes |
|---|---|---|---|
| Station → N1 | 4 | N3 → Hospital | 6 |
| Station → N2 | 3 | N3 → N5 | 2 |
| N2 → N1 | 2 | N4 → N3 | 2 |
| N1 → N3 | 5 | N4 → Hospital | 8 |
| N2 → N4 | 7 | N5 → Hospital | 3 |
| N2 → N5 | 12 | | |

**The evacuation.** The grandstand at the district's Riverbend Fairgrounds empties through four plazas to a single exit gate. During an evacuation every walkway is used in one direction only, with the capacity shown in people per minute.

| Walkway | People/min | Walkway | People/min |
|---|---|---|---|
| Grandstand → G1 | 300 | G2 → G4 | 100 |
| Grandstand → G2 | 200 | G2 → G3 | 60 |
| G1 → G3 | 150 | G3 → Exit | 250 |
| G1 → G4 | 120 | G4 → Exit | 250 |

**(a) (12 pts)** Build the street network in `networkx` and find the quickest route from Station to Hospital and its time. State which graph type you used and why, and report the quickest time from Station to every intersection.

**(b) (15 pts)** Build the evacuation network. Report (i) the maximum evacuation rate; (ii) the bottleneck walkways reported by `nx.minimum_cut`, and confirm that their capacities add to the rate; (iii) which single walkway, widened by 50 people per minute, raises the rate most, and by how much. Explain in one or two sentences why widening the narrowest walkway, G2 → G3, is or is not the answer.

**(c) (8 pts)** (i) Give the net demands $b_k$ that make part (a) a minimum-cost flow problem in the form of Week 7. (ii) The fire marshal adds a rule that no more than 200 people per minute may pass through plaza G4. Explain why `nx.maximum_flow` cannot take this rule as written, and how the LP of Week 8 notes §3 would include it.

---

## Problem 3 · Part C Trap — an AI model that passes the count (25 points)

*Topic: auditing a network model against flow conservation. Week 7 notes §2.2 and §6; Week 7 lab Part 3.*

A colleague asked an AI tool to write the Hampshire model of Problem 1 "with a separate constraint for each kind of node, so the operations team can read it." The reply, and its model, are below. The model is already in the starter as `ai_hampshire.mod`; it solves with your `hampshire.dat` from Problem 1 after one extra line of data, `set HUBS := Huntley Bolingbrook;`, which the starter adds for you.

*This exchange is constructed for the assignment. It is representative of what such tools can produce, but it is not a transcript of a specific product.*

> **Assistant:** Here is a readable version with one constraint family per node type. Plants ship no more than they make; customers receive at least what they order; and at each cross-dock, nothing is held overnight, so **everything that arrives must leave**. There is exactly one constraint for every node, which you can confirm with `num_instances()`. Solved, it returns a weekly freight cost of **\$393**, which is **47% below** the plan you had before, because the cross-docks now consolidate freight more efficiently.
>
> ```
> set HUBS within NODES;
>
> subject to Plants {k in NODES diff HUBS: netdemand[k] < 0}:
>     sum {(k,j) in ARCS} Ship[k,j] <= -netdemand[k];
>
> subject to Customers {k in NODES: netdemand[k] > 0}:
>     sum {(i,k) in ARCS} Ship[i,k] >= netdemand[k];
>
> subject to Hubs {k in HUBS}:
>     sum {(i,k) in ARCS} Ship[i,k] <= sum {(k,j) in ARCS} Ship[k,j];
> ```

**(a) (6 pts)** Apply the count check of Week 7 notes §6. How many constraints does the AI model build, how many nodes are there, and what does the check conclude? State what this shows about the count check.

**(b) (9 pts)** Solve the AI model and run the node account on its plan. Report how many pallets each plant ships and what each cross-dock receives and ships. Identify the constraint that is wrong, state what flow conservation requires at a cross-dock, and explain how the English phrase "everything that arrives must leave" was turned into the wrong inequality.

**(c) (4 pts)** Write the `Hubs` constraint as flow conservation. Re-solve and confirm the cost from Problem 1(c). Then state, in one sentence, why the single `Conserve` equation of `network.mod` would have prevented this error.

**(d) (6 pts)** In **no more than three sentences** to Hampshire's operations manager, explain what the \$393 plan would have done if dispatched, why the solver reported it without complaint, and which check found the error.

---

### Before you submit

1. **Status before numbers** on every solve.
2. **Symbols in formulations, AMPL names in code.**
3. **Node accounts** for every plan you report in Problems 1 and 3.
4. **Restart and run all** on a fresh runtime, top to bottom, clean.

**AI disclosure.** The last cell of the notebook is a disclosure template. Name every tool and model you used and link to the complete chat history, or state that you used none.
