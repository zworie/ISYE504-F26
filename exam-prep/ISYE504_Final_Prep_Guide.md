# ISYE 504: Operations Research Models for ISYE Applications — Final Exam Prep Guide

**Instructor:** Dr. Ziteng Wang | **Northern Illinois University** | **Fall 2026**

*This guide was prepared with the assistance of Claude (Anthropic). The instructor is responsible for all content and any errors.*

*Public edition: the practice exam, its solution key, the exam itself and the homework keys were distributed only to enrolled students and are not included in this repository. References to them below are kept as an archive of how the course ran.*

---

## Exam Logistics

- **Window:** Saturday, December 5, 2026, 9:00 am, through Monday, December 7, 2026, 11:59 pm
- **Format:** take-home, individual
- **Tools allowed:** open everything: course notes, homework keys, books, the internet, AI assistants (Claude, ChatGPT, Gemini, etc.), with disclosure and a sharable link to the complete chat history
- **Platform:** Google Colab with AMPL, Gurobi and `networkx`; one starter notebook covers all four problems
- **Number of problems:** 4, independent of one another, 100 points
- **Submit:** the completed starter notebook, after **Runtime → Restart and run all**; a photo or PDF of Problem 1(b) if it is handwritten

---

## Exam Structure Overview

| Problem | Topic | Focus | Points |
|:--------|:------|:------|:-------|
| 1 | Network Models | Net demands and the dummy sink, conservation equations, writing the `.dat` for the Week 7 `network.mod`, reading the plan, the cost of a lane limit; a shortest path and a maximum flow in `networkx` | 30 |
| 2 | Bayesian Updating | A count table for a diagnostic test, sequential updating, the break-even probability and the expected cost of two actions, a short memo | 25 |
| 3 | Markov Chains | A transition matrix built from a description, $P^n$, the steady state, long-run average cost, the difference between a long-run figure and a forecast, a short memo | 25 |
| 4 | Audit | An AI-written Bayesian answer that passes its own checks and is still wrong: find the error, correct it, and say what it would have cost | 20 |

**Not on the exam:** absorbing Markov chains (Week 11 §5), Markov decision processes (Week 12), and anything from before the midterm except as a tool.

---

## Topic-by-Topic Review

### Topic 1: Network Models (Weeks 7–8)

**Core concepts to review:**

- **Net demand** $b_k$: negative at a supply node, positive at a demand node, zero at a transshipment node (Week 7 §2.1)
- **Flow conservation**, one equation per node: flow in − flow out = net demand (§2.1–2.2)
- **Total supply against total demand**, and the dummy sink that absorbs spare supply (§2.3)
- **Lane limits** as arc capacities in `network.mod`, with `default Infinity` (§4)
- **Checking a network model:** the node count and the flow account (§6)
- **Shortest path and maximum flow** in `networkx`; the minimum cut as the bottleneck (Week 8 §§1–2)
- **Directed or undirected:** `nx.DiGraph()` whenever any arc is one-way (Week 8 §1.5)

**Key skills:**

- Writing a complete `.dat` from tables: nodes, net demands with the dummy, arcs and costs, capacities
- Reading a plan node by node: what each cross-dock receives and ships; which yard has spare capacity
- Finding what a lane limit costs by re-solving with only that limit removed
- Confirming a maximum flow by adding the capacities of the bottleneck arcs

**What to practice:**

- Homework 6; the Week 7 and Week 8 labs

**Common pitfalls:**

- Forgetting the dummy sink, or giving it the wrong sign; the model is then infeasible
- Writing a cross-dock's balance as an inequality, which lets it ship pallets it never received
- Building a street network as `nx.Graph()` when some streets are one-way; the route reported can be impossible to drive

---

### Topic 2: Bayesian Updating (Week 10)

**Core concepts to review:**

- **Bayes' rule as a count:** a table of 10,000 items makes the denominator visible (§§1.1, 4.2)
- **Sensitivity and specificity** against the probability that a flagged item is bad; the role of the base rate (§4)
- **Sequential updating:** today's posterior is tomorrow's prior; sequential and batch calculations agree (§5.1–5.2)
- **Likelihood ratios:** which way, and how far, a piece of evidence pushes (§5.3)
- **Independence given the hypothesis**, and what happens when it fails (§5.4)
- **Comparing two actions** with the posterior; the break-even probability (§6)
- **The checks of §7**, and the two model checks that recomputation cannot settle

**Key skills:**

- Building the count table and reading both conditional probabilities from it
- Carrying a posterior forward one observation at a time, and confirming the end result in one batch step
- Turning the break-even probability into a decision for flagged and for passed items
- Finding the base rate at which a decision changes

**What to practice:**

- Homework 7; the Week 10 lab

**Common pitfalls:**

- Reporting the sensitivity as the probability that a flagged item is bad
- Using the "pass" likelihood for a "fail" observation, or carrying the wrong prior into the second update
- Multiplying likelihoods of readings that share a cause; the posterior is then overconfident, and checks 1 and 5 still pass

---

### Topic 3: Markov Chains (Week 11)

**Core concepts to review:**

- **States, transitions and the Markov property** (§1)
- **Building $P$ from a description**, especially conditional wording such as "of those that do not…" (§2.2)
- **$n$-step probabilities** with `np.linalg.matrix_power`, and one entry of $P^2$ by hand (§3)
- **The steady state** and what it means: the long-run share of time in each state (§4.1–4.3)
- **Long-run average cost** $\bar c = \sum_j \pi_j c_j$ (§4.4)
- **The checks of §6**, especially checks 1 to 4

**Key skills:**

- Showing the arithmetic for every conditional entry
- Confirming the steady state against a row of $P^{50}$
- Explaining why a long-run figure is not a forecast from a known starting state

**What to practice:**

- Homework 8, Problem 1 parts (a)–(d); the Week 11 lab Parts 2–4

**Common pitfalls:**

- Entering a conditional fraction directly as a transition probability
- `P**2` in place of `P @ P`
- Treating the steady state as next period's forecast

---

### Topic 4: Auditing an AI Answer

The final has one stand-alone audit problem. It follows the Part C traps of Homeworks 6–8: an AI reply that runs, looks plausible and is wrong.

**A routine that works:**

1. Re-run the reply's own checks and record what they show.
2. Ask what those checks cannot detect. Arithmetic checks test arithmetic; they do not test whether the model fits the data.
3. Go back to the data and test the assumption directly.
4. Correct the calculation, re-evaluate the decision, and state what the error would have cost.

---

## Study Strategy

### Before the Exam

1. **Work one homework problem per topic under exam conditions**, then check every step against the notes and rework every part that falls short.
2. **Explain each answer aloud:** why the dummy sink has the sign it has, why a flag means what it means, why the steady state is not a forecast.
3. **Run a lab notebook end to end** a few days before the window. License or setup trouble is far easier to resolve on a weekday than on a Saturday night.
4. **Keep the checks lists on hand:** Week 7 §6, Week 8 §5, Week 10 §7 and Week 11 §6.

### During the Exam

1. **Read each problem in full before writing anything.**
2. **In Problem 1, answer (a) before writing the `.dat`;** the dummy sink and the counts come from there.
3. **Status before numbers** on every AMPL solve; **a table before every posterior**; **row sums before every matrix power**.
4. **Keep the memos within their sentence limits,** and put the numbers in them.
5. **If stuck on code, move on.** Partial credit on every part is worth more than a perfect part.

---

**Good luck on the final.**
