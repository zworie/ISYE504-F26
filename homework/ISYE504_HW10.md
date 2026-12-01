# ISYE 504 — Operations Research Models for ISYE Applications

## Homework 10 — Queuing (Week 13)

Northern Illinois University · Fall 2026 · Dr. Ziteng Wang

*This assignment was prepared with the assistance of Claude (Anthropic). The instructor is responsible for all content and any errors.*

**Learning objective.** Apply Little's Law to measured data, compute and interpret the M/M/1 measures, price the cost of waiting, size a service rate to a target, and audit a queuing analysis for its units, its stability and its assumptions.

---

### What is different about this assignment

Homework 9 chose actions for a chain that moves once a month. This set grades the Week 13 queuing tools on systems where customers arrive and wait: Problem 1 on a receiving dock with measured data, from Little's Law to a crew decision priced in dollars, and Problem 2 on an analysis whose arithmetic is right and whose conclusion is not. No AMPL is needed. The set can be completed after the Week 13 lab. The due date was posted in the course LMS.

---

### AI use

**Permitted, and you must disclose it** per the syllabus policy — name the tool and model and include a sharable link to the complete chat and prompt history. A statement that you used none is also a disclosure, and is fine.

Problem 2 audits a queuing analysis of the kind an AI tool produces; the Week 13 lab, Part 7, shows what such answers can get wrong while sounding authoritative. A figure that a tool gives you is yours to check against the checks of the Week 13 notes §7. Whatever a tool tells you, the evidence graded on this set is **your notebook's output** and your reasoning from it.

You remain responsible for everything you submit and you must be able to defend it in office hours without your notes.

---

### Instructions — read before you start

1. **Use the starter notebook**, `ISYE504_HW10_Starter.ipynb`. It carries the `mm1` function from the Week 13 lab and a cell for each part. **Do not edit this function.**
2. **State the time unit of every rate** before using it, and report times in the unit the question asks for.
3. **Report probabilities to four decimal places** and dollar amounts to the cent.
4. **Report answers in the result cells** provided. The numbers there must be the numbers your notebook produced.
5. **Submit the notebook** — a shared link or an uploaded `.ipynb`. Run **Runtime → Restart and run all** first and confirm it runs clean on a fresh runtime.
6. **100 points**: Problem 1, 60; Problem 2, 40. Due date posted in the course LMS.

---

## Problem 1 · Ogle Valley Foods: the receiving dock (60 points)

*Topic: Little's Law on measured data, M/M/1 measures and their relations, the effect of more demand, the cost of waiting. Week 13 notes §§3–5; Week 13 lab Parts 2–6.*

Ogle Valley Foods, a regional grocery wholesaler, receives inbound trucks at one dock door of its DeKalb distribution center. Receiving is open 16 hours a day. Trucks arrive without appointments and are unloaded one at a time, in order of arrival, by a single crew; a truck that arrives while the door is busy waits in the yard. Carriers bill Ogle Valley **\$75 for every hour a truck waits in the yard** for the door.

The yard-management system has four weeks of data. Over 320 open hours, **640 trucks** were received. Readings of the system taken every 15 minutes show, on average, **3.4 trucks waiting** in the yard and **0.8 trucks at the door** being unloaded. Time studies give an average unloading time of **24 minutes** per truck.

**(a) (14 pts)** Use Little's Law only — no queuing model.

1. Find the arrival rate in trucks per hour, the average time a truck waits in the yard, the average time at the door and the average time on site, all in minutes.
2. What fraction of the open hours is the door busy? State which application of Little's Law gives it, and check it against the unloading time.

**(b) (16 pts)** Now treat the dock as an M/M/1 queue, with the arrival rate of (a) and the 24-minute unloading time.

1. Using `mm1`, report $\rho$, $P_0$, $L$, $L_q$, $W$ and $W_q$, with times in minutes, and confirm the four relations of the notes §5.2.
2. Report the probability that an arriving truck must wait, and the fraction of the time that 4 or more trucks are on site.
3. The model's average wait in the yard differs from the measured one in (a). State the difference, and name one assumption of the notes §6 that would move the real wait in that direction at this dock.

**(c) (12 pts)** A new retail customer will add **4 trucks a day** to the dock.

1. Report the new arrival rate, $\rho$, $W$ and $W_q$, and the percentage change in $W_q$ against (b).
2. Find the hourly cost of trucks waiting in the yard, before and after the new customer.

**(d) (18 pts)** Adding a second forklift and driver to the crew would cut the average unloading time to **18.75 minutes**, at an added cost of **\$55 per open hour**.

1. Ogle Valley promises carriers an average of **no more than 90 minutes on site**. With the new customer, report $\rho$, $W$ and $W_q$ with the larger crew, and whether the promise is kept.
2. Compare the hourly cost of the two options — the crew cost added plus the cost of trucks waiting in the yard — and state the saving per open hour of the better one.
3. In **no more than three sentences** to the distribution-center manager, state what to do, what it saves and does to time on site, and one assumption that would make the real saving larger or smaller, with its direction.

---

## Problem 2 · Part C Trap — auditing a permit-review analysis (40 points)

*Topic: stability, using an average over a period that contains an unstable stretch, backlog growth, sizing a service rate to a target, assumptions and their direction. Week 13 notes §§4–7; Week 13 lab Part 7; Week 13 TSA case reading.*

A county building department has one commercial plan reviewer. A review takes **2.5 hours** of the reviewer's time on average, and the reviewer works 8 hours a day. Applications are reviewed in order of arrival. The department promises applicants a decision in an average of **5 working days**. Over a year of 250 working days the department receives an average of **2.8 applications per working day**, but in the spring building season — March through May, **65 working days** — it receives **3.6 per working day**.

The building commissioner asked an AI tool whether the promise is being kept and forwarded the reply, **constructed for this course**:

> *With a mean review time of 2.5 hours, the reviewer completes $\mu = 1/2.5 = 0.4$ applications per hour, or $0.4 \times 8 = 3.2$ per working day. Applications arrive at $\lambda = 2.8$ per working day, so $\rho = 2.8/3.2 = 0.875$, below 1, and the queue is stable. For an M/M/1 queue, $W = 1/(\mu - \lambda) = 1/(3.2 - 2.8) = 2.5$ working days and $W_q = \rho/(\mu - \lambda) = 2.19$ working days. Little's Law confirms the result: $L = \lambda W = 2.8 \times 2.5 = 7$ applications in the department on average. The department meets its 5-day promise with a wide margin throughout the year.*

**(a) (10 pts)**

1. Reproduce the reply's $\rho$, $W$, $W_q$ and $L$ with `mm1`.
2. Apply checks 1, 3 and 4 of the notes §7 to the reply. State the result of each.

**(b) (14 pts)**

1. Compute $\rho$ for the spring season. State what `mm1` does with the spring rates, and what $1/(\mu - \lambda)$ returns.
2. Assuming the backlog is empty on March 1, about how many applications are waiting by the end of May? About how many working days does an application submitted at the end of May wait before its review begins?
3. Find the average arrival rate for the other 185 working days of the year. At that rate, about how many working days does the spring backlog take to clear?

**(c) (8 pts)** Find the service rate per working day, and the average review time in hours, that would keep the 5-day promise on average during the spring season. By what percentage would the average review have to be shortened?

**(d) (8 pts)**

1. In **one sentence**, state the error in the reply, using the vocabulary of the notes.
2. In **no more than three sentences** to the commissioner, state whether the promise is kept, when it is not, and one assumption of the notes §6 that makes the real spring situation better or worse than your figures in (b), with its direction.

---

### Before you submit

1. **One time unit** for every rate in a queuing calculation, and $\rho < 1$ confirmed before any queuing formula is used.
2. **Four decimal places** for probabilities; cents for dollars.
3. **Restart and run all** on a fresh runtime, top to bottom, clean.

**AI disclosure.** The last cell of the notebook is a disclosure template. Name every tool and model you used and link to the complete chat history, or state that you used none.
