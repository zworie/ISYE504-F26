# ISYE 504 — Operations Research Models for ISYE Applications

## Homework 9 — Markov Decision Processes (Week 12)

Northern Illinois University · Fall 2026 · Dr. Ziteng Wang

*This assignment was prepared with the assistance of Claude (Anthropic). The instructor is responsible for all content and any errors.*

**Learning objective.** Identify the components of a Markov decision process, evaluate a policy by the long-run average reward of the Markov chain it induces, find the best policy by enumeration, count policies and judge when enumeration is practical, and check a reported policy evaluation.

*Problems 1–4 are re-leveled from the ISYE 371 (Spring 2026) MDP Session 1 practice problems. Problem 1 moves the ISYE 371 hospital setting to a bus fleet; Problem 3 supplies the transition matrices that the ISYE 371 version asked students to invent and adds the enumeration and an audit. All settings and figures are constructed for teaching.*

---

### What is different about this assignment

Homework 8 built Markov chains and read what they predict. This set adds decisions. It grades **the components** of an MDP, **policy evaluation** by hand and in code, **enumeration** of every policy, and a **check** of a reported result. No AMPL is needed. The set can be completed after the Week 12 lab. The due date was posted in the course LMS.

---

### AI use

**Permitted, and you must disclose it** per the syllabus policy — name the tool and model and include a sharable link to the complete chat and prompt history. A statement that you used none is also a disclosure, and is fine.

Problem 3(e) checks a reported policy evaluation of the kind an AI tool produces; Week 12 lab Part 6 shows one such error. Whatever a tool tells you, the evidence graded on this set is **your notebook's output** and your reasoning from it. You remain responsible for everything you submit and you must be able to defend it in office hours without your notes.

---

### Instructions — read before you start

1. **Use the starter notebook**, `ISYE504_HW9_Starter.ipynb`. It carries the `evaluate_policy` function from the Week 12 lab and a cell for each part. **Do not edit `evaluate_policy`.**
2. **Show the induced transition matrix** of every policy you report individually.
3. **Report probabilities to four decimal places** and dollar amounts to the cent.
4. **Report answers in the result cells** provided. The numbers there must be the numbers your notebook produced.
5. **Submit the notebook** — a shared link or an uploaded `.ipynb`. Run **Runtime → Restart and run all** first and confirm it runs clean on a fresh runtime.
6. **100 points**: Problem 1, 15; Problem 2, 30; Problem 3, 40; Problem 4, 15. Due date posted in the course LMS.

---

## Problem 1 · Understanding the components (15 points)

*Week 12 notes §§2–4.*

A city transit agency inspects each bus in its fleet every week and classifies it as **In service – Good (G)**, **In service – Worn (W)**, **In the shop (S)** or **Retired (R)**. After each inspection, the agency chooses one of three actions for the bus: **Standard Maintenance (SM)**, **Intensive Overhaul (IO)** or **Early Retirement (ER)**. A retired bus leaves the fleet for good.

**(a)** What is the state space?

**(b)** Which state is absorbing, and why?

**(c)** All three actions are available in states G, W and S, but only "remain retired" is available in R. How many policies are there? Show the calculation.

**(d)** Once a policy is chosen, what familiar mathematical object does the MDP reduce to? If the chosen policy uses Early Retirement in at least one state, every bus eventually reaches R. Which Week 11 calculation then describes how long a bus stays in the fleet, and why does the steady state say little?

---

## Problem 2 · Policy evaluation by hand (30 points)

*Week 12 notes §4; Week 11 notes §4.*

A system has two states, Good (G) and Bad (B), and two actions, $a_1$ and $a_2$, available in both states.

$$P^{a_1} = \begin{pmatrix} 0.8 & 0.2 \\ 0.4 & 0.6 \end{pmatrix}, \qquad P^{a_2} = \begin{pmatrix} 0.6 & 0.4 \\ 0.7 & 0.3 \end{pmatrix}$$

Rewards: $r(G, a_1) = \$10$, $r(G, a_2) = \$6$, $r(B, a_1) = \$2$, $r(B, a_2) = \$5$.

**(a)** List all four policies.

**(b)** For each policy, write the induced transition matrix and state which action's matrix each row comes from.

**(c)** For each policy, find the steady-state distribution **by hand** from the balance equation for state G and $\pi_G + \pi_B = 1$. Give each result as a fraction and to four decimal places.

**(d)** Compute the long-run average reward of each policy.

**(e)** Which policy is best? Confirm all four results with `evaluate_policy` in the notebook, and explain in **no more than two sentences** why the best policy chooses as it does in each state.

---

## Problem 3 · Solar panel cleaning (40 points)

*Week 12 notes §§2–5; Week 12 lab Parts 2–6.*

A solar farm inspects its panels weekly and classifies each panel as **Clean (C)**, **Dusty (D)** or **Heavily Soiled (H)**. After inspection, the operator chooses one of three actions for each panel: **Skip** (no cleaning), **Light Wash** or **Deep Clean**. A Clean panel generates \$50 of energy in the following week, a Dusty panel \$30 and a Heavily Soiled panel \$10. A Light Wash costs \$15 and a Deep Clean \$40. The farm currently skips cleaning altogether. From maintenance records, with rows and columns in the order C, D, H:

$$P^{\text{Skip}} = \begin{pmatrix} 0.50 & 0.30 & 0.20 \\ 0.10 & 0.50 & 0.40 \\ 0.00 & 0.20 & 0.80 \end{pmatrix}, \quad
P^{\text{Light}} = \begin{pmatrix} 0.80 & 0.15 & 0.05 \\ 0.50 & 0.35 & 0.15 \\ 0.20 & 0.50 & 0.30 \end{pmatrix}, \quad
P^{\text{Deep}} = \begin{pmatrix} 0.95 & 0.05 & 0.00 \\ 0.80 & 0.15 & 0.05 \\ 0.60 & 0.30 & 0.10 \end{pmatrix}.$$

**(a)** Build the reward table $r(s, a)$, energy revenue less cleaning cost, for every state and action.

**(b)** Confirm in the notebook that every row of the three matrices sums to 1, and state the number of policies.

**(c)** Evaluate the current practice, (Skip, Skip, Skip), and the policy "Light Wash every panel," (Light, Light, Light). For each, report the induced matrix, the steady state and the long-run average reward per panel per week.

**(d)** Evaluate every policy. Report the five best in a table with their steady states, name the best policy, and report its gain over current practice per panel per week and per year (52 weeks) for a farm of 2,000 panels. Report also how far the runner-up trails the best policy.

**(e)** A consultant's report, prepared with an AI tool, reads:

> *The recommended policy is (Skip, Light, Light): skip Clean panels and Light Wash the others. Its steady state is (0.6726, 0.2301, 0.0973), and its long-run average reward is 0.6726 × \$50 + 0.2301 × \$15 + 0.0973 × (−\$5) = \$36.59 per panel per week, the best available.*

1. Evaluate (Skip, Light, Light) with `evaluate_policy` and compare the steady state and the reward with the report.
2. Find the matrix whose steady state the report used, and state the error in building the induced matrix.
3. In **no more than two sentences** to the operator, state which policy to adopt, what it earns, and what the report got wrong.

---

## Problem 4 · Counting policies (15 points)

*Week 12 notes §3.2 and §5.3.*

**(a)** For each system, compute the number of policies:

1. a warehouse with 5 inventory levels and 3 possible order quantities at each level;
2. a hospital ward with 4 patient acuity levels and 2 treatment options at each level;
3. a traffic signal system with 6 intersection states and 4 signal timing plans in each.

**(b)** Which of the three can be solved by evaluating every policy on a computer? Explain briefly.

**(c)** Compute the number of policies for a system with 50 states and 5 actions in each, and explain in **no more than two sentences** what it implies for enumeration.

---

### Before you submit

1. **An induced matrix** behind every policy you report individually; **every row sums to 1**.
2. **Rewards are net rewards**: revenue less the cost of the action.
3. **Four decimal places** for probabilities; cents for dollars.
4. **Restart and run all** on a fresh runtime, top to bottom, clean.

**AI disclosure.** The last cell of the notebook is a disclosure template. Name every tool and model you used and link to the complete chat history, or state that you used none.
