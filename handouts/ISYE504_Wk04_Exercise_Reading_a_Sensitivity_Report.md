# ISYE 504 · Week 4 Exercise — Reading a Sensitivity Report

*This exercise was prepared with the assistance of Claude (Anthropic). The instructor is responsible for all content and any errors.*

**Ungraded. Nothing is submitted.** Pencil and paper; no solver, no notebook, no calculator beyond arithmetic. Roughly twenty minutes. Worth doing before Homework 3, because Homework 3 assumes it.

The point of the exercise is that a sensitivity report answers some questions completely, answers others only inside a stated range, and answers a third kind not at all. Telling the three apart is the skill.

---

## The situation

Batavia Print & Bindery quotes commercial work on a weekly cycle. Three jobs are in front of the shop this week — brochures, catalogs and posters — and each passes through the press and the bindery and consumes paper stock. Quantities are in thousands of pieces.

| | Contribution margin (\$ per thousand) | Press (h per thousand) | Bindery (h per thousand) | Paper (thousand sheets per thousand) |
|---|---|---|---|---|
| Brochures | 240 | 1.0 | 0.5 | 2 |
| Catalogs | 760 | 3.0 | 2.0 | 6 |
| Posters | 300 | 1.5 | 0.4 | 3 |
| **Available this week** | | **120 h** | **65 h** | **360** |

A standing customer must receive at least 40 thousand brochures.

## The model

$$
\begin{aligned}
\max\quad & 240\,B + 760\,C + 300\,P && \text{(\$ per week)}\\
\text{s.t.}\quad & 1.0B + 3.0C + 1.5P \le 120 && \text{(press, hours)}\\
& 0.5B + 2.0C + 0.4P \le 65 && \text{(bindery, hours)}\\
& 2.0B + 6.0C + 3.0P \le 360 && \text{(paper, thousand sheets)}\\
& B \ge 40 && \text{(contract, thousand brochures)}\\
& B,\, C,\, P \ge 0
\end{aligned}
$$

$B$, $C$ and $P$ are thousands of brochures, catalogs and posters produced this week.

## The report

```
STATUS: solved
Margin: 29,200.00

VARIABLE             VALUE  REDUCED COST   OBJ COEF RANGE
Brochures          90.0000        0.0000   [ 231.111,  253.333]
Catalogs           10.0000        0.0000   [ 720.000,  805.714]
Posters             0.0000      -32.0000   [    -inf,  332.000]

CONSTRAINT            DUAL       SLACK   RHS RANGE
Press             200.0000      0.0000   [ 107.500,  130.000]
Bindery            80.0000      0.0000   [  60.000,   73.333]
Paper               0.0000    120.0000   [ 240.000,     +inf]
Contract            0.0000     50.0000   [   0.000,    0.000]
```

*A note on the last line. The solver simplified `Contract` — a constraint on a single variable — into a plain bound and did not compute a range for it, which is what `[0.000, 0.000]` means here. The dual and the slack on that row are still correct.*

---

## Questions

**1. What is limiting the shop.**
Name the binding constraints. Then state, in one sentence each and with the correct units, what the press dual and the paper dual mean.

**2. A press offer inside the range.**
A neighboring shop offers **10 hours of press time at \$150 an hour**. Using the report alone, state whether Batavia should take it and by how much it comes out ahead. Show the arithmetic.

**3. The same offer, larger.**
The offer is now **30 hours at \$150 an hour**. State what the report licenses you to conclude, and what it does not. If the report is not sufficient, say exactly what would have to be done instead — and say whether the true answer is likely to be better or worse than the number the report tempts you to compute.

**4. Posters.**
The shop makes no posters. State the margin at which posters would enter the plan, and where in the report that figure comes from.

**5. An uncertain margin.**
The \$240 brochure margin carries an allocated overhead figure that the controller says is good to about **\$10 either way**. State whether the plan is at risk from that uncertainty, and in which direction.

---

## Before checking your answers

Two of the five answers are "the report says so, here it is." Two require reading past the number to a range before answering. One is a question the report cannot answer at all. Identifying which is which is most of the exercise.

---

*ISYE 504, Fall 2026 · Northern Illinois University · Dr. Ziteng Wang*
