# ISYE 504: Operations Research Models for ISYE Applications — Lecture Notes

## Week 10: Bayesian Modeling — Updating Beliefs with Evidence

**Northern Illinois University — Department of Industrial & Systems Engineering** | Fall 2026

**Instructor:** Dr. Ziteng Wang | **Week of:** October 26, 2026 | **Reading:** these notes, then the lab notebook.

**Learning objective:** State a prior, a likelihood and a posterior for a practical question; compute a posterior with a frequency table, a tree and Bayes' rule, for two or more hypotheses; read a diagnostic test through its sensitivity, specificity and base rate; update a belief one observation at a time; use a posterior to compare the expected cost of two actions; and check a Bayesian calculation before acting on it.

*This lecture note was prepared with the assistance of Claude (Anthropic). The instructor is responsible for all content and any errors. It is re-leveled from the ISYE 371 (Spring 2026) lecture notes* Bayesian Modeling for Decision Making*, whose examples it keeps; the frequentist-versus-Bayesian discussion, the Naïve Bayes classifier, conjugate (beta–binomial) updating and decision trees are not part of ISYE 504. All companies and rates are constructed for teaching.*

---

## 1  From optimization to uncertainty

Weeks 2 through 8 treated every number in a model as known: a cost per unit, a capacity, a demand. The second half of the course treats systems in which some quantities are uncertain. This week takes up the first question that uncertainty raises: **how a belief should change when new evidence arrives.** A machine alarms; a part fails inspection; a supplier's lot contains a defect. Each observation is informative, but none is conclusive, and the size of the change it justifies depends on what was believed before.

The method is **Bayesian modeling**, and it rests on three quantities.

- The **prior**, $P(H)$: the probability of a hypothesis $H$ before the new evidence is seen. It usually comes from history — a defect rate, a fleet mix, a supplier's record.
- The **likelihood**, $P(E \mid H)$: the probability of seeing the evidence $E$ if the hypothesis is true. It describes the evidence source — how often a test flags a defective part, how often a sensor reads high on a worn machine.
- The **posterior**, $P(H \mid E)$: the probability of the hypothesis after the evidence is seen. This is the quantity a decision should rest on.

### 1.1  Probability as a count

Every calculation this week can be done by counting a large, imaginary group, and this is the most reliable way to do it. A probability of 0.05 means 5 in every 100, or 50 in every 1,000. The notation $P(A \mid B)$, read "the probability of $A$ given $B$," is a **conditional probability**: the fraction of the cases with $B$ that also have $A$. Its denominator is the group with $B$, not the whole population. The two conditional probabilities $P(A \mid B)$ and $P(B \mid A)$ have different denominators and are generally different numbers. Most errors in this subject come from treating them as the same.

Two rules are used throughout.

- **The multiplication rule.** The fraction of all cases that have both $H$ and $E$ is $P(H)\,P(E \mid H)$: first the fraction with $H$, then the fraction of those that also show $E$.
- **The law of total probability.** If the hypotheses $H_1, H_2, \ldots, H_n$ are mutually exclusive and one of them must be true, the overall probability of the evidence is the sum over the hypotheses,

$$P(E) = \sum_{i=1}^{n} P(H_i)\,P(E \mid H_i).$$

Two events are **independent** if knowing one does not change the probability of the other: $P(A \mid B) = P(A)$. Independence is an assumption to be justified, not a default; §5 shows where it enters and what happens when it fails.

---

## 2  Bayes' rule

### 2.1  The situation

A plant runs two types of CNC machine. Type A makes up 60% of the fleet and fails in a given month with probability 0.05; Type B makes up 40% and fails with probability 0.12. A machine has failed this month. The question is how likely it is to be a Type A machine.

The hypotheses are "Type A" and "Type B." The prior is the fleet mix, 0.60 and 0.40. The evidence is the failure, and its likelihoods are the failure rates, 0.05 and 0.12.

### 2.2  The table and the tree

Figure 1 follows a fleet of 1,000 machines.

![Figure 1. The CNC fleet as a tree of 1,000 machines.](ISYE504_Wk10_Fig1_CNC_Tree.png)

Of the 600 Type A machines, 5% fail: 30. Of the 400 Type B machines, 12% fail: 48. In all, 78 machines fail. The question concerns only these 78, and 30 of them are Type A:

$$P(\text{Type A} \mid \text{fails}) = \frac{30}{78} = 0.385.$$

The same count fits in a table, which is the form used for the rest of the week.

| Hypothesis | Prior | Likelihood $P(\text{fails} \mid H)$ | Prior × likelihood | Posterior |
|---|---|---|---|---|
| Type A | 0.60 | 0.05 | 0.030 | 0.030 / 0.078 = **0.385** |
| Type B | 0.40 | 0.12 | 0.048 | 0.048 / 0.078 = **0.615** |
| Sum | 1.00 | — | 0.078 = $P(\text{fails})$ | 1.000 |

Type A machines are the majority of the fleet, but a failed machine is more likely to be Type B, because Type B machines fail more than twice as often. The evidence moved the probability of Type B from 0.40 to 0.615. For maintenance planning, this says where spare parts and technician time for failures will be needed.

### 2.3  The formula

The table is Bayes' rule. For two hypotheses, $H$ and "not $H$" (written $\neg H$),

$$P(H \mid E) = \frac{P(E \mid H)\,P(H)}{P(E \mid H)\,P(H) + P(E \mid \neg H)\,P(\neg H)}.$$

The numerator is the "prior × likelihood" entry for $H$; the denominator is the column total, $P(E)$, from the law of total probability. The formula therefore says nothing the table does not. The table is preferred in practice because it shows every intermediate number, and an error in any of them is visible.

In words: **the posterior is proportional to prior × likelihood, scaled so that the posteriors add to 1.**

---

## 3  More than two hypotheses

The table extends without change to any number of hypotheses. A plant buys one component from three suppliers.

| Supplier | Share of volume (prior) | Defect rate (likelihood) | Prior × likelihood | Posterior |
|---|---|---|---|---|
| X | 0.50 | 0.02 | 0.010 | **0.345** |
| Y | 0.30 | 0.03 | 0.009 | **0.310** |
| Z | 0.20 | 0.05 | 0.010 | **0.345** |
| Sum | 1.00 | — | 0.029 | 1.000 |

A defective part is found on the line. Overall, 2.9% of parts are defective. Given the defect, Suppliers X and Z are equally likely sources, at 34.5% each, although Z's defect rate is two and a half times X's: X's volume offsets its better quality. The general form is

$$P(H_i \mid E) = \frac{P(E \mid H_i)\,P(H_i)}{\sum_{j=1}^{n} P(E \mid H_j)\,P(H_j)}.$$

The posterior answers a narrow question: *where did this defect most likely come from?* It does not, by itself, answer *which supplier to audit*. Halving Z's defect rate would remove $0.20 \times 0.025 = 0.005$ defects per part; halving X's would remove $0.50 \times 0.01 = 0.005$, the same amount. Which audit is worth doing therefore depends on which rate an audit can actually reduce, and at what cost. The posterior is an input to that judgment, not a substitute for it.

---

## 4  Diagnostic tests

### 4.1  Four outcomes and two rates

An inspection that classifies each item as positive (flagged) or negative (passed) can be right or wrong in two ways each.

| | **Actually defective** | **Actually good** |
|---|---|---|
| **Flagged (positive)** | True positive (TP) | False positive (FP) — a false alarm |
| **Passed (negative)** | False negative (FN) — a miss | True negative (TN) |

Two rates describe the test itself.

- **Sensitivity** $= P(\text{flagged} \mid \text{defective}) = \text{TP}/(\text{TP}+\text{FN})$: the fraction of defective items the test catches.
- **Specificity** $= P(\text{passed} \mid \text{good}) = \text{TN}/(\text{TN}+\text{FP})$: the fraction of good items the test passes. Its complement, $1 - \text{specificity}$, is the **false positive rate**.

Both are likelihoods. Neither answers the question an operator asks on seeing a flag, which is $P(\text{defective} \mid \text{flagged})$, a posterior. That posterior also depends on a third number, the **base rate**: the fraction of items that are defective before any test, which is the prior.

Two posteriors summarize a test in use:

- the **positive predictive value**, $\text{PPV} = P(\text{defective} \mid \text{flagged})$, and
- the **negative predictive value**, $\text{NPV} = P(\text{good} \mid \text{passed})$.

### 4.2  Chip inspection

A semiconductor plant inspects every chip with an automated optical inspection (AOI) system. Historically 3% of chips are defective. The AOI system has sensitivity 0.98 and specificity 0.95. Counting 10,000 chips:

| | Defective (300) | Good (9,700) | Total |
|---|---|---|---|
| Flagged | 294 | 485 | **779** |
| Passed | 6 | 9,215 | **9,221** |

The defective column is 300 chips, of which 98% (294) are flagged. The good column is 9,700 chips, of which 5% (485) are flagged by mistake. Of the 779 flagged chips, only 294 are defective:

$$\text{PPV} = \frac{294}{779} = 0.377.$$

Of the 9,221 passed chips, 9,215 are good, so $\text{NPV} = 9{,}215/9{,}221 = 0.99935$; a passed chip is defective with probability $6/9{,}221 = 0.00065$.

A test that catches 98% of defects produces flags that are wrong 62% of the time. The reason is visible in the table: good chips outnumber defective ones 32 to 1, so even a 5% false-alarm rate on the large group produces more flags (485) than a 98% catch rate on the small one (294). Reading sensitivity as if it were the PPV — "the test is 98% accurate, so a flagged chip is 98% likely defective" — is the **base-rate trap**. It confuses $P(\text{flagged} \mid \text{defective})$ with $P(\text{defective} \mid \text{flagged})$, the two conditional probabilities of §1.1 with different denominators.

The asymmetry runs the other way for negatives. Because defects are rare and the test misses few of them, a passed chip is almost certainly good. A negative result from this test is strong evidence; a positive result is weak evidence that warrants a second look.

### 4.3  The base rate decides

Figure 2 holds the test fixed and varies the base rate.

![Figure 2. The same test at different base rates.](ISYE504_Wk10_Fig2_Base_Rate.png)

At a 3% base rate, 37.7% of flags are real. At 4.85%, half are. At 1.26%, one in five. The same instrument, with the same sensitivity and specificity, means different things on different lines. Consequently, a test's specification sheet cannot say what a flag means; only the specification sheet together with the base rate of the population being tested can.

The effect is extreme for rare conditions. A screening test with sensitivity and specificity both 0.99, applied to a condition present in 1 of every 1,000 people, gives $\text{PPV} = 0.090$: about nine positives in a hundred are real. Confirmatory testing after a positive screen exists for exactly this reason, and the same logic governs two-stage inspection in manufacturing.

---

## 5  Sequential updating

### 5.1  Today's posterior is tomorrow's prior

Evidence often arrives one piece at a time. After each observation, the posterior becomes the prior for the next one, and the table of §2 is applied again.

A quality engineer receives a batch of components. It comes either from a good production run, in which 2% of items are defective, or from a bad run, with 15% defective. From the supplier's record, $P(\text{Good}) = 0.80$. Two items are inspected.

**First item: defective.**

| Batch | Prior | $P(\text{defective} \mid \text{batch})$ | Prior × likelihood | Posterior |
|---|---|---|---|---|
| Good | 0.800 | 0.02 | 0.0160 | **0.348** |
| Bad | 0.200 | 0.15 | 0.0300 | 0.652 |
| Sum | | | 0.0460 | |

**Second item: not defective.** The prior is now 0.348.

| Batch | Prior | $P(\text{not defective} \mid \text{batch})$ | Prior × likelihood | Posterior |
|---|---|---|---|---|
| Good | 0.348 | 0.98 | 0.3409 | **0.381** |
| Bad | 0.652 | 0.85 | 0.5543 | 0.619 |
| Sum | | | 0.8952 | |

One defect cut the probability of a good batch from 80% to 34.8%; one good item raised it only to 38.1%, because a good item is almost as likely from a bad batch (85%) as from a good one (98%).

### 5.2  Order does not matter

Treating the two items as one piece of evidence — one defective and one good, in either order — gives likelihoods $2(0.02)(0.98) = 0.0392$ for a good batch and $2(0.15)(0.85) = 0.255$ for a bad one, and

$$P(\text{Good} \mid \text{1 defective, 1 good}) = \frac{0.0392 \times 0.80}{0.0392 \times 0.80 + 0.255 \times 0.20} = 0.381,$$

the same answer. When observations are independent given the hypothesis, the final posterior depends only on the evidence collected, not on its order or on whether it was processed one item at a time. This property is also a check (§7): a sequential calculation and a batch calculation of the same evidence must agree.

The practical value of the sequential form is that a decision can be taken at any point. After the first defect, with $P(\text{Good})$ at 34.8%, an engineer might reject the batch, inspect more items, or tighten incoming inspection, without waiting for a full sample.

### 5.3  Which way the evidence pushes

Each update multiplies the odds on $H$ by the **likelihood ratio** $P(E \mid H) / P(E \mid \neg H)$. A ratio above 1 raises the probability of $H$, a ratio below 1 lowers it, and a ratio of 1 leaves it unchanged; the evidence is then uninformative. For a good batch, a defective item has ratio $0.02/0.15 = 0.13$ and a good item has ratio $0.98/0.85 = 1.15$. One defect carries far more information than one good item, which is what the two tables showed.

### 5.4  Several sensors on one machine

A machine is monitored by three sensors. From maintenance records, 15% of machines showing an abnormal operating pattern are close to failure. The sensors behave as follows.

| Sensor | $P(\text{high} \mid \text{failure imminent})$ | $P(\text{high} \mid \text{normal})$ |
|---|---|---|
| Vibration | 0.90 | 0.20 |
| Temperature | 0.80 | 0.15 |
| Noise | 0.70 | 0.25 |

A machine shows high vibration, high temperature and normal noise. Updating one reading at a time, starting from 0.15:

| After | $P(\text{reading} \mid \text{failure})$ | $P(\text{reading} \mid \text{normal})$ | $P(\text{failure imminent})$ |
|---|---|---|---|
| (prior) | | | 0.150 |
| High vibration | 0.90 | 0.20 | 0.443 |
| High temperature | 0.80 | 0.15 | 0.809 |
| Normal noise | 0.30 | 0.75 | **0.629** |

Normal noise is evidence *against* imminent failure (ratio $0.30/0.75 = 0.4$), so it pulls the probability down. The final 0.629 is the same whatever the order of the three readings.

This calculation assumes that the three sensors are **independent given the machine's condition**: once the condition is known, one sensor's reading says nothing more about another's. The assumption is what allows the likelihoods to be multiplied. It fails when sensors respond to the same physical cause — vibration and noise from one loose mount, for instance. The model then counts one piece of evidence twice and the posterior is **overconfident**, too close to 0 or 1. When readings are correlated, the honest course is to treat them as one combined piece of evidence with its own likelihoods, estimated from data.

---

## 6  Using the posterior: comparing two actions

A posterior matters because of what is done with it. Return to the chip plant of §4.2. A flagged chip can be **scrapped**, at a cost of \$8 (the value of the chip), or **shipped**. Shipping a defective chip leads to a field return costing \$40; shipping a good chip costs nothing. The expected cost of each action is computed with the posterior:

| Action | Expected cost per flagged chip |
|---|---|
| Scrap | \$8.00 |
| Ship | $0.377 \times \$40 = \$15.10$ |

Scrapping is cheaper. For a *passed* chip the same comparison gives $0.00065 \times \$40 = \$0.03$ against \$8 for scrapping, so passed chips are shipped.

The comparison has a **break-even probability**: shipping is cheaper exactly when $P(\text{defective}) \times \$40 < \$8$, that is, when $P(\text{defective}) < 0.20$. The decision therefore depends on the posterior only through which side of 0.20 it falls. Figure 2 shows where that line is crossed: at a base rate of 1.26%. On a line whose defect rate falls to 1%, the PPV is 0.165, the expected cost of shipping a flagged chip is \$6.61, and scrapping every flag would discard more value than it protects. The right response there is usually not to ship flagged chips but to add a second, more specific test for flagged chips only, whose result would update 0.165 again.

The same test, at the same cost figures, leads to different actions on different lines. The decision changed because the base rate changed, and only the posterior carries that information. This is the managerial content of the week.

The comparison here is one decision at one point in time. Multi-stage decisions — whether to buy a second test before deciding, and what that information is worth — belong to decision analysis, which this course does not cover.

---

## 7  Checking a Bayesian calculation

A Bayesian calculation can be wrong in ways that produce plausible numbers. Five checks catch most errors.

1. **The posteriors add to 1.** Across all hypotheses, the posterior column must sum to 1. If it does not, the normalization by $P(E)$ was skipped or computed from the wrong column.
2. **The direction is right.** Evidence with a likelihood ratio above 1 must raise the probability of the hypothesis; below 1, lower it (§5.3). A posterior that moves the wrong way signals a likelihood entered for the wrong hypothesis or a "pass" probability used for a "fail."
3. **The count agrees.** The calculation, rebuilt as a table of 1,000 or 10,000 items as in §4.2, must give the same answer as the formula; the count also makes the denominator explicit.
4. **The first updates agree with a hand calculation.** In a sequential loop, the first *two* updates, computed by hand, must match the program's. One is not enough: an error in how the prior is carried forward appears only at the second step.
5. **Sequential equals batch.** The final posterior of a sequential calculation must equal the posterior computed from all the evidence at once (§5.2).

Two further checks concern the model rather than the arithmetic: whether the prior describes the population actually being tested, and whether the independence assumption of §5.4 is defensible. Neither can be checked by recomputation.

The lab audits an AI-written loop that updates a machine-condition probability over 1,000 sensor readings. It runs, its first update is correct, and its final answer is wrong.

---

## 8  Summary — the Vocabulary of Week 10

| Term | Meaning |
|---|---|
| **Prior** $P(H)$ | The probability of a hypothesis before the new evidence. |
| **Likelihood** $P(E \mid H)$ | The probability of the evidence if the hypothesis is true; a property of the evidence source. |
| **Posterior** $P(H \mid E)$ | The probability of the hypothesis after the evidence; proportional to prior × likelihood. |
| **Bayes' rule** | $P(H_i \mid E) = P(E \mid H_i)P(H_i) \big/ \sum_j P(E \mid H_j)P(H_j)$. |
| **Base rate** | The prior for a diagnostic question: the fraction of items with the condition before testing. |
| **Sensitivity** | $P(\text{positive} \mid \text{condition present})$: the fraction of true cases the test catches. |
| **Specificity** | $P(\text{negative} \mid \text{condition absent})$: the fraction of clean cases the test passes. |
| **PPV / NPV** | $P(\text{condition} \mid \text{positive})$ and $P(\text{no condition} \mid \text{negative})$: posteriors that depend on the base rate. |
| **Likelihood ratio** | $P(E \mid H)/P(E \mid \neg H)$: above 1 the evidence supports $H$, below 1 it opposes it. |
| **Sequential updating** | Using each posterior as the prior for the next observation. |

Three points carry the week.

1. A posterior is prior × likelihood, normalized. A table of counts computes it, shows every step, and keeps the two conditional probabilities $P(E \mid H)$ and $P(H \mid E)$ apart.
2. Sensitivity and specificity describe a test; the base rate decides what its result means. A good test applied to a rare condition produces mostly false alarms.
3. A posterior is used by comparing the expected costs of the available actions. Because the comparison depends on the base rate, the same test and the same costs can call for different actions in different settings.

---

## Practice — Updating Beliefs

Ungraded, and intended before Homework 7. Each item can be answered from these notes without a computer.

1. A distribution center receives products from two warehouses. Warehouse A supplies 70% with a 4% damage rate; Warehouse B supplies 30% with an 8% damage rate. Using a table of 1,000 products, find the overall damage rate and the probability that a damaged product came from Warehouse A.
2. An assembly line is Normal 85% of the time, in a Minor Fault 12% and in a Major Fault 3%. An alarm sounds with probability 0.02, 0.70 and 0.95 in the three states. Build the Bayes table for an alarm and state the probability that the line has a fault of either kind.
3. A batch of raw material is High Quality (prior 0.70) or Low Quality (0.30). A sample passes with probability 0.90 from a high-quality batch and 0.50 from a low-quality one. Three samples give Pass, Pass, Fail. Update after each sample, then confirm the final answer with a single batch calculation.
4. Two inspection tests are available for a line with a 5% defect rate: Test A, sensitivity 0.95 and specificity 0.90; Test B, sensitivity 0.85 and specificity 0.98. Find the PPV and NPV of each. Which test better suits a first screen whose positives are re-inspected, and which better suits a final check whose positives are scrapped? Explain.
5. A colleague states that the AOI system of §4.2 is "98% accurate, so a flagged chip is 98% likely to be defective." Using the 10,000-chip table, write two sentences that correct the statement for a production manager without using the words *sensitivity* or *posterior*.

---

## Sources and References

These notes were prepared with the assistance of Claude (Anthropic) and re-level the instructor's own ISYE 371 (Spring 2026) course materials, as stated at the top of the notes. No passage is copied from a textbook; the wording is original. The subject matter is standard operations research, and the optional reference texts treat it at the locations listed below. None is required reading.

**Where the reference texts treat this material.**

- Conditional probability: Hillier & Lieberman, §24.4.
- Posterior probabilities used to inform a decision: Hillier & Lieberman, §16.3.

**Specific results, methods, data and tools.**

- Bayes' rule is due to Bayes (1763).
- §4.3 — neglect of the base rate when judging a positive test is the base-rate fallacy documented by Tversky & Kahneman (1974).
- All companies and rates are constructed for teaching.

**References.**

- Hillier, F. S., & Lieberman, G. J. (2021). *Introduction to Operations Research* (11th ed.). McGraw-Hill Education.
- Bayes, T. (1763). An essay towards solving a problem in the doctrine of chances. *Philosophical Transactions of the Royal Society of London, 53*, 370–418.
- Tversky, A., & Kahneman, D. (1974). Judgment under uncertainty: Heuristics and biases. *Science, 185*(4157), 1124–1131.
