# ISYE 504: Operations Research Models for ISYE Applications — Lecture Notes

## Week 11: Markov Chains — Watching a System Move Between States

**Northern Illinois University — Department of Industrial & Systems Engineering** | Fall 2026

**Instructor:** Dr. Ziteng Wang | **Week of:** November 2, 2026 | **Reading:** these notes, then the lab notebook.

**Learning objective:** Describe a system as a set of states and a one-step transition matrix built from a verbal or historical description; compute where the system is likely to be after $n$ steps; find the steady-state distribution as the solution of a linear system and use it to compute a long-run average cost; for a system with absorbing states, compute the expected time to absorption and the probability of each final outcome; and check a Markov model before acting on it.

*This lecture note was prepared with the assistance of Claude (Anthropic). The instructor is responsible for all content and any errors. It is re-leveled from the four ISYE 371 (Spring 2026) lecture notes on discrete-time Markov chains, whose examples it keeps; the classification of states (communicating classes, recurrence, periodicity), the Chapman–Kolmogorov equation, mean first-passage theory and the derivation of the fundamental matrix are not part of ISYE 504. The employee-career example adds a second exit to the ISYE 371 version. All companies and rates are constructed for teaching.*

---

## 1  A system that moves between states

Week 10 updated a belief about a fixed but unknown condition: a machine either was worn or was not, and the evidence revised the probability. This week the condition itself changes over time. A machine wears, is repaired and wears again; an employee is promoted or leaves; a customer orders, lapses and returns. The question is no longer what the condition *is*, but where the system is likely to be after a number of periods, how it behaves over the long run, and how long it takes to reach a state of interest.

Many operational records already describe a system in this way. After every print job, a 3D printer on a print farm is classified as **Optimal**, **Degraded** or **Down**. Each morning a construction manager classifies the day as **Good** or **Bad** for outdoor work. Each year, HR records an employee as a Junior, a Senior, a Manager, or as having left. Each Friday, a distributor records how many pallets are on hand.

Each example has the same three ingredients.

- A **state**: the condition of the system at one moment, chosen from a short list. The list of all states is the **state space**.
- A **step**: the regular interval at which the state is observed — a job, a day, a week, a year.
- **Transition probabilities**: the probability of moving from each state to each state in one step.

### 1.1  The Markov property

A **Markov chain** is a model of this kind in which the probability of the next state depends only on the current state, and not on the path by which the system arrived there. This is the **Markov property**, also called the **memoryless property**. For the printer, it says that a Degraded printer has the same chance of going Down on its next job whether it was Optimal or Down before; only "Degraded now" matters.

The property is an assumption about the model, not a fact about the world, and its reasonableness depends on how the states are defined. A machine whose failure probability rises with the number of weeks since its last overhaul is not Markov if the state is only "running" or "failed." It becomes Markov if the state records the condition that drives failure — "Good," "Worn," "Failed" — or, if necessary, the age itself. The standard remedy for a process with memory is to put the remembered quantity into the state.

Two further assumptions hold throughout the course. The states are observed at regular steps, and the transition probabilities do not change from one step to the next: the printer's chance of going from Degraded to Down is the same on job 3 as on job 300.

---

## 2  The transition matrix

### 2.1  Reading the matrix

The transition probabilities are collected in the **one-step transition matrix** $P$. Its entry $p_{ij}$ is the probability that a system in state $i$ now is in state $j$ one step later. From the print farm's maintenance logs:

| From \ To | Optimal (O) | Degraded (D) | Down (X) |
|---|---|---|---|
| **Optimal** | 0.7 | 0.2 | 0.1 |
| **Degraded** | 0.3 | 0.5 | 0.2 |
| **Down** | 0.2 | 0.3 | 0.5 |

The **row** is where the system is now; the **column** is where it goes next. A printer that is Degraded after a job is Optimal after the next job with probability 0.3, still Degraded with probability 0.5, and Down with probability 0.2. The diagonal entries are the probabilities of staying in the same state. Figure 1 shows the same information as a **transition diagram**: one circle per state and one arrow per nonzero entry, labeled with its probability.

![Figure 1. Transition diagram of the 3D printer chain.](ISYE504_Wk11_Fig1_Printer_Diagram.png)

Every transition matrix has two properties, and both are checked before the matrix is used.

1. Every entry lies between 0 and 1.
2. **Every row sums to 1.** From any state the system must go somewhere, including possibly nowhere new. The columns need not sum to 1, and generally do not.

### 2.2  Building the matrix from a description

In practice $P$ is rarely handed over as a table. It is built from a verbal rule, from historical counts, or from the logic of an operating policy. Three cases cover most situations.

**From historical frequencies.** Five years of weather records show that a Good day is followed by a Good day 80% of the time and a Bad day is followed by a Good day 40% of the time. Each row is completed by its complement:

| From \ To | Good | Bad |
|---|---|---|
| **Good** | 0.8 | 0.2 |
| **Bad** | 0.4 | 0.6 |

The two rows differ, so today's weather changes the forecast for tomorrow. If the two rows were identical, the days would be independent and a Markov chain would add nothing.

**From conditional wording.** Descriptions often state one event and then a second event *among those that remain*. The printer's Degraded row could have been recorded as: "A fault takes a Degraded printer Down in 20% of jobs. Of the jobs with no fault, three in eight end with the printer recalibrated to Optimal; otherwise it remains Degraded." The second sentence applies to the 80% of jobs without a fault, so

$$p_{DX} = 0.20, \qquad p_{DO} = 0.80 \times \tfrac{3}{8} = 0.30, \qquad p_{DD} = 0.80 \times \tfrac{5}{8} = 0.50.$$

Entering $\tfrac38 = 0.375$ directly as $p_{DO}$ is a common error. Here it would produce a row that sums to more than 1, which check 1 of §6 catches; Week 11 lab Part 2 shows a version of the same error that a row-sum check does not catch.

**From an operating rule.** A distributor of brake rotors reviews inventory every Friday. Weekly demand is 0, 1, 2 or 3 pallets with probabilities 0.2, 0.4, 0.3 and 0.1. Under an **(s, S) policy** with $s = 1$ and $S = 4$, an end-of-week level of 1 or less is immediately restocked to 4 pallets. The state is the level at the start of a week, so it can only be 2, 3 or 4. Each row follows from applying the rule to each possible demand:

| Start | Demand 0 | Demand 1 | Demand 2 | Demand 3 | Row of $P$ (to 2, 3, 4) |
|---|---|---|---|---|---|
| 2 | stays 2 | 1 → restock 4 | 0 → restock 4 | 0 → restock 4 | 0.2, 0.0, 0.8 |
| 3 | stays 3 | 2 | 1 → restock 4 | 0 → restock 4 | 0.4, 0.2, 0.4 |
| 4 | stays 4 | 3 | 2 | 1 → restock 4 | 0.3, 0.4, 0.3 |

The matrix here is a consequence of the policy. A different reorder point $s$ produces a different matrix, and therefore different long-run behavior; §4.4 returns to this point.

---

## 3  Where will the system be in $n$ steps?

### 3.1  Two steps, by paths

A printer has just finished a job in Optimal condition. The probability that it is Down after two more jobs is not $p_{OX} = 0.1$, because there are three ways to get there: the printer can pass through any of the three states after the first job. By the Markov property, the second step depends only on that intermediate state, so each path's probability is a product, and the paths are added.

| Path | First job | Second job | Product |
|---|---|---|---|
| O → O → X | 0.7 | 0.1 | 0.07 |
| O → D → X | 0.2 | 0.2 | 0.04 |
| O → X → X | 0.1 | 0.5 | 0.05 |
| | | **Total** | **0.16** |

### 3.2  Matrix multiplication does all the paths at once

The total above is row O of $P$ multiplied entry by entry with column X of $P$ and summed: $0.7(0.1) + 0.2(0.2) + 0.1(0.5)$. Doing the same for every pair of states is exactly matrix multiplication, so all two-step probabilities form the matrix $P^2 = P \times P$:

$$P^2 = \begin{pmatrix} 0.57 & 0.27 & 0.16 \\ 0.40 & 0.37 & 0.23 \\ 0.33 & 0.34 & 0.33 \end{pmatrix}.$$

In general, the $n$-step probabilities are the entries of $P^n$, the matrix multiplied by itself $n$ times. Every row of $P^n$ still sums to 1. In Python the computation is one line:

```python
import numpy as np
P  = np.array([[0.7, 0.2, 0.1],
               [0.3, 0.5, 0.2],
               [0.2, 0.3, 0.5]])
P2  = P @ P                              # two steps
P10 = np.linalg.matrix_power(P, 10)      # ten steps
```

One caution matters more than any other in this week's code. In `numpy`, `P @ P` is matrix multiplication, but **`P**2` squares each entry separately.** The second produces a matrix of the right shape and the wrong meaning: its entry for O → X is $0.1^2 = 0.01$ instead of 0.16, and its first row sums to 0.54 instead of 1. The same is true of `P**10`. Check 3 of §6 is designed to catch this.

### 3.3  Starting from a mix of states

$P^n$ answers the question for a system that starts in a known state. A fleet often starts in a mix. If the farm runs ten printers, six Optimal, three Degraded and one Down, the expected number in each state after two jobs is the row vector of counts multiplied by $P^2$:

$$(6,\ 3,\ 1)\, P^2 = (4.95,\ 3.07,\ 1.98).$$

The same calculation with probabilities in place of counts gives the distribution of a single printer whose starting state is uncertain.

### 3.4  The long run

Raising $P$ to higher powers shows a pattern.

| | $P^5$ | | | $P^{10}$ | | | $P^{20}$ | | |
|---|---|---|---|---|---|---|---|---|---|
| **From** | O | D | X | O | D | X | O | D | X |
| O | 0.4737 | 0.3131 | 0.2133 | 0.4636 | 0.3170 | 0.2194 | 0.4634 | 0.3171 | 0.2195 |
| D | 0.4583 | 0.3194 | 0.2223 | 0.4633 | 0.3171 | 0.2196 | 0.4634 | 0.3171 | 0.2195 |
| X | 0.4492 | 0.3221 | 0.2287 | 0.4631 | 0.3172 | 0.2197 | 0.4634 | 0.3171 | 0.2195 |

The rows become identical. After enough jobs, the probability of each condition no longer depends on the condition the printer started in. Figure 2 plots one column of $P^n$: the probability of being Down after $n$ jobs, from each starting state. The three curves begin far apart and meet at 0.2195 within about eight jobs.

![Figure 2. Probability that the printer is Down after n jobs, by starting state.](ISYE504_Wk11_Fig2_Convergence.png)

The common row is the **steady-state distribution**, and it can be found without computing any powers.

---

## 4  The steady state

### 4.1  The balance equations

The steady-state distribution is a row vector $\pi = (\pi_O, \pi_D, \pi_X)$ that does not change when the chain takes a step:

$$\pi P = \pi, \qquad \pi_O + \pi_D + \pi_X = 1.$$

Written out for the printer, $\pi P = \pi$ is one equation per state, read down the columns of $P$:

$$\begin{aligned}
\pi_O &= 0.7\,\pi_O + 0.3\,\pi_D + 0.2\,\pi_X \\
\pi_D &= 0.2\,\pi_O + 0.5\,\pi_D + 0.3\,\pi_X \\
\pi_X &= 0.1\,\pi_O + 0.2\,\pi_D + 0.5\,\pi_X
\end{aligned}$$

Each equation is a **balance**: in the long run, the probability flowing into a state each step equals the probability of being there. The equation for Down says that the long-run share of jobs that end Down is the share of Optimal jobs that go Down, plus the share of Degraded jobs that go Down, plus the share of Down jobs that stay Down.

### 4.2  Solving the system

The three balance equations are linear, but they are not independent: any one of them follows from the other two. The standard procedure is to drop one balance equation and replace it with the condition that the probabilities add to 1, which leaves three independent linear equations in three unknowns:

$$\begin{aligned}
0.3\,\pi_O - 0.3\,\pi_D - 0.2\,\pi_X &= 0 \\
-0.2\,\pi_O + 0.5\,\pi_D - 0.3\,\pi_X &= 0 \\
\pi_O + \pi_D + \pi_X &= 1
\end{aligned}$$

This is a system of linear equations of the kind the computer has solved throughout the term; it has no objective, so no optimization is needed. In Python:

```python
def steady_state(P):
    n = len(P)
    A = P.T - np.eye(n)      # row j: the balance equation of state j, all terms on the left
    A[-1, :] = 1             # replace the last balance equation with "probabilities add to 1"
    b = np.zeros(n); b[-1] = 1
    return np.linalg.solve(A, b)

pi = steady_state(P)         # array([0.4634, 0.3171, 0.2195])
```

The result is $\pi = (0.4634,\ 0.3171,\ 0.2195)$ — exactly $\tfrac{19}{41}, \tfrac{13}{41}, \tfrac{9}{41}$ — and it matches every row of $P^{20}$ in §3.4. Solving three equations replaces twenty matrix multiplications, and gives the exact limit rather than an approximation of it.

### 4.3  What the steady state means

$\pi_j$ is the **long-run fraction of steps the system spends in state $j$.** Over a long run of jobs, the printer is Optimal after about 46% of them, Degraded after 32% and Down after 22%, regardless of how it started.

The steady state is not a forecast for the next step. A printer that is Optimal now is Optimal after the next job with probability 0.7, the entry $p_{OO}$, not 0.4634. The steady state describes the long-run mix; the rows of $P$ and $P^n$ describe the near future from a known start. Confusing the two is a frequent error in reports, and §6 lists it among the model checks.

### 4.4  Long-run average cost — the cost of an operating rule

If each period spent in state $j$ costs $c_j$, the **long-run average cost per period** is

$$\bar c = \sum_{j} \pi_j\, c_j .$$

On the print farm a job costs \$5 in materials when the printer is Optimal, \$8 when it is Degraded (rework and slower speed) and \$20 when it is Down (a failed print and a repair). The long-run average cost is

$$\bar c = 0.4634(5) + 0.3171(8) + 0.2195(20) = \$9.24 \text{ per job},$$

of which \$4.39 comes from Down jobs alone.

This number is not a property of the printer. The transition matrix records how the farm currently runs: Degraded printers are recalibrated only when a technician happens to catch them, and Down printers are repaired when they fail. A different maintenance practice — recalibrating every Degraded printer, for example — changes the Degraded row of $P$, which changes $\pi$, which changes $\bar c$. **The long-run average cost belongs to an operating rule.** Comparing two rules therefore means building the chain each rule produces and comparing their long-run costs. That comparison is the subject of Week 12, and it uses nothing beyond this section.

### 4.5  When a steady state applies

The calculation of §4.2 describes the long run correctly when every state can be reached from every other state, eventually, and the chain does not cycle through its states on a fixed schedule. Chains built from operational data almost always satisfy both conditions. A practical test is the one already shown: if the rows of $P^{50}$ are identical to four decimal places, the steady state applies and equals that row. The chains of §5 fail the first condition, and require a different question.

---

## 5  Absorbing states

### 5.1  Chains that stop

A state is **absorbing** if, once entered, it is never left: its row of $P$ has a 1 on the diagonal and 0 elsewhere. The other states, which the system eventually leaves for good, are **transient**.

A company tracks each employee's career stage once a year: **Junior (J)**, **Senior (S)**, **Manager (M)**, or one of two exits — promoted to **Director**, which moves the employee onto the executive track and out of this pipeline, or **Departed** from the company. From ten years of HR records:

| From \ To | J | S | M | Director | Departed |
|---|---|---|---|---|---|
| **J** | 0.50 | 0.30 | 0.00 | 0.00 | 0.20 |
| **S** | 0.00 | 0.60 | 0.15 | 0.00 | 0.25 |
| **M** | 0.00 | 0.05 | 0.70 | 0.10 | 0.15 |
| **Director** | 0 | 0 | 0 | **1** | 0 |
| **Departed** | 0 | 0 | 0 | 0 | **1** |

Juniors cannot become Managers directly; Managers are occasionally moved back to Senior roles. Every employee eventually reaches one of the two exits, so a steady state across all five states is uninformative: after ten years, 87% of a cohort of new Juniors has Departed and 6% has become Directors, and the remainder dwindles toward zero. The useful questions are different: **how long** an employee spends in the pipeline, and **which exit** is reached.

### 5.2  Expected time to absorption and absorption probabilities

Both answers come from two pieces of $P$:

- $Q$: the rows and columns of the **transient** states (transient to transient);
- $R$: the rows of the transient states and the columns of the **absorbing** states (transient to absorbing).

For the career chain,

$$Q = \begin{pmatrix} 0.50 & 0.30 & 0.00 \\ 0.00 & 0.60 & 0.15 \\ 0.00 & 0.05 & 0.70 \end{pmatrix}, \qquad R = \begin{pmatrix} 0.00 & 0.20 \\ 0.00 & 0.25 \\ 0.10 & 0.15 \end{pmatrix}.$$

Three results are then computed, and are stated here without derivation.

| Quantity | Formula | Meaning |
|---|---|---|
| **Fundamental matrix** | $N = (I - Q)^{-1}$ | $n_{ij}$ = expected number of steps spent in transient state $j$ before absorption, starting from transient state $i$ |
| **Expected time to absorption** | $t = N\mathbf{1}$ (the row sums of $N$) | $t_i$ = expected number of steps until absorption, starting from $i$ |
| **Absorption probabilities** | $B = NR$ | $b_{ik}$ = probability of ending in absorbing state $k$, starting from $i$ |

Here $I$ is the identity matrix and $(I - Q)^{-1}$ its inverse, both of which the computer handles:

```python
Q = Pc[:3, :3]                   # transient rows, transient columns
R = Pc[:3, 3:]                   # transient rows, absorbing columns
N = np.linalg.inv(np.eye(3) - Q)
t = N.sum(axis=1)                # expected years in the pipeline
B = N @ R                        # probability of each exit
```

For the career chain:

| Start | Years as J | Years as S | Years as M | **Expected years, $t$** | **P(Director)** | **P(Departed)** |
|---|---|---|---|---|---|---|
| Junior | 2.00 | 1.60 | 0.80 | **4.4** | **0.0800** | 0.9200 |
| Senior | 0 | 2.67 | 1.33 | **4.0** | **0.1333** | 0.8667 |
| Manager | 0 | 0.44 | 3.56 | **4.0** | **0.3556** | 0.6444 |

A new Junior spends on average 4.4 years in the pipeline — two as a Junior, 1.6 as a Senior and 0.8 as a Manager — and becomes a Director with probability 0.08. Even a Manager reaches Director only about one time in three. For workforce planning, the table says that filling one Director role from within takes on average $1/0.08 = 12.5$ Junior hires.

The expected times satisfy a simple relation that serves as a hand check: the expected time from a state is one step plus the expected time from wherever the chain goes next, $t = \mathbf{1} + Qt$. For a Manager,

$$t_M = 1 + 0.05\,t_S + 0.70\,t_M = 1 + 0.05(4.0) + 0.70(4.0) = 4.0. \checkmark$$

### 5.3  How long until something first happens

The same tool answers a question about a chain with no absorbing states: how long until a given state is first reached. The state of interest is made absorbing — its row is replaced by a 1 on the diagonal — and the expected time to absorption is computed as in §5.2. The change affects only that calculation; the original chain is unchanged for every other purpose.

For the printer, making Down absorbing leaves $Q$ as the Optimal and Degraded rows and columns of $P$:

$$Q = \begin{pmatrix} 0.7 & 0.2 \\ 0.3 & 0.5 \end{pmatrix}, \qquad N = (I - Q)^{-1} = \begin{pmatrix} 5.56 & 2.22 \\ 3.33 & 3.33 \end{pmatrix}.$$

A printer that is Optimal now goes on average $5.56 + 2.22 = 7.78$ jobs before it is first Down, of which 5.56 are spent Optimal and 2.22 Degraded. One that is Degraded now goes 6.67 jobs. The difference, about one job, is the value of being in Optimal rather than Degraded condition, measured in jobs before the next failure.

---

## 6  Checking a Markov model

A Markov model fails in a small number of recognizable ways. Five checks, taking a few minutes, catch most of them.

1. **Every row sums to 1, and every entry lies between 0 and 1.** A row that sums to anything else has an entry misread or omitted. This check catches arithmetic, not meaning: a row can sum to 1 and still be wrong.
2. **Each row reads back to its source.** Every row is compared, sentence by sentence, with the description or data it came from. Conditional wording ("of those that do not fail...") is where most errors enter (§2.2), and a misread conditional often still sums to 1.
3. **One entry of $P^2$, computed by hand, matches the code.** Row $i$ of $P$ times column $j$ of $P$, summed, must equal entry $(i, j)$ of the computed $P^2$. This catches `P**2` in place of `P @ P` (§3.2), and confirms that rows and columns have not been swapped.
4. **The steady state is a probability distribution that the chain leaves unchanged.** $\pi$ sums to 1, every $\pi_j \ge 0$, $\pi P$ equals $\pi$, and $\pi$ matches a row of $P^{50}$.
5. **Absorption results are internally consistent.** Every row of $B$ sums to 1; every expected time is at least 1 step; and one expected time satisfies $t_i = 1 + \sum_j q_{ij} t_j$ by hand (§5.2).

Two further checks concern the model rather than the arithmetic, and neither can be settled by recomputation. The first is whether the Markov property is defensible: whether anything not recorded in the state — age, history, the season — changes the transition probabilities. The second is whether a reported number answers the question asked: a steady-state fraction answers a long-run question, and a row of $P^n$ answers a question about a known start a fixed number of steps ahead (§4.3).

The lab audits an AI-built transition matrix and the code that uses it. One error in the matrix fails check 1; a second sums correctly and is caught only by check 2; a third, in the code, is exposed by check 3.

---

## 7  Summary — the Vocabulary of Week 11

| Term | Meaning |
|---|---|
| **State, state space** | The condition of the system at one step; the list of all possible conditions. |
| **Markov (memoryless) property** | The next state depends only on the current state, not on the path taken to reach it. |
| **Transition matrix** $P$ | Entry $p_{ij}$ = probability of moving from state $i$ to state $j$ in one step. Rows sum to 1. |
| **$n$-step probabilities** | The entries of $P^n$ (matrix multiplication, `P @ P`, not `P**2`). |
| **Steady-state distribution** $\pi$ | The solution of $\pi P = \pi$, $\sum_j \pi_j = 1$; the long-run fraction of steps spent in each state. |
| **Long-run average cost** | $\sum_j \pi_j c_j$; a property of the operating rule that produced $P$. |
| **Absorbing state** | A state that is never left once entered; its row has a 1 on the diagonal. |
| **Fundamental matrix** $N$ | $(I - Q)^{-1}$; expected steps spent in each transient state before absorption. |
| **Expected time to absorption** $t$ | $N\mathbf{1}$, the row sums of $N$. |
| **Absorption probabilities** $B$ | $NR$; the probability of ending in each absorbing state. |

Three points carry the week.

1. A Markov chain is a list of states and a matrix of one-step probabilities. Building that matrix correctly from a description is most of the modeling work, and the checks of §6 apply to it before any result is used.
2. Short-run questions from a known start are answered by $P^n$; long-run questions are answered by the steady state, which is the solution of a linear system. The two answer different questions and give different numbers.
3. The long-run average cost of a chain is the cost of the operating rule that produced its transition matrix. Week 12 changes the rule and compares the costs.

---

## Practice — Markov Chains

Ungraded, and intended before Homework 8. Items 1, 4 and 5 can be answered without a computer.

1. For the construction-weather chain of §2.2, find the probability that a day three days after a Good day is Good, by listing the paths or by computing $P^3$. Then find the long-run fraction of Good days, and explain in one sentence why a schedule that needs 40 Good days should not be planned on 50 calendar days.
2. For the (s, S) inventory chain of §2.2, confirm that every row of $P$ sums to 1, find the steady-state distribution, and find the long-run average holding cost per week if every pallet on hand at the start of a week costs \$10 to hold.
3. In the career chain of §5.1, a leadership program raises the Manager-to-Director probability from 0.10 to 0.15 and lowers Manager-to-Departed from 0.15 to 0.10. Recompute the probability that a new Junior eventually becomes a Director. Explain why the expected years in the pipeline for a new Junior does not change.
4. The print farm's ten printers start as in §3.3. Using $P^5$ from §3.4, find the expected number of printers Down after five jobs, and compare it with the long-run figure from the steady state.
5. A colleague states: "The steady state says the printer is Optimal 46% of the time, so a printer that is Optimal now has a 46% chance of being Optimal after its next job." Write two sentences that correct the statement for a print-farm supervisor.

---

## Sources and References

These notes were prepared with the assistance of Claude (Anthropic) and re-level the instructor's own ISYE 371 (Spring 2026) course materials, as stated at the top of the notes. No passage is copied from a textbook; the wording is original. The subject matter is standard operations research, and the optional reference texts treat it at the locations listed below. None is required reading.

**Where the reference texts treat this material.**

- Discrete-time Markov chains, $n$-step probabilities, long-run (steady-state) behavior and absorbing states: Hillier & Lieberman, §§28.2–28.3, 28.5 and 28.7; Taha, Ch. 16.

**Specific results, methods, data and tools.**

- Matrix computations in the lab use NumPy (Harris et al., 2020).
- All companies and rates are constructed for teaching.

**References.**

- Hillier, F. S., & Lieberman, G. J. (2021). *Introduction to Operations Research* (11th ed.). McGraw-Hill Education.
- Taha, H. A. (2023). *Operations Research: An Introduction* (11th ed.). Pearson.
- Harris, C. R., et al. (2020). Array programming with NumPy. *Nature, 585*, 357–362.
