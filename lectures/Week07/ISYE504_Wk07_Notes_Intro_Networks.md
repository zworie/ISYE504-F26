# ISYE 504: Operations Research Models for ISYE Applications — Lecture Notes

## Week 7: Network Models — Transshipment and Minimum-Cost Flow

**Northern Illinois University — Department of Industrial & Systems Engineering** | Fall 2026

**Instructor:** Dr. Ziteng Wang | **Week of:** October 5, 2026 | **Reading:** these notes, then the lab notebook.

**Learning objective:** Draw a distribution problem as a network of nodes and arcs, write one flow-conservation equation per node and a capacity on any arc that has one, solve the result in AMPL as a linear program, and check a network model by accounting for the flow at every node.

*This lecture note was prepared with the assistance of Claude (Anthropic). The instructor is responsible for all content and any errors. Every figure below was produced by AMPL with Gurobi 13.0.3. All companies and cost data are constructed for this course.*

---

## 1  Structure that can be drawn

Many operations problems have the same shape: something moves from where it is to where it is needed, along a limited set of routes, at a cost per unit. Goods move from plants to customers through warehouses, and trucks run on lanes that hold only so much. Problems of this shape can be drawn, and the drawing is the model.

A **network** consists of two kinds of objects.

- A **node** is a place where flow starts, ends or passes through: a plant, a warehouse, a customer, a town.
- An **arc** is a permitted route from one node to another, drawn as an arrow. The direction matters: an arc from Elgin to Naperville allows flow from Elgin to Naperville and not the reverse.

Each arc carries a number that the model minimizes over, usually a cost per unit, a distance or a time. An arc may also carry a **capacity**, the most it can carry in the period, such as the trucks a carrier commits on a lane each week; an arc without one is unlimited. Each node carries what it supplies, what it requires, or neither.

Figure 1 shows these elements on a small network. Each arc is labeled with its cost per unit and its capacity, in that order, so the arc from node 1 to node 2 costs 4 per unit and carries at most 10 units. Node 1 supplies 15 units, nodes 4 and 5 require 5 and 10, and nodes 2 and 3 only pass flow through. The node labels $b_k$ are explained in §2.1, and capacities are put to use in §4.

![Figure 1. A generic network: nodes, arcs, costs and capacities.](ISYE504_Wk07_Fig1_Generic_Network.png)

The transportation model of Week 2 §5.5 was already a network. Its three plants and four distribution centers are seven nodes; its twelve lanes are twelve arcs, each from a plant to a center. The twelve variables $x_{ij}$ are the flows on the twelve arcs, and the optimal plan (\$4,400) is a statement of how much moves along each arrow. Two facts from that model carry over to every model this week:

- **one decision variable per arc**: the amount that flows along it;
- **one constraint per node**: a statement about what enters and leaves it.

The Week 2 model wrote two families of constraints, one for plants and one for centers. That was possible because every node there was one or the other. The models of this week contain nodes that both receive and ship, and they need a single rule that covers every kind of node.

---

## 2  Flow conservation

### 2.1  One equation per node

For each node $k$, let $b_k$ be its **net demand**: the amount the node requires, with the amount it supplies counted as negative. A plant that supplies 600 units has $b_k = -600$; a customer that requires 250 units has $b_k = 250$; a node that only passes flow through has $b_k = 0$. **Flow conservation** at node $k$ states that what enters the node, less what leaves it, equals its net demand:

$$
\sum_{(i,k) \in A} x_{ik} \;-\; \sum_{(k,j) \in A} x_{kj} \;=\; b_k \qquad \text{for every node } k
$$

Here $A$ is the set of arcs. The first sum adds the flow on every arc that **ends** at $k$, the inflow. The second adds the flow on every arc that **starts** at $k$, the outflow. In words:

> **flow in − flow out = net demand**, at every node.

### 2.2  What the equation says at each kind of node

| Node | $b_k$ | Flow conservation reduces to |
|---|---|---|
| Supply (plant) | $< 0$ | outflow − inflow = supply |
| Demand (customer) | $> 0$ | inflow − outflow = demand |
| Transshipment (hub) | $0$ | inflow = outflow |

For the Week 2 model, where plants have no inflow and centers no outflow, the first row is $\sum_j x_{ij} = s_i$ and the second is $\sum_i x_{ij} = d_j$. Week 2 §5.5 wrote these as $\le$ and $\ge$, and observed that at the optimum every plant shipped its full supply and every center received exactly its requirement. Because total supply equaled total demand (1,200 units), the two inequalities could hold in no other way. Flow conservation states them as equations from the start.

The third row is the new one. A **transshipment node** neither creates goods nor keeps them: whatever leaves it must have arrived, and whatever arrives must leave.

### 2.3  The complete model, and total supply against total demand

A network model with costs on its arcs is then:

$$
\begin{aligned}
\min \quad & \sum_{(i,j) \in A} c_{ij} \, x_{ij}\\
\text{subject to} \quad & \sum_{(i,k) \in A} x_{ik} - \sum_{(k,j) \in A} x_{kj} \;=\; b_k && \text{for all } k \in N\\
& x_{ij} \ge 0 && \text{for all } (i,j) \in A
\end{aligned}
$$

where $N$ is the set of nodes. The model has one variable for every arc and one conservation equation for every node. That count is also the first audit of any network model (§6).

Adding the conservation equations of all the nodes gives a condition the data must meet. Every arc ends at one node and starts at another, so its flow is added once and subtracted once, and the left-hand sides sum to zero. Therefore

$$
\sum_{k \in N} b_k \;=\; 0 :
$$

total supply must equal total demand. If it does not, no plan satisfies every equation and the model is `infeasible`.

In practice supply usually exceeds demand. The standard device is a **dummy sink**: one more node, here called `Unused`, whose net demand is the excess, joined to every supply node by an arc that costs nothing. Supply and demand then balance, and the flow from each plant into the dummy sink is that plant's unused capacity. Nothing physical moves on these arcs; they record what is not shipped.

### 2.4  The same model in AMPL

AMPL can index a set of arcs directly: `set ARCS within {NODES, NODES}` declares a set of ordered pairs of nodes, and `sum {(i,k) in ARCS}` adds over the arcs that end at `k`. Because `k` is already fixed by the constraint's own index, AMPL reads `(i,k)` as "every arc whose second node is `k`."

| Symbol | AMPL | Meaning |
|---|---|---|
| $N$ | `NODES` | the set of nodes |
| $A$ | `ARCS` | the set of arcs, as ordered pairs `(i,j)` |
| $b_k$ | `netdemand` | net demand of node $k$: positive for demand, negative for supply; 0 if not listed |
| $c_{ij}$ | `cost` | cost per unit on arc $(i,j)$ |
| $u_{ij}$ | `capacity` | most units arc $(i,j)$ can carry; no limit if not listed (§4) |
| $x_{ij}$ | `Ship` | units sent along arc $(i,j)$ |
| — | `TotalCost`, `Conserve` | the objective and the constraint family |

```
# network.mod - minimum-cost network flow (Week 7)

set NODES;
set ARCS within {NODES, NODES};     # each arc is an ordered pair (from, to)

param netdemand {NODES} default 0;         # b_k: demand > 0, supply < 0, transshipment 0
param cost      {ARCS};                    # cost per unit on each arc
param capacity  {ARCS} default Infinity;   # most units an arc can carry; no limit if not listed

var Ship {(i,j) in ARCS} >= 0, <= capacity[i,j];   # units sent along each arc

minimize TotalCost:
    sum {(i,j) in ARCS} cost[i,j] * Ship[i,j];

subject to Conserve {k in NODES}:   # flow in - flow out = net demand
    sum {(i,k) in ARCS} Ship[i,k] - sum {(k,j) in ARCS} Ship[k,j] = netdemand[k];
```

`default 0` means a node that does not appear in the `netdemand` list has net demand zero, so a hub needs no entry. The `capacity` line is the subject of §4. Until then it has no effect: `default Infinity` places no limit on an arc that is not listed. This model file is not specific to any one problem. Sections 3 and 4 solve two different problems with it, and Homework 6 solves two more; only the `.dat` file changes. That is the separation of model and data from Week 3, at its most useful.

---

## 3  Transshipment: goods that pass through

### 3.1  The situation

Elburn Beverage Company bottles at two plants, Elgin and Joliet, and supplies four regional distributors. Some freight moves directly from a plant to a distributor. Some moves to a cross-dock in Naperville, where pallets are unloaded from inbound trucks and reloaded onto outbound trucks without being stored. The cross-dock is cheap to reach from both plants and close to Aurora, but every unit that passes through it pays two freight legs.

| Node | Role | Supply | Demand | Net demand $b_k$ |
|---|---|---|---|---|
| Elgin | plant | 600 | | −600 |
| Joliet | plant | 500 | | −500 |
| Naperville | cross-dock | | | 0 |
| Rockford | distributor | | 250 | 250 |
| DeKalb | distributor | | 200 | 200 |
| Aurora | distributor | | 300 | 300 |
| Kankakee | distributor | | 250 | 250 |
| Unused | dummy sink | | | 100 |

Supply totals 1,100 pallets a week and demand 1,000, so 100 pallets of capacity will go unused somewhere. The dummy sink `Unused` (§2.3) absorbs them, with an arc of zero cost from each plant.

| Arc | \$/pallet | Arc | \$/pallet |
|---|---|---|---|
| Elgin → Naperville | 0.90 | Naperville → Rockford | 2.10 |
| Joliet → Naperville | 0.70 | Naperville → DeKalb | 1.40 |
| Elgin → Rockford | 1.90 | Naperville → Aurora | 0.50 |
| Elgin → DeKalb | 2.00 | Naperville → Kankakee | 1.60 |
| Joliet → Aurora | 1.50 | Joliet → Kankakee | 1.80 |
| Elgin → Unused | 0.00 | Joliet → Unused | 0.00 |

There is no direct arc from Elgin to Aurora or Kankakee, and none from Joliet to Rockford or DeKalb. The question is how many pallets should move on each of the ten real arcs.

### 3.2  The model

Eight nodes and twelve arcs, the dummy sink and its two arcs included, give eight conservation equations and twelve variables. Written out for four of the nodes, flow conservation reads:

- **Elgin** (plant): $0 - (x_{\text{E,N}} + x_{\text{E,R}} + x_{\text{E,D}} + x_{\text{E,U}}) = -600$. Elgin's 600 pallets all leave, either on a real arc or into `Unused`.
- **Naperville** (hub): $(x_{\text{E,N}} + x_{\text{J,N}}) - (x_{\text{N,R}} + x_{\text{N,D}} + x_{\text{N,A}} + x_{\text{N,K}}) = 0$. The cross-dock ships out exactly what it has received.
- **Aurora** (distributor): $(x_{\text{N,A}} + x_{\text{J,A}}) - 0 = 300$. Aurora receives exactly what it orders.
- **Unused** (dummy sink): $x_{\text{E,U}} + x_{\text{J,U}} = 100$. The two plants together leave 100 pallets unshipped.

The other four equations follow the same pattern. None of them has to be typed: `network.mod` generates all eight from the single `Conserve` line, and the `.dat` file supplies the nodes, the arcs and the numbers.

### 3.3  The answer

Solved with `network.mod` and the Elburn data, the model returns `solved` at a weekly freight cost of **\$1,695**. Figure 2 shows the plan.

![Figure 2. Elburn Beverage: arcs, unit costs and the optimal flows.](ISYE504_Wk07_Fig2_Elburn_Network.png)

| Arc | Pallets | Arc | Pallets |
|---|---|---|---|
| Elgin → Rockford | 250 | Joliet → Naperville | 250 |
| Elgin → DeKalb | 200 | Joliet → Kankakee | 250 |
| Elgin → Naperville | 50 | Naperville → Aurora | 300 |
| Elgin → Unused | 100 | Joliet → Unused | 0 |

Four things can be read from the plan.

1. **The hub balances.** Naperville receives 50 + 250 = 300 pallets and ships 300, all to Aurora. Flow is conserved at the hub, as its equation requires.
2. **Joliet is the scarce plant.** It ships its full 500 pallets; Elgin ships 500 of its 600. The dummy sink receives 100 pallets, all from Elgin, so all of the unused capacity is at Elgin. Joliet's pallets are the more valuable: through the cross-dock they reach Aurora at \$1.20, cheaper than any route from Elgin to any distributor.
3. **The hub wins on one lane only.** Joliet to Aurora through Naperville costs \$0.70 + \$0.50 = \$1.20, against \$1.50 direct, so Aurora is served through the cross-dock. Every other distributor is cheaper to serve directly. Kankakee, for instance, costs \$1.80 direct from Joliet and \$2.30 through Naperville.
4. **The hub is still essential.** Removing Naperville makes the model `infeasible`. Joliet alone cannot cover Aurora and Kankakee (550 pallets against 500), and Elgin has no direct arc to either. A node that carries only 300 of 1,000 pallets is the one that makes the plan possible at all.

The fourth point is a general one. The value of a transshipment node is not measured by how much flow it carries.

---

## 4  Minimum-cost flow: arcs with limits

### 4.1  The situation

Elburn's plan in §3.3 assumed that any number of pallets could move on any arc. Its carriers say otherwise. Three lanes have weekly limits:

| Arc | Limit (pallets/week) | Reason |
|---|---|---|
| Joliet → Naperville | 150 | the carrier commits three trucks a week |
| Naperville → Aurora | 250 | Aurora's receiving dock has a fixed number of appointments |
| Elgin → DeKalb | 150 | one contracted carrier, no spot trucks |

The §3.3 plan sends 250 pallets on the first lane, 300 on the second and 200 on the third. It violates all three limits and cannot be carried out.

### 4.2  The model

A limit on an arc is a **capacity**. Writing $u_{ij}$ for the capacity of arc $(i,j)$, the model of §2.3 gains one condition per limited arc:

$$
\begin{aligned}
\min \quad & \sum_{(i,j) \in A} c_{ij} \, x_{ij}\\
\text{subject to} \quad & \sum_{(i,k) \in A} x_{ik} - \sum_{(k,j) \in A} x_{kj} \;=\; b_k && \text{for all } k \in N\\
& 0 \le x_{ij} \le u_{ij} && \text{for all } (i,j) \in A
\end{aligned}
$$

This is the **minimum-cost flow model**, the general form of every network model in this course. Transportation (§1) and transshipment (§3) are the cases in which no arc has a limit, so that $u_{ij}$ is effectively infinite. Week 8 shows that the shortest-path and maximum-flow problems are special cases as well.

In AMPL the capacity is an upper bound on the variable, declared with it:

```
param capacity {ARCS} default Infinity;
var Ship {(i,j) in ARCS} >= 0, <= capacity[i,j];
```

The `.dat` file lists only the limited arcs:

```
param capacity :=
  Joliet      Naperville   150
  Naperville  Aurora       250
  Elgin       DeKalb       150;
```

Every other arc takes the default, `Infinity`, and is unlimited. A capacity is a **bound** on a variable, not a constraint: AMPL still builds eight `Conserve` constraints for eight nodes, and the count check of §6 is unchanged.

### 4.3  The answer

The model returns `solved` at **\$1,735 per week**, \$40 more than the unlimited plan.

| Arc | Pallets | Limit | Arc | Pallets | Limit |
|---|---|---|---|---|---|
| Elgin → Rockford | 250 | | Joliet → Naperville | **150** | 150 |
| Elgin → DeKalb | **150** | 150 | Joliet → Kankakee | 250 | |
| Elgin → Naperville | 150 | | Joliet → Aurora | 50 | |
| Naperville → Aurora | **250** | 250 | Naperville → DeKalb | 50 | |
| Elgin → Unused | 50 | | Joliet → Unused | 50 | |

Four things can be read from the plan.

1. **Every limit is full.** The three limited arcs carry exactly their capacities. A capacity that is full is the arc version of a binding constraint (Week 4).
2. **Flow moves to the next-cheapest route.** DeKalb's last 50 pallets go Elgin → Naperville → DeKalb at \$0.90 + \$1.40 = \$2.30 instead of \$2.00 direct. Aurora's last 50 come direct from Joliet at \$1.50 instead of \$1.20 through the hub. Flow is still conserved at Naperville: 300 in, 300 out.
3. **Spare capacity moves.** The dummy sink now receives 50 pallets from each plant: Elgin ships 550 and Joliet 450. Joliet had none in §3.3. Its cheapest outlet, the Joliet–Naperville lane, is now limited, and the plant's own capacity is no longer what constrains it.
4. **Limits interact.** Removing the limits one at a time and re-solving lowers the cost by \$10 (Joliet → Naperville), \$5 (Naperville → Aurora) and \$15 (Elgin → DeKalb). Removing all three lowers it by \$40, not by \$30. The cost of a limit depends on which other limits are present, so the value of relaxing one is found by re-solving, not by adding up.

A capacity can also make a model `infeasible`. DeKalb can be reached only from Elgin directly and from Naperville. If the Naperville → DeKalb lane were also limited, to 40 pallets, at most 150 + 40 = 190 pallets could reach DeKalb against a demand of 200, and the solver would report `infeasible`. The check is the same as for a missing hub (§3.3): the total capacity of the arcs into a demand node must be at least its demand.

---

## 5  Why the answers come out whole

In every model of this week the answer was in whole numbers: whole pallets, with or without limits on the arcs. Nothing in `network.mod` asked for whole numbers. The variable `Ship` is declared `>= 0` and nothing more; it is not `integer` and not `binary`.

The result, stated without proof, is this:

> **If every constraint of a linear program is a flow-conservation equation of the kind in §2, apart from capacities on single arcs, and every net demand and capacity is a whole number, then the model has a whole-number optimal solution, and solvers such as Gurobi return one.**

The arc costs do not need to be whole numbers. Elburn's costs are in cents, and the flows are still whole pallets. The result is the reason networks occupy a special place in practice. A distribution network with thousands of nodes and hundreds of thousands of arcs is solved as a linear program, without the branch tree of Week 6. Declaring its variables integer would add work and change nothing in the answer.

The result has a boundary, and it is the important part for modeling.

- **It holds** when the only constraints are conservation equations and capacities on single arcs, as in §4, provided the capacities are whole numbers.
- **It fails** as soon as a constraint is added that is not about one node's flow: for example, "the Elgin–Naperville and Joliet–Aurora lanes share one carrier, which can move at most 180 pallets a week on the two together," or "if Naperville is used at all, it costs \$400 a week to open." Such a model may return fractions, and if whole numbers are required the variables must be declared `integer` or `binary` again. Plano's single-sourcing requirement in Week 5 §6 is of this kind, which is why that model needed binary variables even though it looks like a transportation model.

A practical rule follows. When a network model returns fractional flows, either a net demand or a capacity is not a whole number, or something in the model is not a network constraint. The second possibility is worth checking first.

---

## 6  Checking a network model

The five-minute routine of Week 1 (units, variable definitions, constraint count, a tiny instance, one perturbed input) applies to network models. Two of its checks take a specific and very effective form.

**Check 3, constraint count, becomes a node count.** A network model needs one conservation equation for every node. AMPL reports how many it built:

```python
m.get_constraint("Conserve").num_instances()
```

For Elburn that number must be 8, the dummy sink included. A smaller number means some node has no constraint, and whether that matters depends on the rest of the model. When every other node has a conservation equation and total supply equals total demand, a single missing equation is implied by the others: adding all of the equations gives $0 = 0$ (§2.3), so any one of them follows from the rest, and nothing changes. When the plants are written as inequalities instead, the Week 2 habit, nothing replaces the missing equation, and a node without one can ship goods it never received. The count is therefore checked in every model. The same check applies to variables: `m.get_variable("Ship").num_instances()` must equal the number of arcs, 12 for Elburn.

**Check 4, a tiny instance, becomes a flow account.** After the solve, add up the inflow and outflow of each transshipment node in the reported plan. Inflow must equal outflow at every hub. A hub that ships more than it receives is creating goods, and the model's cost is too low by the cost of the freight it did not pay for.

A missing conservation equation, or one written as an inequality, is the characteristic error in network models, for a specific reason. The habit formed by Week 2 is one constraint family for plants, written as $\le$, and one for customers. A model written from that habit, by a person or by an AI tool, often gives hubs no constraint at all. The model then solves, returns `solved`, and reports a cost lower than the true optimum. Nothing about the solver's output signals the error. The node count and the flow account do. The lab works one such case through from start to finish.

---

## 7  Summary — the Vocabulary of Week 7

| Term | Meaning |
|---|---|
| **Node** | A place where flow starts, ends or passes through. |
| **Arc** | A permitted, directed route between two nodes. One decision variable per arc. |
| **Net demand** | $b_k$: what a node requires, with what it supplies counted as negative. |
| **Supply node** | A node with $b_k < 0$, such as a plant. |
| **Demand node** | A node with $b_k > 0$, such as a customer. |
| **Transshipment node** | A node with $b_k = 0$, such as a hub or a town passed through. Inflow equals outflow. |
| **Flow conservation** | flow in − flow out = net demand, one equation per node. |
| **Dummy sink** | A node that absorbs excess supply through zero-cost arcs, so that total supply equals total demand. |
| **Transshipment model** | A network in which some nodes both receive and ship. |
| **Capacity** | The most an arc can carry, $x_{ij} \le u_{ij}$; written in AMPL as a bound on the variable. |
| **Minimum-cost flow model** | The general network model: flow conservation at every node, capacities on arcs, least total cost. |
| **Integrality** | The property that a network model with whole-number net demands and capacities returns whole-number flows without being told to. |

Three points carry the week.

1. A problem that can be drawn as nodes and arcs is modeled by writing one flow-conservation equation per node and one variable per arc. Transportation and transshipment are special cases of one minimum-cost flow model, solved by one model file with different data.
2. Integrality is free only while every constraint is a conservation equation or a capacity on a single arc. A side rule that ties two arcs or two nodes together, or a fixed cost, removes it.
3. A network model is checked by counting its conservation equations against its nodes and by accounting for the flow at every hub. A missing conservation equation does not stop the solve.

---

## Practice — Drawing and Checking Networks

Ungraded, and intended before Homework 6. Each item can be answered from these notes without a computer.

1. In the Elburn model, write out the conservation equations for Joliet and for Kankakee in full, using the arc names of §3.1. Then state what the solver would report if the dummy sink were removed and the plants' net demands left at −600 and −500, and why.
2. Elburn adds a direct arc from Elgin to Aurora at \$1.30 per pallet. Without solving, predict which flows in §3.3 change, by how many pallets, and by how much the weekly cost falls. Does the cross-dock still carry flow?
3. The Joliet–Naperville carrier of §4.1 offers a fourth truck, raising that lane's limit from 150 to 200 pallets. Using §4.3, state the most the extra truck can save Elburn per week, and explain why the saving cannot exceed that figure even though the cross-dock route is \$0.30 a pallet cheaper than Joliet's direct lane to Aurora.
4. Elburn's Naperville cross-dock closes, and every arc into or out of it is removed. Using the net demands of §3.1, explain without solving why the model becomes `infeasible`, and name one new arc that, at any cost, would make it feasible again.
5. In the capacitated Elburn model, a planner adds the rule that the Elgin–Naperville and Joliet–Aurora lanes together carry at most a stated number of pallets. Is this a capacity of the kind in §4? Using §5, state what may happen to the solution of the linear program, and what the declaration of `Ship` must become if whole pallets are required.

---

## Sources and References

These notes were prepared with the assistance of Claude (Anthropic) and draw on the instructor's own ISYE 671 (Spring 2026) course materials, re-leveled for this course. No passage is copied from a textbook; the wording is original. The subject matter is standard operations research, and the optional reference texts treat it at the locations listed below. None is required reading.

**Where the reference texts treat this material.**

- Network terminology and minimum-cost flow: Hillier & Lieberman, §§10.2 and 10.6; Rardin, §10.1; Taha, Ch. 6.
- Transshipment: Hillier & Lieberman, §23.1.
- Why network models return whole-number answers (§5): Rardin, §10.5.

**Specific results, methods, data and tools.**

- All companies and cost data are constructed for teaching.

**References.**

- Hillier, F. S., & Lieberman, G. J. (2021). *Introduction to Operations Research* (11th ed.). McGraw-Hill Education.
- Rardin, R. L. (2017). *Optimization in Operations Research* (2nd ed.). Pearson.
- Taha, H. A. (2023). *Operations Research: An Introduction* (11th ed.). Pearson.
- Fourer, R., Gay, D. M., & Kernighan, B. W. (2003). *AMPL: A Modeling Language for Mathematical Programming* (2nd ed.). Duxbury / Brooks–Cole.
- Gurobi Optimization, LLC. *Gurobi Optimizer Reference Manual.* https://www.gurobi.com
