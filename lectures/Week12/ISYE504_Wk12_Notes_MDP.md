# ISYE 504: Operations Research Models for ISYE Applications — Lecture Notes

## Week 12: Markov Decision Processes

**Northern Illinois University — Department of Industrial & Systems Engineering** | Fall 2026

**Instructor:** Dr. Ziteng Wang | **Week of:** November 9, 2026 | **Reading:** these notes, then the lab notebook.

**Learning objective:** Describe a Markov decision process by its states, actions, transition probabilities and rewards; state a policy as a rule that assigns an action to each state; evaluate a policy by the long-run average reward of the Markov chain it induces; and find the best policy of a small problem by evaluating every policy.

*This lecture note was prepared with the assistance of Claude (Anthropic). The instructor is responsible for all content and any errors. It is re-leveled from the ISYE 371 (Spring 2026) lecture note "MDP Session 1: Introduction to Markov Decision Processes," whose 3D printer example, data and policy evaluations it keeps; the enumeration of §5 is taken from the companion notebook of that session. The ride-share, help-desk and inventory examples of the ISYE 371 note are not used, and the solution methods of ISYE 371 Sessions 2–4 (dynamic programming, value iteration, policy iteration) are not part of ISYE 504. The print farm and its figures are constructed for teaching.*

---

## 1  From Markov chains to decisions

Week 10 compared two actions for a single decision, using probabilities revised by evidence. Week 11 modeled a system that moves between states over time, without any decision: the chain was observed, not steered.

| Week | Topic | What it does | What it lacks |
|---|---|---|---|
| 10 | Bayesian modeling | Chooses the better action under uncertainty | One decision; no system evolving over time |
| 11 | Markov chains | Models how a system evolves over time | No decisions; the chain is only observed |

Many operating problems combine the two: the system evolves over time, and at each step a decision changes how it evolves. A model of this kind is a **Markov decision process (MDP)**.

### 1.1  The Markov chain version

The Week 11 print farm classifies a 3D printer after every job as **Optimal (O)**, **Degraded (D)** or **Down (X)**, with transition matrix

$$P = \begin{pmatrix} 0.7 & 0.2 & 0.1 \\ 0.3 & 0.5 & 0.2 \\ 0.2 & 0.3 & 0.5 \end{pmatrix}.$$

That analysis contained an assumption that was never stated: nobody intervenes. The printer moves from state to state on its own, and its condition is only recorded.

### 1.2  Adding decisions

Suppose instead that, after each job, the farm manager observes the printer's condition and chooses one of three **actions**.

| Action | Description | Cost per job |
|---|---|---|
| **Do Nothing (DN)** | Continue printing; no maintenance | \$0 |
| **Preventive Maintenance (PM)** | Clean the nozzle, recalibrate, tighten belts | \$50 |
| **Major Repair (MR)** | Replace the hot-end; full rebuild | \$200 |

Each action leads to a different set of transition probabilities.

$$P^{DN} = \begin{pmatrix} 0.7 & 0.2 & 0.1 \\ 0.3 & 0.5 & 0.2 \\ 0.2 & 0.3 & 0.5 \end{pmatrix}, \quad
P^{PM} = \begin{pmatrix} 0.9 & 0.1 & 0.0 \\ 0.6 & 0.3 & 0.1 \\ 0.4 & 0.4 & 0.2 \end{pmatrix}, \quad
P^{MR} = \begin{pmatrix} 0.95 & 0.05 & 0.0 \\ 0.85 & 0.10 & 0.05 \\ 0.70 & 0.20 & 0.10 \end{pmatrix}.$$

$P^{DN}$ is the Week 11 matrix: doing nothing leaves the printer to behave as before. Preventive maintenance improves the chance of staying in or returning to Optimal; major repair improves it further, at four times the cost.

Each job also earns a revenue that depends on print quality.

| State | Revenue per job |
|---|---|
| Optimal | \$100 |
| Degraded | \$60 |
| Down | \$0 (no production) |

The question is: **in each state, which action should the manager choose to maximize the long-run net profit per job?**

### 1.3  Why this is harder than either earlier topic

The problem does not end after one decision, as the Week 10 problems did. Today's action changes the probabilities of tomorrow's state, which changes the next decision, and so on. And the transition probabilities are no longer fixed, as in Week 11: they depend on the actions chosen. The answer is therefore not a single action but a **rule** that states what to do in every state.

---

## 2  The components of an MDP

Every MDP has four components.

**States.** The possible conditions of the system, as in a Markov chain. For the printer, $S = \{O, D, X\}$.

**Actions.** The choices available after the state is observed. For the printer, the three actions DN, PM and MR are available in every state. In some problems the available actions depend on the state; a printer that is Down could not be "kept printing," for example.

**Transition probabilities.** For each action $a$, the probability $p_{ij}(a)$ of moving from state $i$ to state $j$ in one step when action $a$ is taken. There is one transition matrix per action: $P^{DN}$, $P^{PM}$ and $P^{MR}$. The Markov property of Week 11 still holds, with the action added: the next state depends on the current state and the action taken in it, and on nothing earlier.

**Rewards.** The immediate payoff $r(i, a)$ of taking action $a$ in state $i$. For the printer, the reward is the net profit of the next job, revenue less action cost.

| State | DN | PM | MR |
|---|---|---|---|
| Optimal | $100 - 0 = \$100$ | $100 - 50 = \$50$ | $100 - 200 = -\$100$ |
| Degraded | $60 - 0 = \$60$ | $60 - 50 = \$10$ | $60 - 200 = -\$140$ |
| Down | $0 - 0 = \$0$ | $0 - 50 = -\$50$ | $0 - 200 = -\$200$ |

Where a problem is stated in costs, as the Week 11 printer was, the rewards are negative costs, and the best rule is the one with the lowest long-run cost. Nothing else changes.

Decisions are made after every job, and the farm runs indefinitely. Throughout this course, rules are therefore compared by their **long-run average reward per step**.

---

## 3  Policies

### 3.1  A policy is a rule

In Week 10, the answer to a decision problem was a single action. In an MDP the answer is a **policy**: a rule that assigns one action to each state. A policy is written $\delta$, with $\delta(i)$ the action taken in state $i$. Four policies for the printer:

| Policy | $\delta(O)$ | $\delta(D)$ | $\delta(X)$ |
|---|---|---|---|
| Never maintain | DN | DN | DN |
| Always repair | MR | MR | MR |
| Fix only when broken | DN | DN | MR |
| Proactive maintenance | DN | PM | MR |

The action depends only on the current state, not on the job number or on the printer's history.

### 3.2  How many policies there are

A policy makes one choice in each state. With three states and three actions available in each, the printer has

$$3 \times 3 \times 3 = 3^3 = 27 \text{ policies}.$$

In general, the number of policies is the product of the number of actions available in each state. If an action is unavailable in some state, that state contributes fewer choices. The number grows very fast: a system with 100 states and 5 actions in each has $5^{100} \approx 10^{70}$ policies. Section 5 returns to what this means.

---

## 4  Evaluating a policy

### 4.1  A policy reduces an MDP to a Markov chain

Once a policy is fixed, the action in every state is fixed, and so is every row of transition probabilities. **Row $i$ of the policy's transition matrix $P^\delta$ is row $i$ of the matrix of the action $\delta(i)$.** The result is an ordinary Markov chain, and every Week 11 tool applies to it.

For the Proactive maintenance policy, $\delta = (DN, PM, MR)$:

$$P^{\delta} = \begin{pmatrix} p_{OO}(DN) & p_{OD}(DN) & p_{OX}(DN) \\ p_{DO}(PM) & p_{DD}(PM) & p_{DX}(PM) \\ p_{XO}(MR) & p_{XD}(MR) & p_{XX}(MR) \end{pmatrix} = \begin{pmatrix} 0.7 & 0.2 & 0.1 \\ 0.6 & 0.3 & 0.1 \\ 0.7 & 0.2 & 0.1 \end{pmatrix}.$$

The first row comes from $P^{DN}$, the second from $P^{PM}$ and the third from $P^{MR}$.

### 4.2  Long-run average reward

The policy is evaluated in two steps, both from Week 11.

1. Find the steady-state distribution $\pi$ of $P^\delta$ by solving $\pi P^\delta = \pi$ with $\sum_i \pi_i = 1$.
2. Weight each state's reward under the policy by the long-run fraction of steps spent in that state:

$$g(\delta) = \sum_i \pi_i \, r(i, \delta(i)).$$

$g(\delta)$ is the **long-run average reward per step** of the policy. It does not depend on the printer's starting condition, for the reason given in Week 11: after enough steps the chain forgets where it began.

### 4.3  Policy A: Never maintain, $(DN, DN, DN)$

Every row comes from $P^{DN}$, so the chain is the Week 11 chain, with steady state

$$\pi_A = (0.4634,\ 0.3171,\ 0.2195).$$

$$g_A = 0.4634(100) + 0.3171(60) + 0.2195(0) = 46.34 + 19.02 + 0 \approx \$65.37 \text{ per job}.$$

### 4.4  Policy B: Proactive maintenance, $(DN, PM, MR)$

With the induced chain of §4.1, the steady state is

$$\pi_B = (0.6778,\ 0.2222,\ 0.1000).$$

$$g_B = 0.6778(100) + 0.2222(10) + 0.1000(-200) = 67.78 + 2.22 - 20.00 = \$50.00 \text{ per job}.$$

### 4.5  Comparing the two

| Policy | $\pi_O$ | $\pi_D$ | $\pi_X$ | Average reward per job |
|---|---|---|---|---|
| A: Never maintain | 0.4634 | 0.3171 | 0.2195 | **\$65.37** |
| B: Proactive maintenance | 0.6778 | 0.2222 | 0.1000 | \$50.00 |

Policy B keeps the printer Optimal far more often (67.8% of jobs against 46.3%) and cuts the share of Down jobs by more than half, yet it earns less, because the maintenance it pays for costs more than the extra output it buys. **More maintenance is not always better.** The best policy balances the cost of intervening against the value of the better states that intervention produces.

---

## 5  Finding the best policy by enumeration

### 5.1  Evaluate all 27 policies

For a problem this small, the best policy is found by evaluating every policy as in §4 and choosing the one with the largest $g$. The lab notebook does this in a few lines. The results, best first:

| Rank | $\delta(O)$ | $\delta(D)$ | $\delta(X)$ | $\pi_O$ | $\pi_D$ | $\pi_X$ | Average reward per job |
|---|---|---|---|---|---|---|---|
| 1 | **DN** | **DN** | **DN** | 0.4634 | 0.3171 | 0.2195 | **\$65.37** |
| 2 | DN | DN | PM | 0.5246 | 0.3279 | 0.1475 | \$64.75 |
| 3 | DN | PM | DN | 0.5926 | 0.2407 | 0.1667 | \$61.67 |
| 4 | DN | PM | PM | 0.6420 | 0.2469 | 0.1111 | \$61.11 |
| 5 | DN | DN | MR | 0.5857 | 0.2857 | 0.1286 | \$50.00 |
| 6 | DN | PM | MR | 0.6778 | 0.2222 | 0.1000 | \$50.00 |
| ⋮ | | | | | | | |
| 18 | DN | MR | MR | 0.7273 | 0.1818 | 0.0909 | \$29.09 |
| 19 | MR | DN | DN | 0.8444 | 0.1111 | 0.0444 | −\$77.78 |
| ⋮ | | | | | | | |
| 27 | MR | MR | MR | 0.9440 | 0.0531 | 0.0029 | −\$102.42 |

### 5.2  Reading the result

1. **At these costs, the best policy is to never maintain**, at \$65.37 per job. Preventive maintenance in the Down state comes close (\$64.75), but no form of maintenance pays for itself.
2. **Every policy that repairs an Optimal printer loses money.** The nine policies with $\delta(O) = MR$ occupy ranks 19 to 27. Because the printer is Optimal most of the time under those policies, a \$200 repair is paid on most jobs.
3. **"Always repair" keeps the printer in the best condition and is the worst policy.** It is Optimal after 94% of jobs and loses \$102.42 per job.
4. **The answer depends on the costs.** Preventive maintenance at \$50 costs half the revenue of an Optimal job. At a lower price it would pay, and a different policy would be best; the lab examines one such case.

### 5.3  What enumeration cannot do

Enumeration works here because there are only 27 policies, each needing one small linear system. The number of policies multiplies with every state added (§3.2), and a realistic model has far more policies than any computer could list. **Enumeration is not how large MDPs are solved in practice.** Larger problems are solved by methods that improve a policy step by step without listing all the others, such as dynamic programming; those methods are beyond the scope of this course. What carries over to a problem of any size is §4: any recommended policy, however it was found, induces a Markov chain whose long-run average reward can be computed and compared with the alternatives.

---

## 6  Where MDPs appear

| Domain | States | Actions | Objective |
|---|---|---|---|
| Manufacturing | Machine condition | Maintain, replace, do nothing | Minimize downtime and cost |
| Service systems | Queue length | Staffing level, routing | Minimize waiting and staffing cost |
| Healthcare | Patient health status | Treatment options | Maximize health outcomes |
| Supply chain | Inventory level | Order quantity | Minimize holding and shortage cost |
| Energy | Battery charge level | Charge, discharge, idle | Maximize market revenue |
| Finance | Portfolio allocation | Buy, sell, hold | Maximize risk-adjusted return |

Reinforcement learning, the technique behind game-playing programs and the fine-tuning of large language models, solves MDPs whose transition probabilities are unknown and must be learned from experience.

---

## Summary

| Concept | Meaning |
|---|---|
| **Markov decision process** | A Markov chain with a decision at each step |
| **Action** | A choice available to the decision maker after the state is observed |
| **Transition probabilities $p_{ij}(a)$** | How the action taken in state $i$ changes the probabilities of the next state; one matrix per action |
| **Reward $r(i, a)$** | The immediate payoff of taking action $a$ in state $i$ |
| **Policy $\delta$** | A rule that assigns an action to every state |
| **Policy evaluation** | Fix a policy → build its Markov chain → find the steady state → compute the long-run average reward |
| **Enumeration** | Evaluate every policy and choose the best; possible only for small problems |

Three points carry the week.

1. An MDP adds decisions to a Markov chain: one transition matrix and one reward for each action.
2. A policy reduces the MDP to an ordinary Markov chain, and its long-run average reward is a Week 11 calculation.
3. For a small problem, the best policy is found by evaluating every policy. The best policy balances the cost of acting against the value of the states it produces, and more intervention is not always better.

---

## Sources and References

These notes were prepared with the assistance of Claude (Anthropic) and re-level the instructor's own ISYE 371 (Spring 2026) course materials, as stated at the top of the notes. No passage is copied from a textbook; the wording is original. The subject matter is standard operations research, and the optional reference texts treat it at the locations listed below. None is required reading.

**Where the reference texts treat this material.**

- Markov decision processes: Hillier & Lieberman, §§19.1–19.2; Taha, Ch. 17.

**Specific results, methods, data and tools.**

- A deteriorating machine that can be left alone, maintained or repaired is a classic MDP setting; Hillier & Lieberman (§19.1) use a machine-maintenance prototype. The 3D-printer states, actions, transition probabilities and revenues used here come from the instructor's ISYE 371 notes and are not taken from that example.
- Evaluating a policy by the long-run average reward of the Markov chain it induces follows the policy-evaluation idea of Howard (1960).

**References.**

- Hillier, F. S., & Lieberman, G. J. (2021). *Introduction to Operations Research* (11th ed.). McGraw-Hill Education.
- Taha, H. A. (2023). *Operations Research: An Introduction* (11th ed.). Pearson.
- Howard, R. A. (1960). *Dynamic Programming and Markov Processes.* MIT Press.
