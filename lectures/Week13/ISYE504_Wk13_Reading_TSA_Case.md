# ISYE 504: Operations Research Models for ISYE Applications — Case Reading

## Week 13: The Spring 2026 Airport Checkpoint Crisis, Read as a Queuing System

**Northern Illinois University — Department of Industrial & Systems Engineering** | Fall 2026

**Week of:** November 16, 2026 | **Read after:** the Week 13 notes. Ungraded; the questions at the end are for self-study.

*This reading was prepared with the assistance of Claude (Anthropic). The instructor is responsible for all content and any errors. It is re-leveled from the ISYE 371 (Spring 2026) in-class case "The 2026 TSA Checkpoint Crisis: A Queuing Theory Perspective," written while the events it describes were under way. Changes from that case: it is written in the past tense; the analysis uses only the Week 13 tools (capacity, utilization, stability and Little's Law) and leaves multi-server formulas to Week 14; the discussion of priority lanes and redundancy is shortened. The facts and the reference list are carried over from the ISYE 371 case, which drew on news reports from March 2026; they describe conditions reported at that time and have not been updated. The rates and capacities in §2 are illustrative estimates, not measurements, as in the original case.*

---

## 1  What happened

Beginning on February 14, 2026, a partial federal government shutdown left Transportation Security Administration (TSA) officers working without pay. By late March, news reports described the longest checkpoint waits in the agency's history [2, 4]:

- waits of more than four hours at major hubs, including Houston George Bush Intercontinental (IAH), Atlanta, JFK and LaGuardia [1, 2, 4];
- callout rates of 40–50% at the worst-affected airports, and a national callout rate reported at a record 11.76% [1, 2];
- nearly 500 officers reported to have quit since the shutdown began [1, 5];
- at IAH, which normally operates 37 checkpoint lanes, fewer than half open [5, 8];
- airports advising passengers to arrive four hours before domestic flights rather than the usual two [8].

Immigration and Customs Enforcement (ICE) agents were deployed to 14 airports to help with identity checks, crowd control and exit lanes, and airport and airline staff helped with bins and passenger communication [1, 4, 5, 8]. None of them could operate the X-ray machines or body scanners [4].

---

## 2  The checkpoint as a queuing system

### 2.1  Components

| Component | At a checkpoint |
|---|---|
| Customers | Passengers needing screening |
| Servers | Screening lanes, each staffed by a team of officers |
| Service | Identity check, divesting into bins, X-ray of bags, body scan, re-collecting belongings |
| Arrival process | Driven by the departure schedule: heavy in the hours before departure banks, light otherwise |
| Queue discipline | First come, first served, with separate lanes for PreCheck passengers |

In Kendall notation the checkpoint is closer to M/G/$c$ than to M/M/1: arrivals from many independent passengers are close to memoryless, service times vary a great deal (a business traveler with one bag against a family with strollers), and there are many lanes. None of that matters for the argument below, which uses only capacity and Little's Law.

### 2.2  Capacity against demand

The ISYE 371 case estimated the following figures for IAH, using a published planning range for lane throughput [12].

| | Normal operations | During the shutdown |
|---|---|---|
| Lanes open | 37 | about 16 |
| Throughput per lane (estimate) | 150–180 passengers per hour | unchanged |
| Peak demand (illustrative estimate) | 4,000–5,000 passengers per hour | unchanged |
| Typical wait | 15–30 minutes | 60–270 minutes |

**Demand did not change. Only capacity did.** Take 160 passengers per hour per lane and a peak demand of 5,000 per hour.

- **Normal operations.** Capacity is $37 \times 160 = 5{,}920$ per hour, and the utilization of the checkpoint as a whole is $\rho = 5{,}000 / 5{,}920 = 0.84$. That is busy — on the steep part of Figure 1 in the notes — but stable.
- **During the shutdown.** Capacity is $16 \times 160 = 2{,}560$ per hour, and $\rho = 5{,}000 / 2{,}560 = 1.95$. Demand is almost twice capacity.

With $\rho > 1$ there is no steady state (notes §4.1). For as long as the peak lasts, the line grows by about $5{,}000 - 2{,}560 = 2{,}440$ passengers every hour. The waits did not become "longer"; the system stopped having an average wait at all, and the line was limited only by the end of the peak and by passengers arriving hours early.

### 2.3  How close the cliff is

The same arithmetic shows how little margin normal operations have. At 5,000 passengers per hour and 160 per lane, 31 lanes give a capacity of 4,960, which is below demand; 32 lanes give 5,120 and $\rho = 0.98$, which is stable on paper but sits at the top of the waiting curve. Losing 6 of 37 lanes — 16% of capacity — is enough to cross from a stable checkpoint to an unstable one. This is the waiting curve of the notes read from the other side: when a system runs at high utilization, a small loss of capacity, not only a small gain in demand, produces a very large change in waiting.

### 2.4  Little's Law at the checkpoint

In normal operations, with 5,000 passengers per hour passing through and a 20-minute average wait, Little's Law gives the average number of people in line:

$$L_q = \lambda W_q = 5{,}000 \times \frac{20}{60} \approx 1{,}670 \text{ passengers}.$$

A terminal's queuing space is designed for numbers of this order. During the shutdown, Little's Law could not be used in the same way, because its condition — a stable system over the period observed (notes §3.4) — failed: the line was growing throughout the peak, not fluctuating around an average.

---

## 3  Why some responses helped and others did not

**Adding staff away from the bottleneck.** A checkpoint is a sequence of stages: identity check, divesting, X-ray and body scan, re-collection. A passenger cannot leave faster than the slowest stage serves them. The ICE agents worked at the identity check and in crowd control, while the X-ray and body-scan stage, which only trained screeners can operate, set the capacity of each lane [4]. Adding capacity at a stage that is not the constraint does not raise the capacity of the lane.

**Restoring lanes.** The direct remedy is to raise capacity above demand again. Reports noted that a new officer takes months to train [2], so officers who quit could not be replaced quickly.

**Reducing demand at the peak.** Spreading departures, or arriving passengers, more evenly through the day lowers the peak $\lambda$, which is the rate that matters. Appointment-based screening goes further: it replaces memoryless arrivals with scheduled ones, which the notes §6 lists as a departure that shortens waits.

**Shortening service.** Automated screening lanes and CT scanners, which let passengers leave electronics and liquids in their bags, raise throughput per lane [10, 11]. Near $\rho = 1$, a modest gain in throughput per lane removes a large amount of waiting, for the same reason a modest loss of lanes added so much.

**Pooling lanes.** Concentrating the available officers in fewer, fully staffed checkpoints, served by one line, rather than spreading them thinly across many, is the pooling effect that Week 14 quantifies with multi-server models.

**Separate capacity.** Airports that use private security contractors instead of TSA screeners were reported to be unaffected by the shutdown [3]. Capacity that does not share a single point of failure is a form of resilience that no queuing formula captures, but the waiting curve explains its value: at high utilization, losing part of the capacity costs far more than its share.

---

## 4  The lesson

A system operating near full utilization is fragile. Its waiting time depends on the spare capacity $1 - \rho$, and when that spare capacity is small, a modest loss of servers or a modest rise in demand produces a disproportionate rise in waiting — and, past $\rho = 1$, a line that grows for as long as the condition lasts. The checkpoint crisis was a national demonstration of Figure 1 in the notes.

---

## Questions for self-study

1. Using the figures of §2.2, find the smallest number of lanes that keeps the IAH checkpoint stable at a peak demand of 4,000 passengers per hour, and at 5,000. State the utilization at each.
2. Automated lanes are estimated to raise throughput per lane from about 160 to about 192 passengers per hour. With 16 lanes open, what peak demand can the checkpoint serve with $\rho \le 0.85$? Compare it with the illustrative peak of 4,000–5,000.
3. A reporter wrote that "with less than half the lanes, waits roughly doubled." Using §2.2, explain in two sentences why "doubled" understates what happened, and why no single wait figure describes an unstable checkpoint.
4. Explain, using the notes §3.4, why $L_q = \lambda W_q$ cannot be used to estimate the length of the line at the height of the crisis, and what would need to be true for it to apply.
5. Name one response in §3 that works by lowering $\lambda$, one that works by raising $\mu$, and one that works by raising the number of servers. For the first, say which assumption of the notes §6 it changes and in which direction it moves the waiting time.

---

## References

*Carried over from the ISYE 371 case. Dates and links as listed there; not rechecked for this edition.*

1. CNN (March 26, 2026). "ICE agents take bigger role amid long TSA lines at airports." https://www.cnn.com/2026/03/26/us/tsa-airport-weekend-security-delays
2. NPR (March 25, 2026). "Travelers are facing the longest TSA wait times in history." https://www.npr.org/2026/03/25/nx-s1-5760981/tsa-wait-times-lines
3. NPR (March 21, 2026). "TSA wait times are unpredictable amid government shutdown." https://www.npr.org/2026/03/21/nx-s1-5755796/airport-security-tsa-lines-travel-tips
4. Time (March 24, 2026). "Why Are Airport Wait Times So Long? The TSA Crisis and ICE's Involvement, Explained." https://time.com/article/2026/03/24/airport-wait-times-security-lines-tsa-ice-dhs-shutdown
5. The Texas Tribune (March 27, 2026). "Long lines continue to plague Houston's busiest airport." https://www.texastribune.org/2026/03/27/texas-houston-airport-tsa-staffing-delays-lines
8. Houston Airports (updated March 25, 2026). "IAH Security — TSA Wait Times & Airport Security Updates." https://www.fly2houston.com/iah/security/
10. TSA.gov (August 4, 2025). "TSA to begin Operations at New East Security Checkpoint at DEN." https://www.tsa.gov/news/press/releases/2025/08/04/tsa-begin-operations-new-east-security-checkpoint-den
11. TSA.gov (September 22, 2020). "TSA highlights features of security checkpoint at The New SLC." https://www.tsa.gov/news/press/releases/2020/09/22/tsa-highlights-features-security-checkpoint-new-slc
12. Mead & Hunt (2021). "Terminal Capacity Analysis — Checkpoint Requirements and Planning Guide." https://iflysun.com/wp-content/uploads/2022/04/2-SUN-TAP-Terminal-Capacity-Analysis_21-11-30.pdf

*Reference numbers follow the ISYE 371 case; references 6, 7, 9, 13 and 14 of that case are not cited here.*
