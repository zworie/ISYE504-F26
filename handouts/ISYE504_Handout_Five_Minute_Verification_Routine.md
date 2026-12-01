# The Five-Minute Verification Routine

*This handout was prepared with the assistance of Claude (Anthropic). The instructor is responsible for all content and any errors.*

### Five checks, in this order, on every model before you believe it.

> **Objective.** Catch the errors that leave you holding a model that *runs* and is *wrong* — yours, an AI's, or a colleague's spreadsheet.

---

## Why

A solver will hand you the optimal solution to the wrong model and never mention that anything
is off. An AI tool will hand you a model that reads beautifully and is missing a constraint. The
errors that matter here are not typos: a constraint dropped, an objective flipped, an index that
doesn't line up with the data, an infeasibility "fixed" by deleting the constraint that caused
it, a formula used outside the assumptions it was derived under. Every one of them returns a
number, and the number looks like a number.

So you check. Not by re-deriving anything — by running five cheap tests aimed squarely at those
five failures. The examples below all use the Week 1 Carpenter's Dilemma.

---

## The routine

### 1. Units

Read each constraint term by term and say the units out loud. They have to agree.

> *board-feet per table × tables + board-feet per chair × chairs ≤ board-feet available.* Consistent.

**What this catches.** Transcription slips, "helpful" AI rewrites, and any place a per-unit
figure got used as a total. You can't add hours to dollars.

### 2. Variable definitions

Write out what every variable means in words. Then read the objective and each constraint again,
asking one question: does it still mean that here?

> *T = oak tables **produced** next week*, whole tables — not "tables," and not *sold*.

**What this catches.** A variable that quietly changes meaning between lines: produced in one
place and sold in another, weekly in one and annual in the next, a quantity where you meant a
rate. Nobody spots this by reading for sense. You have to go looking for it.

### 3. Constraint count

List your constraints in English first. Count them. Count the ones in the model. The two numbers
have to match.

> *Lumber, labor, four chairs per table, whole units, nothing negative → five. The model has five.*

**What this catches.** A **missing** constraint, which is the mistake AI makes most often and the
only error on this list you cannot find by reading. A constraint that isn't there looks like
nothing at all until you count against a list you wrote yourself.

### 4. Tiny instance

Shrink the problem until it's small enough to check in your head. Two products, not forty. One
week, not twelve. Work out one plan you know is legal, then confirm the model agrees it's legal
and reports an optimum at least as good.

> *One table forces four chairs: 40 board-feet, 13 hours, \$220 profit. The model reports \$660,
> which is better. Consistent.*

**What this catches.** Sign errors, inequalities pointing the wrong way, off-by-one indexing, an
objective aimed the wrong direction. If the model calls your hand-checked plan infeasible, trust
the arithmetic and suspect the model.

### 5. Perturb one input

Change one number and check that the answer moves the way it obviously should. More labor
available, and profit goes up or stays put, never down. A more expensive input, and total cost
goes up or stays put. One change at a time — two at once tell you nothing.

> *Ten more labor hours: \$660 → \$810. Fifty more board-feet: still \$660. Lumber was never the
> binding limit, and now you know that too.*

**What this catches.** Flipped objectives and constraints attached to the wrong variable. It is
also the check that most often turns up the insight the manager actually wanted.

---

## Limits

The routine says nothing about whether this is the *right kind* of model for the decision in
front of you. It also says nothing about your data: a model can pass all five checks and still
rest on a number somebody guessed in a meeting in 2019. Where your parameters came from is part
of your formulation, and in this course you're expected to say so.

---

*ISYE 504, Fall 2026 · Northern Illinois University · Dr. Ziteng Wang*
