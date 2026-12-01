# ISYE 504: Operations Research Models for ISYE Applications — Lecture Notes

## Week 8: Network Models — Shortest Path and Maximum Flow

**Northern Illinois University — Department of Industrial & Systems Engineering** | Fall 2026

**Instructor:** Dr. Ziteng Wang | **Week of:** October 12, 2026 | **Reading:** these notes, then the lab notebook.

**Learning objective:** Model a routing problem as a shortest-path problem and a throughput problem as a maximum-flow problem, solve each directly with the `networkx` library in Colab, identify the bottleneck arcs, check a library's answer before acting on it, and recognize both problems as special cases of the minimum-cost flow model of Week 7.

*This lecture note was prepared with the assistance of Claude (Anthropic). The instructor is responsible for all content and any errors. Every figure below was produced with `networkx`. All companies, capacities and travel times are constructed for this course. Town coordinates are the internal points published in the U.S. Census Bureau's 2023 Gazetteer for Illinois places; the road links and travel times built on them are a simplification for teaching, not a road map.*

---

## 1  Shortest path

Week 7 wrote every network as a linear program and solved it in AMPL. This week takes up two network problems that occur often enough to have their own fast methods, and solves each directly with the `networkx` library in Colab: the shortest path in this section, the maximum flow in §2.

### 1.1  The situation

A field engineer based in DeKalb must reach a client in Chicago. Figure 1 shows nineteen towns and 31 roads between them; each road can be driven in either direction. The question is the quickest route.

The data are constructed from public coordinates. Each town's position is its internal point in the Census Bureau's 2023 Gazetteer. The length of each road is taken as 1.2 times the straight-line distance between the two towns, rounded to a tenth of a mile, and each road is assigned a class with an assumed speed: interstate 60 mph, highway 45 mph, arterial 30 mph. The travel time on a road is its length divided by its speed. The lab notebook holds the full road list.

![Figure 1. DeKalb to Chicago: the fastest route and the shortest route.](ISYE504_Wk08_Fig1_DeKalb_Chicago.png)

### 1.2  How the method works

The method `networkx` uses for this problem is **Dijkstra's algorithm**. Its idea fits in one paragraph. Starting from DeKalb, it keeps a list of the best travel time found so far to every town. At each step it takes the town with the smallest time that has not yet been settled, declares that time final, and checks whether going through that town improves the time to any of its neighbors. Because every road takes a positive time, the town with the smallest tentative time cannot be reached faster by any other way, so each declaration is safe. Towns are therefore settled in order of their distance from the origin:

| Order | Town | Minutes from DeKalb | Order | Town | Minutes from DeKalb |
|---|---|---|---|---|---|
| 1 | DeKalb | 0.0 | 6 | Elburn | 24.6 |
| 2 | Cortland | 4.8 | 7 | Aurora | 32.5 |
| 3 | Sycamore | 9.3 | 8 | Geneva | 35.4 |
| 4 | Maple Park | 12.3 | … | … | … |
| 5 | Sugar Grove | 22.7 | 18 | Chicago | 71.9 |

When Chicago is settled, its time is the answer, and the route is recovered by tracing back through the town that last improved each time. A side effect is useful in practice: the method finds the quickest route from DeKalb to *every* town, not only to Chicago, at no extra cost. The requirement that every arc length be nonnegative matters; with negative lengths, a different method is needed, which `networkx` also provides and which this course does not use.

### 1.3  Solving it in Colab

A network is built in `networkx` as a graph object, one road at a time, with its travel time attached as an attribute. Because every road here is two-way, the graph is **undirected**, `nx.Graph()`: one edge stands for both directions (§1.5).

```python
import networkx as nx

G = nx.Graph()                                   # two-way roads
G.add_edge("DeKalb", "SugarGrove", minutes=22.7, miles=22.7)
G.add_edge("SugarGrove", "Aurora", minutes=9.8, miles=9.8)
# ... one line per road, 31 in all (the lab notebook has the full list)

route   = nx.shortest_path(G, "DeKalb", "Chicago", weight="minutes")
minutes = nx.shortest_path_length(G, "DeKalb", "Chicago", weight="minutes")
```

`weight="minutes"` names the attribute to add up. Without it, `networkx` counts roads instead of minutes, and returns the route with the fewest roads.

The answer is **71.9 minutes**, by Sugar Grove, Aurora, Naperville and Oak Brook: the interstate corridor drawn as the solid line in Figure 1.

### 1.4  What "shortest" means, and a closed road

With `weight="miles"` the same call returns **67.7 miles**, by Cortland, Maple Park, Elburn, Geneva, Wheaton, Lombard and Oak Brook: the dashed line in Figure 1. That route is 4.2 miles shorter than the interstate route (71.9 miles) and, at the assumed speeds, 16.2 minutes slower (88.1 minutes). Both answers are correct; they answer different questions. The question is set by the number placed on the arcs, not by the method.

Suppose the interstate between Naperville and Oak Brook is closed. The road is removed from a copy of the graph, `H = G.copy(); H.remove_edge("Naperville", "OakBrook")`, and the call is repeated. The quickest route becomes Sycamore, Elgin, Schaumburg, Elmhurst and Oak Park, the northern interstate corridor, at **84.6 minutes**, 12.7 minutes longer. The new route shares no road with the old one: one closure moved the whole answer to a different corridor.

### 1.5  Directed or undirected

`networkx` offers two graph types, and the choice is part of the model.

- **`nx.Graph()`** is undirected: an edge between two nodes can be used in either direction. It suits two-way roads with the same time each way, as here.
- **`nx.DiGraph()`** is directed: an arc from $i$ to $j$ can be used only from $i$ to $j$, exactly as in Week 7. It is required whenever direction matters: one-way streets, a time or capacity that differs by direction, or any flow, such as goods from plants, that has a direction by nature.

A two-way road can always be written in a directed graph as two arcs, one each way, which is what Week 7's AMPL models would require. The reverse is not true: a one-way street placed in an undirected graph becomes two-way, and the method will use it in the wrong direction without any warning. The lab shows the consequence.

---

## 2  Maximum flow

### 2.1  The situation

During the evening peak, trucks leave the Kirkland distribution center for the I-90 on-ramp through a small grid of local roads. Each road segment can take only so many trucks per hour, limited by signal timing, turning lanes and village truck restrictions. Several segments may be used by outbound trucks in one direction only. Distribution management wants to know the most trucks per hour that can reach the interstate, and which segments limit it.

| Segment | Trucks/hour | Segment | Trucks/hour |
|---|---|---|---|
| DC → A | 60 | C → Ramp | 45 |
| DC → B | 50 | D → Ramp | 40 |
| A → C | 35 | E → Ramp | 20 |
| A → D | 30 | C → D | 15 |
| B → D | 25 | E → D | 10 |
| B → E | 30 | | |

Every segment is listed in the direction outbound trucks may use it, and the capacity applies in that direction only. The network is therefore directed.

### 2.2  How the method works

The method for maximum flow works with **augmenting paths**. It looks for any route from the distribution center to the ramp on which every segment still has spare capacity, sends as many trucks along it as its tightest segment allows, and repeats. The full method also allows a route to send flow *backward* along a segment that already carries flow, which cancels part of an earlier choice; this is what guarantees that the best answer is reached rather than a good one. When no route with spare capacity remains, the flow is maximal.

### 2.3  Solving it in Colab

```python
G = nx.DiGraph()                                 # one-way segments
G.add_edge("DC", "A", capacity=60)
G.add_edge("DC", "B", capacity=50)
# ... one line per segment, 11 in all

value, flow = nx.maximum_flow(G, "DC", "Ramp")
```

`networkx` reads the attribute named `capacity` by default. `value` is the maximum flow, and `flow[i][j]` is the flow on each segment.

The maximum flow is **95 trucks per hour**. One flow that achieves it is shown in Figure 2. Other flows achieve the same 95, and `networkx` may return a different one of them from one Colab session to the next. The value is unique, and so, here, is the bottleneck of §2.4; the routing is not.

![Figure 2. Kirkland: one maximum flow, and the bottleneck.](ISYE504_Wk08_Fig2_Kirkland_MaxFlow.png)

### 2.4  The bottleneck

Some segments limit the flow and others do not. The limiting set is called the **minimum cut**: the group of segments, with the smallest total capacity, that every truck from the distribution center to the ramp must cross. `networkx` reports it as two groups of nodes, and the bottleneck segments are the arcs that run from the first group to the second:

```python
cut_value, (S, T) = nx.minimum_cut(G, "DC", "Ramp")
bottleneck = [(i, j) for i, j in G.edges if i in S and j in T]
```

At Kirkland the bottleneck is A → C (35), D → Ramp (40) and E → Ramp (20). Their capacities add to **95**, the maximum flow. These three segments are full in every maximum flow, and only widening one of them can raise the flow.

### 2.5  Widening a segment

Suppose one segment can be widened by 20 trucks per hour, for example by retiming a signal. Re-solving with each segment widened in turn gives:

| Widened segment | New maximum | Gain |
|---|---|---|
| D → Ramp | 110 | +15 |
| A → C | 105 | +10 |
| E → Ramp | 105 | +10 |
| any other segment | 95 | 0 |

Only the three bottleneck segments help, and none of them gains the full 20. Once one of them is widened, other segments start to limit the flow, and the bottleneck moves. The value of an improvement is found by re-solving, not by reading the capacity added.

---

## 3  Both problems are minimum-cost flow problems

Sections 1 and 2 solved both problems directly, without writing a formulation. Both are nevertheless special cases of the one model of Week 7, minimum-cost flow: flow conservation at every node, a capacity on any arc that has one, and the least total cost. This section states the connection; nothing in it is solved.

**Shortest path.** Find the cheapest, quickest or shortest route from an origin $s$ to a destination $t$. As a minimum-cost flow, the route is **one unit of flow**: the origin has net demand $b_s = -1$, the destination $b_t = +1$, every other node $b_k = 0$, and no arc has a capacity. Flow conservation then makes the unit leave $s$, pass through some sequence of nodes, and arrive at $t$; the arcs that carry it are the route, and the objective adds their lengths:

$$
\begin{aligned}
\min \quad & \sum_{(i,j) \in A} c_{ij} \, x_{ij}\\
\text{subject to} \quad & \sum_{(i,k) \in A} x_{ik} - \sum_{(k,j) \in A} x_{kj} = b_k && \text{for all } k \in N, \quad b_s = -1,\; b_t = 1,\; \text{otherwise } 0\\
& x_{ij} \ge 0 && \text{for all } (i,j) \in A
\end{aligned}
$$

**Maximum flow.** Find the most that can be sent from $s$ to $t$ when every arc has a capacity and cost does not matter. Writing $v$ for the amount sent:

$$
\begin{aligned}
\max \quad & v\\
\text{subject to} \quad & \sum_{(i,k) \in A} x_{ik} - \sum_{(k,j) \in A} x_{kj} = \begin{cases} -v & k = s\\ \phantom{-}v & k = t\\ \phantom{-}0 & \text{otherwise} \end{cases} && \text{for all } k \in N\\
& 0 \le x_{ij} \le u_{ij} && \text{for all } (i,j) \in A
\end{aligned}
$$

In the exact form of Week 7, an arc is added from $t$ back to $s$ with cost $-1$ and no capacity, every net demand is set to 0, and the total cost is minimized. The flow on the added arc is then $v$, and minimizing $-v$ maximizes it.

Both problems could therefore be solved with Week 7's `network.mod`. This course does not do so: each has a specialized method, used in §§1–2, that is faster and simpler to call than an LP solver. The formulations are stated so that the connection to Week 7 is visible and so that §4 can say when the LP is still needed.

---

## 4  The library or the LP?

`networkx` solves the shortest-path and maximum-flow problems exactly as stated, in a fraction of a second, with one call and no formulation. For those two problems as stated, it is the right tool.

Its limit is the phrase *as stated*. A library function solves the problem it was written for and accepts no further conditions. Practical questions often add one: the route may use at most two interstate segments; at most 30 trucks per hour may pass through intersection D; trucks should go through the cheapest roads, not merely the most roads, which is a cost and a capacity at once. Each of these is a condition the library has no option for. The LP of Week 7, with conservation equations, capacities and costs written out, accepts any linear condition added to it. The two tools are therefore not rivals. The library is the quick answer to the standard question; the LP is the model to return to when the question changes.

---

## 5  Checking a library's answer

A library call has no `.mod` file to read, so the checks of Week 7 take a slightly different form.

1. **Direction.** Confirm that the graph type matches the problem: `nx.DiGraph()` whenever any arc is one-way or flow has a direction by nature (§1.5). This is the check most often missed, because an undirected graph runs without complaint.
2. **Arcs present.** Confirm that the graph has the intended number of nodes and edges: `G.number_of_nodes()` and `G.number_of_edges()`. For Kirkland these are 7 and 11.
3. **Flow conservation.** For a maximum flow, add the flows in and out of every intermediate node from `flow`. Inflow must equal outflow, exactly as in Week 7's node account, and every flow must lie on an arc that exists in the stated direction.
4. **Totals.** For a maximum flow, the capacities of the bottleneck arcs must add up to the flow value. For a shortest path, the times of the roads along the reported route must add up to the reported length.

The lab audits an AI-written script that builds the Kirkland network as `nx.Graph()`. It runs, and it reports more trucks per hour than the roads can carry.

---

## 6  Summary — the Vocabulary of Week 8

| Term | Meaning |
|---|---|
| **Shortest-path problem** | Find the least-total-length route from an origin to a destination. A minimum-cost flow of one unit. |
| **Dijkstra's algorithm** | The method that settles nodes in order of their distance from the origin; requires nonnegative arc lengths. |
| **Maximum-flow problem** | Find the most flow from a source to a sink when arcs have capacities. A minimum-cost flow with a return arc. |
| **Augmenting path** | A route from source to sink with spare capacity on every arc, along which more flow can be sent. |
| **Bottleneck (minimum cut)** | The set of arcs, with the smallest total capacity, that every unit of flow must cross; their capacities add to the maximum flow, and only widening them can raise it. |
| **Undirected / directed graph** | `nx.Graph()`, in which an edge can be used either way, against `nx.DiGraph()`, in which an arc has one direction. |

Three points carry the week.

1. A routing question is a shortest-path problem and a throughput question is a maximum-flow problem; `networkx` solves each with one call, once the graph is built with the right direction and the right weight or capacity.
2. The bottleneck arcs limit the maximum flow. Only they are worth widening, and widening one moves the bottleneck elsewhere.
3. Both problems are special cases of Week 7's minimum-cost flow model. A library answers the standard question exactly; a changed question needs the LP.

---

## Practice — Routes and Bottlenecks

Ungraded, and intended before the Week 8 part of Homework 6. Each item can be answered from these notes without a computer.

1. In the DeKalb network, write the net demand of DeKalb, Aurora and Chicago in the minimum-cost flow form of a shortest path from DeKalb to Chicago.
2. Dijkstra's table in §1.2 settles Elgin at 38.6 minutes. Without running anything, state the quickest time from DeKalb to Elgin, and explain why the method can declare it final before reaching Chicago.
3. Kirkland management can afford one improvement: widen DC → A by 30 trucks per hour, or widen E → Ramp by 30. Using the bottleneck of §2.4 and without re-solving, state which one cannot raise the maximum flow, and why.
4. A colleague claims that the maximum flow at Kirkland is 100, because the three segments into the ramp have capacities 45, 40 and 20, and 105 less a margin of 5 is safe. Disprove the claim using the bottleneck arcs of §2.4.
5. The village proposes a rule that at most 25 trucks per hour may pass through intersection D. Explain why `nx.maximum_flow` cannot take this rule as written, and describe how the LP of §3 would include it.

---

## Sources and References

These notes were prepared with the assistance of Claude (Anthropic) and draw on the instructor's own ISYE 671 (Spring 2026) course materials, re-leveled for this course. No passage is copied from a textbook; the wording is original. The subject matter is standard operations research, and the optional reference texts treat it at the locations listed below. None is required reading.

**Where the reference texts treat this material.**

- Shortest paths: Hillier & Lieberman, §10.3; Rardin, §9.1; Taha, Ch. 6.
- Maximum flow and minimum cuts: Hillier & Lieberman, §10.5; Rardin, §10.8; Taha, Ch. 6.

**Specific results, methods, data and tools.**

- §1.2 — Dijkstra's algorithm (Dijkstra, 1959).
- §2.2 — the augmenting-path method for maximum flow (Ford & Fulkerson, 1956).
- Computations use the NetworkX library (Hagberg, Schult & Swart, 2008).
- Town coordinates are internal points from the U.S. Census Bureau 2023 Gazetteer Files for Illinois places. The road links, travel times and capacities are constructed for teaching and are not a road map.

**References.**

- Hillier, F. S., & Lieberman, G. J. (2021). *Introduction to Operations Research* (11th ed.). McGraw-Hill Education.
- Rardin, R. L. (2017). *Optimization in Operations Research* (2nd ed.). Pearson.
- Taha, H. A. (2023). *Operations Research: An Introduction* (11th ed.). Pearson.
- Dijkstra, E. W. (1959). A note on two problems in connexion with graphs. *Numerische Mathematik, 1*, 269–271.
- Ford, L. R., & Fulkerson, D. R. (1956). Maximal flow through a network. *Canadian Journal of Mathematics, 8*, 399–404.
- Hagberg, A. A., Schult, D. A., & Swart, P. J. (2008). Exploring network structure, dynamics, and function using NetworkX. In *Proceedings of the 7th Python in Science Conference (SciPy 2008)* (pp. 11–15).
- U.S. Census Bureau. (2023). *Gazetteer Files.* https://www.census.gov/geographies/reference-files/time-series/geo/gazetteer-files.html
