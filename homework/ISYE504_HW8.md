# ISYE 504 — Operations Research Models for ISYE Applications

## Homework 8 — Markov Chains (Week 11)

Northern Illinois University · Fall 2026 · Dr. Ziteng Wang

*This assignment was prepared with the assistance of Claude (Anthropic). The instructor is responsible for all content and any errors.*

**Learning objective.** Build a Markov chain from a description and use it to answer short-run, long-run and time-until questions about a portfolio of accounts, and audit an AI analysis of a chain that misuses the transition matrix and the expected time to absorption.

---

### What is different about this assignment

Homework 7 updated beliefs about a fixed, unknown state. This set grades the Week 11 material, where the state itself changes from one period to the next: **building a transition matrix** from a description, $n$-step probabilities, the steady state and the long-run average of a monthly figure, and the time until a state is first reached. No AMPL is needed. The set can be completed after the Week 11 lab. The due date was posted in the course LMS.

---

### AI use

**Permitted, and you must disclose it** per the syllabus policy — name the tool and model and include a sharable link to the complete chat and prompt history. A statement that you used none is also a disclosure, and is fine.

A transition matrix that a tool builds for you is yours to check: Week 11 lab Part 2 shows what such a matrix can get wrong while still passing a row-sum check. Problem 2 audits an analysis whose matrix is correct and whose conclusions are not. Whatever a tool tells you, the evidence graded on this set is **your notebook's output** and your reasoning from it.

You remain responsible for everything you submit and you must be able to defend it in office hours without your notes.

---

### Instructions — read before you start

1. **Use the starter notebook**, `ISYE504_HW8_Starter.ipynb`. It carries the `show`, `steady_state` and `absorption` functions from the Week 11 lab and a cell for each part. **Do not edit these functions.**
2. **Show the transition matrix** before any result computed from it.
3. **Report probabilities to four decimal places**, dollar amounts to the cent, and expected times to two decimal places.
4. **Report answers in the result cells** provided. The numbers there must be the numbers your notebook produced.
5. **Submit the notebook** — a shared link or an uploaded `.ipynb`. Run **Runtime → Restart and run all** first and confirm it runs clean on a fresh runtime.
6. **100 points**: Problem 1, 70; Problem 2, 30. Due date posted in the course LMS.

---

## Problem 1 · Kishwaukee Industrial Supply: where accounts go (70 points)

*Topic: building a transition matrix from a description, $n$-step probabilities, the steady state, long-run average margin, time until a state is first reached. Week 11 notes §§2–6; Week 11 lab Parts 2–5.*

Kishwaukee Industrial Supply sells maintenance and repair parts to about 500 small manufacturers. At the end of each month, the sales team classifies every account as **Active**, **Lapsing** or **Dormant**. From three years of account records:

- An Active account remains Active the next month with probability 0.80; otherwise it becomes Lapsing.
- A Lapsing account returns to Active with probability 0.40. Of the Lapsing accounts that do not return, one in four becomes Dormant; the rest remain Lapsing.
- A win-back campaign reactivates 10% of Dormant accounts each month, directly to Active. The others remain Dormant.

Each month an Active account earns a gross margin of \$2,400 and a Lapsing account \$600; a Dormant account earns nothing. Servicing an Active or Lapsing account costs \$200 a month, and the win-back campaign costs \$50 a month for each Dormant account.

**(a) (14 pts)** Build the transition matrix $P$ with the states in the order Active, Lapsing, Dormant. For each row, name the sentence it comes from and show the arithmetic for every entry that comes from conditional wording. Run check 1 of the Week 11 notes §6 with `show`.

**(b) (8 pts)** A newly signed account starts Active. Report the probability that it is Active, Lapsing and Dormant three months later. Compute the two-month probability Active → Active by hand and confirm it against your code.

**(c) (10 pts)** Find the steady-state distribution with `steady_state` and confirm it against a row of $P^{60}$. State, for a portfolio of 500 accounts, how many are Dormant at any given time in the long run.

**(d) (14 pts)**

1. Report the long-run average **net** margin per account per month: gross margin less the service or campaign cost of each state.
2. The vice president of sales writes: *"Our accounts are Active 52% of the time in the long run, so a newly signed account should be Active in about 52% of its first three months."* Using $P^n$, compute the expected fraction of months 1, 2 and 3 in which a newly signed account is Active. In **no more than two sentences**, explain why the answer differs from the steady-state value.

**(e) (14 pts)**

1. Find the expected number of months until a newly signed account first becomes Dormant, and the same for an account that is Lapsing now. *(Week 11 notes §5.3.)*
2. A Lapsing account will either return to Active or become Dormant first. Using `absorption` with **both** Active and Dormant treated as absorbing, find the probability that a Lapsing account returns to Active before it becomes Dormant. Confirm the result by hand from the Lapsing row of $P$, and explain in one sentence why the hand calculation is so short.

**(f) (10 pts)** In **no more than three sentences** to the vice president of sales, state what share of accounts is Dormant at any given time and how long a new account typically stays engaged before it first goes Dormant, and explain from part (e)(2) and the Dormant row of $P$ why the sales team's attention is better spent on Lapsing accounts than on Dormant ones.

---

## Problem 2 · Part C Trap — a correct matrix, used wrongly (30 points)

*Topic: a starting mix multiplied on the correct side, expected time to absorption, the checks of a Markov model. Week 11 notes §3.3, §5.2 and §6.*

Sycamore Precision Components tracks maintenance work orders at the end of each working day as **Open** (in the maintenance queue), **Escalated** (waiting on parts or an outside vendor) or **Closed**. From a year of work-order records:

$$
P = \begin{array}{c|ccc}
 & \text{Open} & \text{Escalated} & \text{Closed} \\ \hline
\text{Open} & 0.50 & 0.15 & 0.35 \\
\text{Escalated} & 0.20 & 0.60 & 0.20 \\
\text{Closed} & 0 & 0 & 1
\end{array}
$$

An Escalated order returns to Open when its parts arrive. Closed is absorbing. Today 120 orders are Open and 30 are Escalated. The plant promises production supervisors that a new work order is closed in an average of **no more than 3 working days**.

The maintenance manager asked an AI tool for tomorrow's workload and for whether the promise is kept. The reply, **constructed for this course**, is:

> *The transition matrix is valid: every row sums to 1. Multiplying it by today's counts, `P @ np.array([120, 30, 0])`, gives tomorrow's workload: 64.5 Open, 42.0 Escalated and 0.0 Closed. A new order closes with probability 0.35 each day, so it takes $1/0.35 = 2.86$ working days on average to close; an Escalated order closes with probability 0.20 a day and takes $1/0.20 = 5.00$ days. The 3-day promise for new orders is met.*

**(a) (10 pts)**

1. Name a check that the reply's forecast fails, and show the failing figure. Name the check of the Week 11 notes §6 that this error falls under.
2. Report the correct expected number of Open, Escalated and Closed orders tomorrow.
3. In **one sentence**, state what the reply's calculation multiplied together.

**(b) (14 pts)**

1. With `absorption`, find the expected number of working days until an Open order and an Escalated order is Closed.
2. Apply check 5 of the Week 11 notes §6 to the reply's two figures: substitute them into $t_i = 1 + \sum_j q_{ij} t_j$ for both rows and report what each side gives.
3. In **no more than two sentences**, explain why $1/0.35$ understates the time to close a new order and $1/0.20$ overstates the time to close an Escalated one.
4. State whether the 3-day promise is kept.

**(c) (6 pts)** In **no more than three sentences** to the maintenance manager, state tomorrow's expected workload, whether the 3-day promise is kept and by how much it is missed or met, and why the reply's figures cannot be relied on.

---

### Before you submit

1. **A checked transition matrix** before every Markov result; **every row of $P$ adds to 1**.
2. **Counts are conserved**: an expected mix of accounts or orders adds to the number you started with.
3. **Four decimal places** for probabilities; cents for dollars; two decimal places for expected times.
4. **Restart and run all** on a fresh runtime, top to bottom, clean.

**AI disclosure.** The last cell of the notebook is a disclosure template. Name every tool and model you used and link to the complete chat history, or state that you used none.
