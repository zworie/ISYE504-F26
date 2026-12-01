# ISYE 504: Operations Research Models for ISYE Applications — Lecture Notes

## Week 13: Queuing Systems — Variability, Not Just Capacity

**Northern Illinois University — Department of Industrial & Systems Engineering** | Fall 2026

**Instructor:** Dr. Ziteng Wang | **Week of:** November 16, 2026 | **Reading:** these notes, then the lab notebook, then the TSA case reading.

**Learning objective:** Describe a waiting line by its arrival process, service process, number of servers and queue discipline; use Little's Law to obtain the average time in a system from the average number in it, or the reverse; compute the utilization of a single server and explain why waiting grows without limit as utilization approaches 1; compute and interpret the M/M/1 performance measures and use them to size a service rate or an arrival rate to a target; state what the M/M/1 assumptions claim and in which direction a real system departs from the model's answer; and check a queuing result before acting on it.

*This lecture note was prepared with the assistance of Claude (Anthropic). The instructor is responsible for all content and any errors. It is re-leveled from the ISYE 371 (Spring 2026) lecture notes "Queuing Systems — Session 1: Why Queues?", "Session 3: Performance Metrics & Little's Law" and "Session 4: The M/M/1 Queue." Changes from those notes: the probability machinery of Session 2 (the Poisson process, the exponential distribution, birth–death balance equations) is reduced to one paragraph (§2.3); the M/M/1 results are stated rather than derived; the help desk, engineering-change and inventory examples are new; and a section on the direction in which real systems depart from the model (§6) is added. Queues with several servers and queues with limited waiting room are the subject of Week 14. Practice item 3 is adapted from the ISYE 371 Session 4 Practice Problem 2. All companies, rates and costs are constructed for teaching.*

---

## 1  Why lines form

Prairie Engineering, a 600-person design firm, runs a walk-up IT help desk staffed by one technician. Requests arrive at an average of **5 per hour**, and a request takes the technician an average of **10 minutes**, so the technician could handle 6 per hour. Capacity exceeds demand by 20%. On paper there is no reason for anyone to wait.

The model of §5 says otherwise: the average visit to this desk lasts **one hour**, of which **50 minutes** are spent waiting for the technician to become free. Ten minutes of service cost an hour of an engineer's day.

The line forms because neither the arrivals nor the service times are regular. Requests do not arrive every 12 minutes; sometimes three arrive within five minutes and sometimes none arrive for half an hour. Some requests take two minutes and some take thirty. When requests bunch together, a line builds. When none arrive, the technician is idle — and idle time cannot be stored and spent later, when the next bunch arrives. Over a day the technician is busy 83% of the time and the line is still long, because the busy periods and the bunches of arrivals coincide.

This is the theme of the week: **waiting is caused by variability, not only by a shortage of capacity.** A system can have more capacity than demand on average and still keep its customers waiting for a long time, and the amount of waiting depends very strongly on how close the average demand is to the capacity (§4).

Queuing models answer the questions a manager of such a system asks: how long the average customer waits, how many customers are in line, how often the server is idle, and what a change in staffing, speed or demand will do to each. This week covers systems with one server. Systems with several servers in parallel, and the staffing decisions they raise, are the subject of Week 14.

---

## 2  The anatomy of a queuing system

### 2.1  The components

Every queuing system has the same five components.

| Component | Meaning | Help desk | Airport checkpoint (case reading) |
|---|---|---|---|
| **Arrival process** | How customers arrive: the average rate and how irregular it is | Requests from engineers, 5 per hour on average | Passengers, driven by the flight schedule |
| **Service process** | How long service takes: the average time and how variable it is | 10 minutes on average | Seconds per passenger, per screening lane |
| **Servers** | How many customers can be served at once | 1 technician | Several lanes in parallel |
| **Queue discipline** | The order in which waiting customers are served | First come, first served (FCFS) | FCFS, with separate lanes for some passengers |
| **System capacity** | How many customers can be in the system before arrivals are turned away | Unlimited for practical purposes | Limited by the space in the terminal |

The "customers" need not be people. Engineering change orders waiting for review, samples waiting for a laboratory test, trucks waiting for a dock and jobs waiting for a machine are all customers of a queuing system, and the same models apply to them.

### 2.2  Symbols

| Symbol | Meaning | Help desk |
|---|---|---|
| $\lambda$ | **Arrival rate**: average number of arrivals per unit time | 5 per hour |
| $\mu$ | **Service rate**: average number of customers one server can complete per unit time of continuous work | 6 per hour |
| $1/\mu$ | **Mean service time** | 1/6 hour = 10 minutes |
| $c$ | **Number of servers** | 1 |
| $\rho$ | **Utilization**: the fraction of time a server is busy | 0.8333 |
| $L$ | Average **number in the system** (waiting plus in service) | 5 |
| $L_q$ | Average **number waiting** in the queue | 4.17 |
| $W$ | Average **time in the system** (waiting plus service) | 60 minutes |
| $W_q$ | Average **time waiting** in the queue | 50 minutes |

$\lambda$ and $\mu$ are rates, measured in customers per unit of time; $1/\mu$, $W$ and $W_q$ are times. **$\lambda$ and $\mu$ must be stated in the same unit of time** before any formula is used. A service time of 10 minutes is a rate of $\mu = 60/10 = 6$ per hour, not 10 per hour and not 1/10 per hour. Most errors in queuing calculations are errors of this kind (§7, check 1).

### 2.3  Kendall notation

A queuing model is named in the form **A / S / c**: the arrival process, the service process and the number of servers. The letters used for A and S are

- **M** — *memoryless* (or Markovian): completely random, in the sense explained below;
- **D** — *deterministic*: every interarrival time, or every service time, is exactly the same;
- **G** — *general*: any distribution, described by its mean and its variability.

So M/M/1 is a single server with random arrivals and random service times; M/D/1 is the same with identical service times; M/M/3 has three servers. A fourth entry, as in M/M/1/$K$, gives the system capacity when it is limited.

"Memoryless" arrivals are arrivals from a large population of customers who act independently of one another, so that the time until the next arrival does not depend on how long it has been since the last one. The same property for service times means that the remaining time of a service in progress does not depend on how long it has already run. What this buys is the Week 11 idea: when both arrivals and service are memoryless, the future of the system depends only on how many customers are in it now, so the number in the system is a Markov chain, and its long-run behavior can be computed. The M/M/1 results of §5 come from exactly that calculation, which is not repeated here.

---

## 3  Little's Law

### 3.1  The law

For any system in which customers arrive, spend some time and leave, observed over a long enough period,

$$L = \lambda W .$$

The average number of customers in the system equals the rate at which they pass through it times the average time each one spends inside. The same law applies to any well-defined part of the system. Applied to the queue alone, and to the server alone,

$$L_q = \lambda W_q , \qquad \text{average number in service} = \lambda \cdot \frac{1}{\mu}.$$

Little's Law makes no assumption about the arrival process, the service times, the number of servers or the queue discipline. It holds for M/M/1, for a hospital, for a warehouse and for a project portfolio. It is the one queuing result that can be applied to almost any process an engineer or manager is responsible for, and it needs no model at all: any two of $L$, $\lambda$ and $W$ give the third.

### 3.2  Why it holds

Imagine every customer who passes through the system during a long period of $T$ hours paying a fee of \$1 for every hour spent inside. The total collected can be counted in two ways. Counted hour by hour, the system holds $L$ customers on average, so it collects $L$ dollars per hour and $L\,T$ dollars in all. Counted customer by customer, about $\lambda T$ customers pass through, each paying $W$ dollars on average, for $\lambda T \cdot W$ dollars in all. The two counts describe the same money, so $L\,T = \lambda T\, W$, and $L = \lambda W$.

### 3.3  Three applications

**The help desk.** If a count of the people at the desk, taken at random moments, averages 5, and 5 requests arrive per hour, then the average visit lasts $W = L/\lambda = 5/5 = 1$ hour. The figure is obtained without timing a single visit.

**Engineering change orders.** A manufacturer's engineering change board has, on average, **120** change orders open, and it closes **40** per week. The average change order is therefore open for

$$W = \frac{L}{\lambda} = \frac{120}{40} = 3 \text{ weeks}.$$

If the board promises customers a two-week turnaround, it cannot keep that promise on average without either closing more orders per week or carrying fewer open orders: at 40 closures per week, a two-week average requires $L = 40 \times 2 = 80$ open orders.

**Inventory.** A raw-material warehouse holds **9,000** units on average and the plant consumes **1,500** units per day. A unit therefore spends $W = 9{,}000 / 1{,}500 = 6$ days in the warehouse. "Days of supply" and "inventory turns," figures every operations manager reads, are Little's Law under other names.

### 3.4  What Little's Law requires

The law is general, but it is not free of conditions.

1. **The system is stable over the period observed.** Customers leave about as fast as they arrive, so the number inside is not steadily growing. A backlog that is growing week after week has no long-run average to which the law can be applied.
2. **$\lambda$ is the rate of customers who actually pass through** — the throughput. If some customers are turned away or leave without service, they are not counted in $\lambda$, nor in $L$ or $W$.
3. **$L$, $\lambda$ and $W$ describe the same boundary.** The number waiting pairs with the time waiting ($L_q$ with $W_q$), and the number in the system with the time in the system ($L$ with $W$). Mixing them is a common error.
4. **The units agree.** If $\lambda$ is per hour, $W$ comes out in hours.

---

## 4  Utilization and the waiting curve

### 4.1  Utilization

For a single server, the utilization is

$$\rho = \frac{\lambda}{\mu},$$

the ratio of the work arriving to the work the server can do. It is also the long-run fraction of time the server is busy: at the help desk, $\rho = 5/6 = 0.8333$, so the technician is busy 83% of the time and idle 17%, about 10 minutes in every hour.

A queue has a long-run average only if $\rho < 1$. If $\rho \ge 1$, work arrives at least as fast as it can be done; the line grows, on average, by $\lambda - \mu$ customers per unit of time for as long as the condition lasts, and the waiting time grows with it. Such a system is **unstable**. No formula for $L$ or $W$ applies to it, and §7, check 2 explains what the formulas return if they are applied anyway.

### 4.2  The waiting curve

For the M/M/1 model of §5, the average time in the system, measured in multiples of the mean service time, depends on the utilization alone:

$$\frac{W}{1/\mu} = \frac{1}{1 - \rho}, \qquad \frac{W_q}{1/\mu} = \frac{\rho}{1 - \rho}.$$

| Utilization $\rho$ | Time in system, in service times | Time waiting, in service times | Average number in system $L$ |
|---|---|---|---|
| 0.50 | 2 | 1 | 1 |
| 0.70 | 3.3 | 2.3 | 2.3 |
| 0.80 | 5 | 4 | 4 |
| 0.85 | 6.7 | 5.7 | 5.7 |
| 0.90 | 10 | 9 | 9 |
| 0.95 | 20 | 19 | 19 |
| 0.99 | 100 | 99 | 99 |

![Figure 1. Average time in the system and average time waiting, in multiples of the mean service time, as utilization increases (M/M/1).](ISYE504_Wk13_Fig1_Waiting_Curve.png)

Figure 1 is the most useful picture in this half of the course. At low utilization, more demand costs little waiting. Above about 80%, each further increase in utilization costs more waiting than the last: going from 80% to 90% doubles the time in the system, and going from 90% to 95% doubles it again. A server cannot be run near full utilization and also give short waits.

### 4.3  The help desk, 10% busier

Prairie Engineering plans to add a design team, which will raise help-desk requests by 10%, from 5 to 5.5 per hour. The technician's utilization rises from 83% to 92%. Figure 2 shows what happens to the average visit: it doubles, from **60 to 120 minutes**, and the average number of people at the desk rises from 5 to 11.

![Figure 2. Average time at the Prairie Engineering help desk as the arrival rate increases, with one technician serving 6 requests per hour on average.](ISYE504_Wk13_Fig2_Help_Desk.png)

A 10% increase in demand has doubled the time in the system. A manager who reasons "10% more requests, so about 10% longer waits" is wrong by a factor of ten, and the error grows the closer the desk is to full utilization.

### 4.4  Why the curve has this shape

The explanation is the one in §1. Each hour the technician is idle is capacity lost for good; it cannot be saved for the next bunch of arrivals. The only protection against bunches is spare capacity, and spare capacity is exactly $1 - \rho$. As $\rho$ approaches 1, the spare capacity shrinks toward zero and the line that a bunch of arrivals creates takes longer and longer to clear.

A common planning guideline for single-server systems is to keep utilization at or below about 0.8, and lower where waiting is expensive. The guideline is a consequence of Figure 1, not a law. The right utilization for a particular system depends on what an hour of server time costs and what an hour of a customer's waiting costs, a trade-off taken up in Homework 10 and in Week 14.

---

## 5  The M/M/1 queue

### 5.1  What the model assumes

| Feature | M/M/1 assumption |
|---|---|
| Arrivals | Memoryless, at a constant average rate $\lambda$ |
| Service times | Memoryless, at a constant average rate $\mu$ (mean $1/\mu$; the standard deviation equals the mean) |
| Servers | One |
| Queue discipline | First come, first served |
| Capacity | Unlimited; no customer is turned away and no customer leaves before service |
| Time horizon | Long run, with $\rho < 1$ |

Each line of this table is a claim about the real system, and §6 examines each one.

### 5.2  The results

With $\rho = \lambda/\mu < 1$, the long-run performance of the M/M/1 queue is

| Measure | Formula | Help desk ($\lambda = 5$, $\mu = 6$ per hour) |
|---|---|---|
| Utilization | $\rho = \lambda/\mu$ | 0.8333 |
| Probability the system is empty (server idle) | $P_0 = 1 - \rho$ | 0.1667 |
| Probability that $k$ or more customers are in the system | $\rho^{\,k}$ | $k = 5$: 0.4019 |
| Probability an arriving customer must wait | $\rho$ | 0.8333 |
| Average number in the system | $L = \dfrac{\rho}{1 - \rho}$ | 5 |
| Average number waiting | $L_q = \dfrac{\rho^2}{1 - \rho}$ | 4.17 |
| Average time in the system | $W = \dfrac{1}{\mu - \lambda}$ | 1 hour = 60 minutes |
| Average time waiting | $W_q = \dfrac{\rho}{\mu - \lambda}$ | 5/6 hour = 50 minutes |

These results are stated, not derived; they come from the steady state of the Markov chain described in §2.3. Four relations tie them together and are worth more than the formulas themselves, because they are how a result is checked:

$$L = \lambda W, \qquad L_q = \lambda W_q, \qquad W = W_q + \frac{1}{\mu}, \qquad L = L_q + \rho .$$

The first two are Little's Law. The third says the time in the system is the time waiting plus the time in service. The fourth says that the number in the system is the number waiting plus the number in service, and a single server is serving one customer a fraction $\rho$ of the time.

### 5.3  Reading the help desk results

- The technician is busy 83% of the time, and **five of every six engineers who come to the desk find it occupied** and must wait.
- The average engineer spends 60 minutes at the desk, of which 50 are spent waiting. Waiting is five times as long as service.
- On average 4.17 engineers are waiting at any moment. **Forty percent of the time, five or more engineers are at the desk.** With 5 arrivals per hour, an hour at the desk for each one is 5 engineer-hours lost every hour the desk is open, of which 4.17 are pure waiting.

That last figure turns a waiting time into a cost. At a loaded cost of, say, \$90 per engineer-hour, 4.17 hours of waiting per hour of operation cost about \$375 per hour — far more than a second technician or a faster process would cost. Week 14 makes this comparison formally.

### 5.4  Design: sizing a rate to a target

Because $W = 1/(\mu - \lambda)$, a target for $W$ can be turned around into a requirement on $\mu$ or a limit on $\lambda$.

**What service rate meets a target?** Prairie Engineering wants the average visit to last no more than 30 minutes ($W \le 0.5$ hour) at the current 5 requests per hour. Then

$$\mu - \lambda \ \ge\ \frac{1}{0.5} = 2 \quad\Longrightarrow\quad \mu \ \ge\ 7 \text{ per hour},$$

a mean service time of at most $60/7 = 8.57$ minutes. Cutting the average service time by 14%, from 10 to 8.57 minutes — through a self-service password reset, for example, which removes the shortest and most frequent requests — halves the average visit. The utilization falls to $5/7 = 0.71$.

**What demand can the desk absorb?** With the current technician ($\mu = 6$), the same target requires

$$\lambda \ \le\ \mu - \frac{1}{0.5} = 6 - 2 = 4 \text{ per hour}.$$

The desk meets a 30-minute target only if demand falls by 20%. The new design team, which raises demand, moves the desk the other way.

Both answers show the waiting curve at work. A modest change in the service rate or in demand, near high utilization, produces a large change in waiting.

### 5.5  The calculation in code

```python
def mm1(lam, mu):
    """M/M/1 performance measures. lam and mu must be in the same time unit;
    W and Wq are returned in that unit."""
    rho = lam / mu
    if rho >= 1:
        raise ValueError(f"rho = {rho:.3f} >= 1: the queue is unstable and has no steady state")
    return {"rho": rho, "P0": 1 - rho,
            "L": rho / (1 - rho),  "Lq": rho**2 / (1 - rho),
            "W": 1 / (mu - lam),   "Wq": rho / (mu - lam)}

m = mm1(5, 6)                        # per hour
print(m["W"] * 60, m["Wq"] * 60)     # 60.0, 50.0 minutes
```

The function refuses to return results when $\rho \ge 1$, for the reason given in §7, check 2.

---

## 6  What the assumptions claim, and which way reality bends

The M/M/1 results are exact only for a system that satisfies every line of the table in §5.1, and no real system does. The useful question is not whether the model is exactly right, but **in which direction a real system departs from its answer**. The table gives the direction for each assumption.

| Assumption | What real systems often do | Effect on real waiting, compared with the M/M/1 answer |
|---|---|---|
| Arrivals at a constant average rate | Demand peaks: Monday mornings, the hour after a software update, shift changes | **Longer at the peak.** A model built on the daily average understates waiting at the peak, and the peak is what customers remember. Model the peak period with the peak rate. |
| Memoryless arrivals | Arrivals come in batches (a meeting lets out; a truck delivers a full load of samples) | **Longer.** Batches are more irregular than memoryless arrivals. |
| | Arrivals are scheduled (appointments, timed releases) | **Shorter.** Scheduling removes much of the arrival variability. |
| Memoryless service times (standard deviation equal to the mean) | Many services are more regular than this: a standard test, a standard transaction | **Shorter.** If every service took exactly the same time (M/D/1), the average wait in queue would be half the M/M/1 figure. |
| | Some services are less regular: most tasks short, a few very long | **Longer.** Waiting grows with the variability of service times as well as with utilization. |
| One server who works whenever there is work | The server takes breaks, answers the phone, attends meetings | **Longer.** Interruptions lower the effective service rate and raise the effective utilization. |
| No customer leaves or is turned away | Customers who see a long line leave, or give up while waiting | **Shorter measured waits — but lost customers.** The line looks better than the model predicts because some of the demand has gone elsewhere, which is often a worse outcome. |
| Long run, starting from any condition | The system starts empty each morning and closes each evening | **Shorter early in the day**, approaching the model as the day goes on. |

Two conclusions follow. First, the M/M/1 answer is a reasonable first estimate for a single-server process, and it is pessimistic when service is more regular than exponential and optimistic when demand is peaked or bunched. Second, **the waiting curve survives every one of these departures**: whatever the distributions, waiting grows without limit as utilization approaches 1. The numbers in §5 may be off; the shape of Figure 1 is not.

Measuring the real system is the remedy when the stakes are high, and Little's Law (§3) is the tool that needs no model to do it. The lab compares an M/M/1 prediction with a week of measurements from a real-looking laboratory log.

---

## 7  Checking a queuing answer

Six checks apply to any queuing result, whether it comes from a hand calculation, a spreadsheet, a program or an AI tool.

1. **The units agree.** $\lambda$ and $\mu$ are stated in the same unit of time, and every result is converted explicitly: $W = 0.25$ when the rates are per hour means 15 minutes, not 25.
2. **The system is stable.** $\rho < 1$ is checked before any formula is used. The formulas do not warn when this fails: at the help desk with $\lambda = 7$ and $\mu = 6$, $W = 1/(\mu - \lambda) = -1$ hour, and $L = \rho/(1-\rho) = -7$ customers. A negative waiting time is the formula's way of saying that no steady state exists.
3. **The results agree with one another.** $L = \lambda W$, $L_q = \lambda W_q$, $W = W_q + 1/\mu$ and, for one server, $L = L_q + \rho$. A report whose figures fail these relations contains an error, whatever the source.
4. **The results respect obvious bounds.** $W$ is at least the mean service time; $W_q$ and $L_q$ are never negative; $\rho$ is between 0 and 1.
5. **The answer moves the right way, by a plausible amount.** Raising $\lambda$ slightly must raise every measure; raising $\mu$ must lower them. Near high utilization the change must be much larger than proportional (§4.3). An answer that scales waiting in proportion to demand has not used the model.
6. **The assumptions are stated, with their direction.** A recommendation names the assumptions that matter most for the system at hand and says whether each makes the real wait longer or shorter than the figure reported (§6).

---

## Summary

| Term | Meaning |
|---|---|
| **Arrival rate $\lambda$, service rate $\mu$** | Average arrivals per unit time; average completions per unit time of one busy server. Same time unit for both. |
| **Utilization $\rho$** | $\lambda/\mu$ for one server: the fraction of time the server is busy. A steady state exists only if $\rho < 1$. |
| **$L$, $L_q$, $W$, $W_q$** | Average number in the system and waiting; average time in the system and waiting. |
| **Kendall notation A/S/c** | Arrival process, service process, number of servers; M memoryless, D deterministic, G general. |
| **Little's Law** | $L = \lambda W$ (and $L_q = \lambda W_q$) for any stable system, with no assumption about distributions. |
| **Waiting curve** | $W = (1/\mu)/(1-\rho)$ for M/M/1: time in the system grows without limit as $\rho \to 1$. |
| **M/M/1** | One server, memoryless arrivals and service, FCFS, unlimited capacity; results in §5.2. |

Three points carry the week.

1. Waiting is caused by variability as well as by a shortage of capacity, and its amount depends very strongly on utilization. Near full utilization, a small increase in demand or a small loss of capacity produces a large increase in waiting.
2. Little's Law, $L = \lambda W$, holds for almost any process and needs no model. It turns a count of what is in a system into the time spent there, and is the first tool to use on a real process.
3. The M/M/1 results size a single server to a target, and they are reported with their assumptions and with the direction in which each assumption moves the real answer.

---

## Practice — Queuing Systems

Ungraded, and intended before Homework 10. Items 1 and 4 can be answered without a computer; the others need only a calculator.

1. A purchasing department has, on average, 84 purchase requisitions open, and it completes 28 per working day. Find the average time a requisition is open. The department's target is two working days; at the same completion rate, how many requisitions can be open on average if the target is met?
2. A tool crib is staffed by one attendant. Mechanics arrive at 24 per hour, and serving one takes 2 minutes on average. Treating the crib as M/M/1, find $\rho$, $L$, $L_q$, $W$ and $W_q$, with times in minutes, and confirm all four relations of §5.2. Then find $W$ if arrivals rise to 26 per hour, and state the percentage increase in arrivals and in $W$.
3. An automated guided vehicle (AGV) serves a warehouse. Transport requests arrive at 12 per hour, and a transport takes 4 minutes on average. Find $\rho$ and $W_q$. Management wants $W_q$ no more than 5 minutes: is the AGV sufficient? A faster AGV would take 3 minutes per transport on average; does it meet the target? *(Adapted from ISYE 371, Queuing Session 4, Practice Problem 2.)*
4. The Prairie Engineering IT manager writes: "The technician is busy only 83% of the time. There is 17% slack, so the new design team's 10% increase in requests can be absorbed without anyone noticing." Using §4 and §5, reply in no more than two sentences, with numbers.
5. A report on a single-server inspection station states: "$\lambda = 9$ per hour, $\mu = 10$ per hour, $L = 9$, $L_q = 8.1$, $W = 60$ minutes, $W_q = 48$ minutes." Apply checks 2, 3 and 4 of §7. Which figure is wrong, and what is its correct value?

---

## Sources and References

These notes were prepared with the assistance of Claude (Anthropic) and re-level the instructor's own ISYE 371 (Spring 2026) course materials, as stated at the top of the notes. No passage is copied from a textbook; the wording is original. The subject matter is standard operations research, and the optional reference texts treat it at the locations listed below. None is required reading.

**Where the reference texts treat this material.**

- Structure of queuing models, Little's Law and the M/M/1 model: Hillier & Lieberman, §§17.2 and 17.6; Taha, Ch. 18.
- Applying queuing results to design decisions: Hillier & Lieberman, Ch. 26.

**Specific results, methods, data and tools.**

- §3 — Little's Law (Little, 1961).
- §2.3 — the A/S/c naming convention is due to Kendall (1953).
- The companion reading on airport security lines carries its own references.

**References.**

- Hillier, F. S., & Lieberman, G. J. (2021). *Introduction to Operations Research* (11th ed.). McGraw-Hill Education.
- Taha, H. A. (2023). *Operations Research: An Introduction* (11th ed.). Pearson.
- Kendall, D. G. (1953). Stochastic processes occurring in the theory of queues and their analysis by the method of the imbedded Markov chain. *The Annals of Mathematical Statistics, 24*(3), 338–354.
- Little, J. D. C. (1961). A proof for the queuing formula: $L = \lambda W$. *Operations Research, 9*(3), 383–387.
