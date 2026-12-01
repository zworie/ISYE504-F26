# ISYE 504 — Operations Research Models for ISYE Applications

## Homework 7 — Bayesian Updating (Week 10)

Northern Illinois University · Fall 2026 · Dr. Ziteng Wang

*This assignment was prepared with the assistance of Claude (Anthropic). The instructor is responsible for all content and any errors.*

**Learning objective.** Compute and interpret posteriors for a diagnostic test and for competing explanations of a defect, update a belief one observation at a time, use a posterior to compare the expected cost of two actions, and audit an AI answer that confuses a likelihood with a posterior.

---

### What is different about this assignment

Homework 6 graded network models solved in AMPL and `networkx`. This set opens the probabilistic half of the course and grades the Week 10 material only: **setting up a Bayes table** (hypotheses, priors, likelihoods), reading what a test result means at a given base rate, sequential updating, and the expected-cost comparison of the Week 10 notes §6. No AMPL is needed. The set can be completed after the Week 10 lab. The due date was posted in the course LMS.

---

### AI use

**Permitted, and you must disclose it** per the syllabus policy — name the tool and model and include a sharable link to the complete chat and prompt history. A statement that you used none is also a disclosure, and is fine.

Problem 2 audits an AI answer that sounds authoritative and reaches one correct recommendation for the wrong reason. Whatever a tool tells you, the evidence graded on this set is **your notebook's output** and your reasoning from it.

You remain responsible for everything you submit and you must be able to defend it in office hours without your notes.

---

### Instructions — read before you start

1. **Use the starter notebook**, `ISYE504_HW7_Starter.ipynb`. It carries the `bayes_table` function from the Week 10 lab and a cell for each part. **Do not edit this function.**
2. **Name the hypotheses, priors and likelihoods** before computing any posterior. A posterior reported without the table that produced it earns no credit.
3. **Report probabilities to four decimal places** and dollar amounts to the cent.
4. **Report answers in the result cells** provided. The numbers there must be the numbers your notebook produced.
5. **Submit the notebook** — a shared link or an uploaded `.ipynb`. Run **Runtime → Restart and run all** first and confirm it runs clean on a fresh runtime.
6. **100 points**: Problem 1, 60; Problem 2, 40. Due date posted in the course LMS.

---

## Problem 1 · Kaneville Bottling: what a flag means (60 points)

*Topic: Bayes table, diagnostic tests and the base rate, more than two hypotheses, sequential updating, expected cost of two actions. Week 10 notes §§2–6; Week 10 lab Parts 2–5.*

Kaneville Bottling fills and labels bottled iced tea. A label applied crooked or on the wrong flavor is a **mislabel**; a mislabeled bottle that reaches a retailer triggers a chargeback. A camera vision system inspects every labeled bottle and **flags** those it judges mislabeled. From audit data:

- 2% of bottles leaving the labeling area are mislabeled.
- The vision system flags 90% of mislabeled bottles (sensitivity 0.90) and passes 96% of correctly labeled bottles (specificity 0.96).

**(a) (13 pts)** Build the count table for 10,000 bottles: mislabeled and correct, flagged and passed, with row and column totals. From it, report the probability that a flagged bottle is mislabeled and the probability that a passed bottle is mislabeled. Confirm both with `bayes_table`. In one sentence, explain why fewer than a third of flagged bottles are mislabeled although the system catches 90% of mislabels.

**(b) (12 pts)** Three labeling machines feed the inspection station. L1 labels 50% of bottles and mislabels 1% of them; L2 labels 30% and mislabels 2%; L3 labels 20% and mislabels 4.5%. A retailer returns a mislabeled bottle, and its machine code is unreadable.

1. Confirm that these figures reproduce the overall 2% mislabel rate of part (a).
2. Report the probability that the bottle came from each machine.
3. L1 is the most common source of bottles. Explain, from the table, why it is not the most likely source of this mislabel.

**(c) (15 pts)** A new lot of label stock arrives from a new supplier. Kaneville's experience with new suppliers is that a lot is **Good** with probability 0.75 (2% of bottles labeled from it come out mislabeled) or **Bad** (10% mislabeled). Before running the lot in production, QA labels and hand-checks five bottles in a trial run. Hand checks are exact. The results, in order, are: **mislabeled, correct, correct, mislabeled, correct.**

1. Update $P(\text{Good})$ after each bottle and report the six values, starting with the prior.
2. Confirm the final value with a single batch calculation.
3. QA's rule is to reject a lot when $P(\text{Good})$ falls below 0.20. After which bottle, if any, would the lot be rejected? Explain why the third correct bottle (bottle 5) barely moves the probability.

**(d) (12 pts)** A flagged bottle can be **relabeled** by hand at a cost of \$0.60, or **shipped**. Shipping a mislabeled bottle costs a \$4.00 chargeback; shipping a correct bottle costs nothing.

1. Find the break-even probability of a mislabel at which the two actions cost the same.
2. Using part (a), report the expected cost per flagged bottle of each action, and state which is cheaper. Do the same for a passed bottle.

**(e) (8 pts)** In **no more than three sentences** to Kaneville's plant manager, who has asked whether the vision system's flags can be trusted, explain what a flag means on this line, what Kaneville should do with flagged bottles, and what would change that answer.

---

## Problem 2 · Part C Trap — an answer that confuses the two conditionals (40 points)

*Topic: auditing a Bayesian answer: the base rate, the two conditional probabilities, and what an error costs. Week 10 notes §4 and §7.*

Kaneville's quality supervisor asked an AI tool about **labeling machine L3** alone, which mislabels 4.5% of its bottles (Problem 1(b)). The same vision system (sensitivity 0.90, specificity 0.96) inspects L3's output. The question and the reply, **constructed for this course**, are:

> **Question.** On L3, 4.5% of bottles are mislabeled. Our vision system is 90% sensitive and 96% specific. When it flags an L3 bottle, how likely is a mislabel, and how likely is a mislabel in a bottle it passes? Relabeling costs \$0.60, a chargeback \$4.00, and a manual check of a bottle costs \$0.10 and finds every mislabel.
>
> **Reply.** *A flagged bottle is mislabeled with probability 0.90, the system's sensitivity. A passed bottle is mislabeled with probability 0.04, which is 1 − specificity: the system lets 4% of bottles through incorrectly. Recommendations: (1) relabel every flagged bottle, since 0.90 × \$4.00 = \$3.60 is far above \$0.60; (2) manually check every passed bottle, since 0.04 × \$4.00 = \$0.16 exceeds the \$0.10 check cost, so the check pays for itself.*

**(a) (10 pts)** The reply contains two probability errors. For each, state which conditional probability the reply reports, which one the question asked for, and why they differ.

**(b) (14 pts)** Build the 10,000-bottle count table for L3 and report the correct probability of a mislabel for a flagged bottle and for a passed bottle. Confirm both with `bayes_table`.

**(c) (8 pts)** Re-evaluate both recommendations with the correct probabilities. For recommendation (2), report, per 10,000 bottles from L3, the cost of the manual checks and the chargebacks they would prevent, and the net effect of adopting it. State whether recommendation (1) survives, and whether the reply's reasoning for it was sound.

**(d) (8 pts)** In **no more than three sentences** to the quality supervisor, explain what adopting the reply's advice would have cost, why the reply's numbers looked plausible, and which check of the Week 10 notes §7 exposes the error.

---

### Before you submit

1. **A table before every posterior**: hypotheses, priors, likelihoods.
2. **Posteriors add to 1** in every table you report.
3. **Four decimal places** for probabilities; cents for dollars.
4. **Restart and run all** on a fresh runtime, top to bottom, clean.

**AI disclosure.** The last cell of the notebook is a disclosure template. Name every tool and model you used and link to the complete chat history, or state that you used none.
