# ISYE 504: Operations Research Models for ISYE Applications — Lecture Notes

## Week 2: Introduction to Linear Optimization Models

**Northern Illinois University — Department of Industrial & Systems Engineering** | Fall 2026

**Instructor:** Dr. Ziteng Wang | **Week of:** August 31, 2026 | **Reading:** none — these notes are the reading.

**Learning objective:** Translate a verbal decision problem into a linear optimization model, and recognize which of five standard model families a new problem belongs to.

*This lecture note was prepared with the assistance of Claude (Anthropic). The instructor is responsible for all content and any errors.*

---

## 1  Why Linear Optimization Comes First

Week 1 established a vocabulary: decision variables, objective function, constraints, parameters. This week applies that vocabulary to the most widely used model class in operations research.

A model is a **linear optimization model** — a *linear program*, or LP — when three conditions hold:

1. The objective function is a weighted sum of the decision variables.
2. Every constraint is a weighted sum of the decision variables compared to a number by $\le$, $=$, or $\ge$.
3. The decision variables can take any value in a continuous range.

That is a narrow definition, and four properties justify beginning there.

**Linearity is often close enough.** Real cost curves bend and real yields taper, but over the range a decision actually moves — this month's production, next quarter's staffing — a straight line usually falls within the noise of the available data. A model built on estimates good to $\pm 10\%$ does not deserve a cost curve accurate to three decimals.

**Linear models scale.** A modern solver handles a linear program with hundreds of thousands of variables in seconds, reliably, without tuning. No other model class in this course has that property. Leaving linearity behind, of which Week 5's integer variables are the first step, costs solve time and costs confidence in the answer.

**Linear models report more than the answer.** Week 3 covers the sensitivity report: what one more machine-hour is worth, which constraint is holding the plan back, how far a cost can drift before the plan changes. That report is a by-product of the linear structure, and to a manager it is often worth more than the plan itself.

**Linearity is the vocabulary the rest of the course is built on.** Integer models (Weeks 5–6) are linear models with some variables restricted to whole numbers. Network models (Weeks 7–8) are linear models with a particular structure. Even Week 12's Markov decision processes have a linear-programming formulation.

---

## 2  The Translation Problem

The mathematics this week is arithmetic. The difficulty is the translation, going from a paragraph a plant manager wrote to a formulation a solver can read, and it yields to practice rather than to cleverness.

Three questions, asked in this order, on every problem for the rest of the term:

> **1. What do I get to choose?** → decision variables
> **2. What am I trying to make large or small?** → objective function
> **3. What is off limits?** → constraints

The order matters. A formulation that begins with the objective tends to produce variables that cannot express the constraints.

### 2.1  Variables are defined in words before they appear in mathematics

Week 1 stated this rule; this week enforces it. A complete definition has three parts:

> $x_1$ = the number of **mounting brackets** produced **next week**, in **units**

The thing, the time period, the unit of measure. A missing part corrupts the constraints in a way that is nearly impossible to locate later. A model whose variables are undefined earns a zero on the midterm and the final regardless of whether the arithmetic is correct, because an undefined variable is not a model.

Undefined variables are also the most reliable place to catch an AI-generated formulation. Asked to model a staffing problem, an AI tool will produce $x_i$ without ever saying whether $x_i$ counts *people working shift $i$* or *shifts worked by person $i$*. Those are different models with different answers.

### 2.2  Units constrain the constraints

Every term inside one constraint carries the same unit. If the left side accumulates hours, the right side is hours. Dollars cannot be added to pounds, and a constraint that does so is wrong even though the solver returns a number for it. Checking units takes thirty seconds and catches a large fraction of all formulation errors, which is why it is step one of the Five-Minute Verification Routine.

---

## 3  Notation: Indices, Sets, and Summation

Two products can be called $x$ and $y$. Forty cannot. The notation below is assumed nowhere else in this course and is developed here from the beginning.

### 3.1  Subscripts are labels, not multiplication

Write $x_1, x_2, x_3$ instead of $x, y, z$. The subscript is a **label** identifying which item the quantity refers to. $x_3$ is not "$x$ times 3"; it is the third member of a list of quantities that all mean the same kind of thing.

The subscript is called an **index**. The list of values it runs over is an **index set**:

$$x_j \text{ for } j = 1, 2, 3 \qquad \text{or} \qquad x_j \text{ for } j \in P$$

read as "$x$ sub $j$, for $j$ in $P$," where $P$ is the set of products. Written with names instead of numbers, $P = \{\text{bracket}, \text{housing}, \text{frame}\}$ and $x_{\text{bracket}}$ is the quantity of brackets. Solvers accept either; names are easier to debug.

### 3.2  Summation notation

Summation notation is shorthand for addition over a list.

$$\sum_{j=1}^{3} x_j \quad = \quad x_1 + x_2 + x_3$$

Read it left to right as an instruction: *start $j$ at 1, stop at 3, and for each value of $j$, write down $x_j$ and add it to the running total.* The $\Sigma$ is a capital Greek sigma, for "sum."

A weighted sum puts a coefficient inside:

$$\sum_{j=1}^{3} c_j x_j \quad = \quad c_1 x_1 + c_2 x_2 + c_3 x_3$$

If $c_j$ is the margin per unit of product $j$ and $x_j$ is the number produced, then $c_j x_j$ is the margin from product $j$ and the sum is total margin. Every objective function in this course is a weighted sum written this way.

When the index set has a name, the limits move under the sigma:

$$\sum_{j \in P} c_j x_j$$

read "sum over $j$ in $P$." This is the form to prefer, because $P$ can grow from three products to three hundred without touching the formula.

### 3.3  Two indices

Some quantities need two labels. If $x_{ij}$ is the number of units shipped **from plant $i$ to warehouse $j$**, it takes both subscripts to identify the shipment. A double sum adds over both:

$$\sum_{i \in I} \sum_{j \in J} c_{ij} x_{ij}$$

For every plant $i$ and every warehouse $j$, multiply the unit cost $c_{ij}$ by the shipment $x_{ij}$, and add all of those products together. With 3 plants and 4 warehouses that is 12 terms. The notation is the same whether there are 12 terms or 12,000.

A single sum with one index left free is a different object:

$$\sum_{j \in J} x_{ij} \le s_i \qquad \text{for all } i \in I$$

Here $j$ is summed away but $i$ is not. This is not one constraint but **one constraint for each plant $i$**, three constraints if there are three plants. "For all $i \in I$" is the instruction to make copies. Most constraints in the remainder of this course are written this way, and reading them correctly is most of what "reading a formulation" means.

### 3.4  A vocabulary to check yourself against

| Symbol | Name | What it holds |
|---|---|---|
| $j$, $i$, $t$ | index | A label. Conventionally $j$ for products, $i$ for sources, $t$ for time periods. |
| $P$, $R$, $T$ | index set | The list of values an index runs over. |
| $x_j$ | decision variable | Something you choose. Unknown until the solver runs. |
| $c_j$, $a_{ij}$, $b_i$ | parameter | A number you supply. Known before the solver runs. |
| $\sum_{j \in P}$ | summation | "Add the following over every $j$ in $P$." |
| "for all $i \in I$" | replication | Make one copy of this constraint per $i$. |

The distinction between a **decision variable** and a **parameter** causes the most trouble under time pressure. One test: a quantity that can be looked up, requested from someone, or found in a spreadsheet is a parameter. A quantity that exists only after somebody decides is a variable.

---

## 4  What "Linear" Assumes

A linear program makes four assumptions about the world. Each of them fails somewhere, and identifying which one broke is how a model that produced an unacceptable plan gets diagnosed.

**Proportionality.** Doubling a decision doubles its contribution. Making 200 brackets earns twice what 100 earn and uses twice the machine time. This fails wherever there are quantity discounts, learning curves, or a setup cost incurred once regardless of volume. Fixed setup costs are the most common break, and Week 5 handles them with binary variables.

**Additivity.** Contributions add up with no interaction. Total machine time is the sum of each product's machine time, with no extra changeover penalty for running two products in the same week. This fails in sequence-dependent setups.

**Divisibility.** Fractional answers are meaningful. Producing 673.3 pounds of an alloy is fine; opening 2.4 warehouses is not, and hiring 22.33 people is not. When the answer must be whole, an LP will still return a fraction, and rounding it is not the same as solving the integer problem. Week 5 addresses this.

**Certainty.** Every parameter is known. It is not: margins, yields, and demands are all estimates. Week 3's sensitivity analysis is the practical answer, replacing the pretense of exactness with a measurement of how far the numbers can move before the recommendation changes.

A failed assumption is not a reason to abandon the LP. It is a reason to state the assumption, solve the model, and say in which direction reality bends the answer. Stating what a model assumes and how it is therefore wrong is a required part of every recommendation in this course.

---

## 5  Five Model Families

The rest of this week is five worked models. They are five recurring *shapes*, and once the shapes are familiar most real problems declare which one they are within a paragraph.

| # | Family | The decision | The signature constraint |
|---|---|---|---|
| 1 | Resource allocation / product mix | How much of each thing to make | $\le$ on a shared resource |
| 2 | Blending | What proportions to combine inputs in | Composition specification, plus a batch total |
| 3 | Covering | How many of a resource to schedule | $\ge$ on a requirement, with overlap |
| 4 | Multi-period planning | How much to do in each period | An $=$ balance linking period to period |
| 5 | Transportation | How much to move between locations | Supply out, demand in, on two indices |

Each is built below with data, and every figure reported was computed.

---

### 5.1  Model 1 — Resource Allocation: What Should the Plant Make?

**The situation.** Kishwaukee Fabrication is a contract metal shop with three products: a **mounting bracket**, a **pump housing**, and a **drive frame**. Each passes through machining, welding, and inspection, and each consumes those three departments in different proportions. Capacity is fixed for the coming week; the shop cannot hire a welder by Tuesday. One customer holds a standing agreement for at least 120 brackets a week. The plant manager wants next week's most profitable schedule.

| Product | Contribution margin | Machining (h/unit) | Welding (h/unit) | Inspection (h/unit) |
|---|---|---|---|---|
| Mounting bracket | \$20 | 0.5 | 0.2 | 0.1 |
| Pump housing | \$42 | 0.8 | 0.6 | 0.2 |
| Drive frame | \$90 | 2.0 | 1.0 | 0.5 |
| **Available this week** | | **340 h** | **190 h** | **80 h** |

**Step 1 — decisions.** The manager chooses quantities.

> $x_1$ = mounting brackets produced next week (units)
> $x_2$ = pump housings produced next week (units)
> $x_3$ = drive frames produced next week (units)

**Step 2 — objective.** Total contribution margin, in dollars per week:

$$\max\; 20x_1 + 42x_2 + 90x_3$$

**Step 3 — constraints.** One per department. Each says *hours consumed cannot exceed hours available*, and every term is in hours:

$$
\begin{aligned}
0.5x_1 + 0.8x_2 + 2.0x_3 &\le 340 &&\text{(machining, hours)}\\
0.2x_1 + 0.6x_2 + 1.0x_3 &\le 190 &&\text{(welding, hours)}\\
0.1x_1 + 0.2x_2 + 0.5x_3 &\le 80 &&\text{(inspection, hours)}\\
x_1 &\ge 120 &&\text{(contract, units)}\\
x_1,\, x_2,\, x_3 &\ge 0
\end{aligned}
$$

**The general form.** With a set of products $P$ and a set of resources $R$, let $c_j$ be the margin on product $j$, $a_{rj}$ the amount of resource $r$ consumed per unit of product $j$, and $b_r$ the amount of resource $r$ available:

$$\max \sum_{j \in P} c_j x_j \qquad \text{subject to} \qquad \sum_{j \in P} a_{rj} x_j \le b_r \;\; \text{for all } r \in R, \qquad x_j \ge 0 \;\; \text{for all } j \in P$$

Three products and three resources, or three hundred and thirty: the formulation does not change. That is what the notation bought.

**The answer** (computed; margins in dollars per week):

| | Brackets | Housings | Frames | Total margin |
|---|---|---|---|---|
| Optimal plan | **200** | **150** | **60** | **\$15,700** |

**Margin per unit is the wrong ranking.** The optimal plan is not "make the highest-margin product." Drive frames earn \$90 each, four and a half times a bracket, and the model makes only 60 of them. A frame consumes 0.5 inspection hours and a bracket 0.1, so per *inspection hour*, the scarcest resource in the shop, a frame returns \$180 and a bracket \$200. No amount of experience makes the correct ranking obvious when three resources compete at once, which is the argument for the method.

---

### 5.2  Model 2 — Blending: What Proportions Meet the Spec at Least Cost?

**The situation.** Prairie Alloy Works pours a 1,000-pound batch of bearing bronze. It can charge the furnace from four inputs: two grades of purchased scrap, and pure copper and pure tin ingot to trim the chemistry. The finished batch must analyze between 86% and 89% copper and at least 9% tin. Scrap is cheap and variable; ingot is expensive and exact. The metallurgist wants the cheapest charge that passes the spec.

| Input | Cost (\$/lb) | Copper | Tin | Available (lb) |
|---|---|---|---|---|
| Copper scrap | 2.90 | 92% | 5% | 600 |
| Bronze scrap | 2.40 | 84% | 10% | 700 |
| Pure copper | 4.10 | 100% | 0% | unlimited |
| Pure tin | 9.50 | 0% | 100% | unlimited |

**Decisions.** $x_j$ = pounds of input $j$ charged into this batch, for $j \in \{\text{Cu scrap}, \text{bronze scrap}, \text{pure Cu}, \text{pure Sn}\}$.

**Objective.** Total charge cost, in dollars:

$$\min\; 2.90x_1 + 2.40x_2 + 4.10x_3 + 9.50x_4$$

**Constraints.** Blending problems always carry a **batch-size** constraint, and it is an equality, since the batch is 1,000 pounds rather than "at most" 1,000:

$$x_1 + x_2 + x_3 + x_4 = 1000 \qquad \text{(pounds)}$$

Then the **composition** constraints. Copper content in pounds is $0.92x_1 + 0.84x_2 + 1.00x_3$, and 86% of a 1,000-pound batch is 860 pounds:

$$
\begin{aligned}
0.92x_1 + 0.84x_2 + 1.00x_3 &\ge 860 &&\text{(copper at least 86\%, lb)}\\
0.92x_1 + 0.84x_2 + 1.00x_3 &\le 890 &&\text{(copper at most 89\%, lb)}\\
0.05x_1 + 0.10x_2 + 1.00x_4 &\ge 90 &&\text{(tin at least 9\%, lb)}\\
x_1 \le 600, \quad x_2 &\le 700 &&\text{(scrap availability, lb)}\\
x_1,\, x_2,\, x_3,\, x_4 &\ge 0
\end{aligned}
$$

**Ratios must be cleared.** A specification is naturally a *ratio*. "Copper is at least 86% of the batch" is

$$\frac{0.92x_1 + 0.84x_2 + 1.00x_3}{x_1+x_2+x_3+x_4} \ge 0.86$$

and a ratio of variables is **not linear**. Multiplying both sides by the denominator, which is positive, makes it linear:

$$0.92x_1 + 0.84x_2 + 1.00x_3 \ge 0.86\,(x_1+x_2+x_3+x_4)$$

Here the batch size is fixed at 1,000, so the right side is simply 860 and the step is invisible. When the batch size is itself a decision, meaning the pour quantity is unknown, the denominator must be cleared and every term moved to the left. **Write the ratio first, then clear it.** Formulations that go straight to the linear form are where the sign errors live, and AI-drafted blending models fail here more often than anywhere else: the prose states the ratio correctly and the constraint then compares a pound count to a percentage.

**The answer** (computed; pounds to one decimal):

| Copper scrap | Bronze scrap | Pure copper | Pure tin | Total cost |
|---|---|---|---|---|
| **320.0 lb** | **673.3 lb** | **0.0 lb** | **6.7 lb** | **\$2,607.33** |

---

### 5.3  Model 3 — Covering: How Many People, Starting When?

**The situation.** A distribution center's inbound dock runs around the clock. Staffing requirements vary sharply by time of day, and dock associates work eight-hour shifts, two consecutive four-hour blocks, starting at one of six times. Because the day wraps around, the crew starting at 2:00 a.m. covers the 2:00–6:00 a.m. block and the 6:00–10:00 a.m. block. Night shifts carry a pay differential. The operations manager wants the cheapest weekly staffing plan that never leaves the dock short.

| Block | Hours | Associates required | Weekly cost of an associate starting here |
|---|---|---|---|
| 1 | 6 a.m. – 10 a.m. | 8 | \$160 |
| 2 | 10 a.m. – 2 p.m. | 12 | \$160 |
| 3 | 2 p.m. – 6 p.m. | 15 | \$170 |
| 4 | 6 p.m. – 10 p.m. | 10 | \$185 |
| 5 | 10 p.m. – 2 a.m. | 6 | \$200 |
| 6 | 2 a.m. – 6 a.m. | 4 | \$200 |

**Decisions.** This is the step most often gotten wrong. The natural choice of variable is "how many people are on the dock during block $j$," which is a consequence rather than a choice: the manager does not schedule presence, she schedules **shift starts**, and presence follows. So:

> $s_k$ = number of associates whose shift **starts** at block $k$, for $k = 1, \dots, 6$

**Objective.** Weekly labor cost, in dollars:

$$\min \sum_{k=1}^{6} w_k s_k \qquad \text{where } w = (160, 160, 170, 185, 200, 200)$$

**Constraints.** Block $j$ is staffed by the crew that started at block $j$ and the crew that started at block $j-1$ and is still there. The requirement is a floor, so the sense is $\ge$:

$$s_{j-1} + s_j \ge r_j \qquad \text{for } j = 1, \dots, 6, \text{ with } s_0 \equiv s_6$$

That last clause makes it a cycle: block 1 is covered by the crews starting at blocks 6 and 1. Written out, the first constraint is $s_6 + s_1 \ge 8$.

**The signature of this family** is the overlap. In an allocation model each constraint owns a distinct resource. In a covering model the same decision appears in several constraints, because one hire covers more than one time period, which is why the answer is not obvious. Hiring for the 2 p.m. peak also staffs the 6 p.m. block, so the peak requirement and the evening requirement are not two separate hiring decisions.

**The answer** (computed):

| Shift start | Blk 1 (6a) | Blk 2 (10a) | Blk 3 (2p) | Blk 4 (6p) | Blk 5 (10p) | Blk 6 (2a) | Total |
|---|---|---|---|---|---|---|---|
| Associates | **8** | **7** | **8** | **2** | **4** | **0** | **29** |

Weekly cost **\$4,930**. Five of the six blocks are covered exactly; block 2 is staffed 15 against a requirement of 12, three more than needed. That overcoverage is unavoidable rather than an oversight, because the eight associates needed at 6 a.m. are still on the clock at 10 a.m. Nobody starts a shift at 2 a.m. at all, and the four people required there are supplied by the 10 p.m. crew.

**Divisibility, and the honest caveat.** Here the answer came out whole, which is luck. Change the requirements and the same model could report 22.33 associates, and a third of a person cannot be hired. Rounding each number up is always *feasible* for a covering model, since more people never uncovers a block, but it is frequently *not optimal*, sometimes by several hires.

---

### 5.4  Model 4 — Multi-Period Planning: How Much, and When?

**The situation.** A plant builds one product against a seasonal demand forecast for the next four months. Regular-time capacity is 600 units a month at \$20 a unit; overtime adds up to 200 more at \$28. Anything produced early and not shipped sits in inventory at \$3 per unit per month. There are 100 units on hand today, and the plant has agreed to finish the four months with at least 50 units in stock. Demand is 400, 700, 900, and 500 units.

| | Month 1 | Month 2 | Month 3 | Month 4 |
|---|---|---|---|---|
| Demand (units) | 400 | 700 | 900 | 500 |
| Regular capacity | 600 | 600 | 600 | 600 |
| Overtime capacity | 200 | 200 | 200 | 200 |

Month 3 demands 900 against a regular capacity of 600. The plant can cover the gap with overtime in month 3, or by building ahead in months 1 and 2 and carrying the units. Overtime costs \$8 a unit extra; carrying costs \$3 a unit per month. That trade-off is the problem, and it cannot be settled by looking at one month at a time.

**Decisions.** Three variables per period, indexed by $t \in T = \{1,2,3,4\}$:

> $R_t$ = units produced on regular time in month $t$
> $O_t$ = units produced on overtime in month $t$
> $I_t$ = units in inventory at the **end** of month $t$

$I_t$ is the new element. It is a decision variable even though nobody sets it directly, since inventory is whatever production and demand leave behind. Declaring it a variable is what links one month to the next.

**Objective.** Total cost over the horizon, in dollars:

$$\min \sum_{t \in T} \bigl( 20 R_t + 28 O_t + 3 I_t \bigr)$$

**Constraints.** The **inventory balance** equation is the signature of this family, and it reads as a sentence: *what you had, plus what you made, minus what you shipped, is what you have left.*

$$I_{t-1} + R_t + O_t - D_t = I_t \qquad \text{for all } t \in T$$

with $I_0 = 100$ given. It is an **equality**, and the two inequalities fail in different ways. Written $I_{t-1} + R_t + O_t - D_t \le I_t$, the month may end holding more than it started with and made, so the model manufactures units from nothing. Written with $\ge$, the surplus may instead be discarded, which changes nothing here only because holding costs make surplus unattractive in the first place. The first is a silent error: the model solves, returns a number, and the plan is fiction. On the data below it returns a total cost of \$150 against a plan that produces nothing at all. Then:

$$R_t \le 600, \qquad O_t \le 200, \qquad I_4 \ge 50, \qquad R_t,\, O_t,\, I_t \ge 0 \quad \text{for all } t \in T$$

The non-negativity on $I_t$ is doing real work, since it is what forbids backorders. A business that does allow backlog needs a different model, splitting $I_t$ into a positive stock variable and a positive shortage variable, each with its own cost.

**The answer** (computed; total cost **\$51,450**):

| | Month 1 | Month 2 | Month 3 | Month 4 |
|---|---|---|---|---|
| Regular production | 600 | 600 | 600 | 550 |
| Overtime production | 0 | 0 | **100** | 0 |
| Ending inventory | 300 | 200 | 0 | 50 |

Months 1 and 2 run regular time at capacity even though demand does not require it, building 300 units of stock by the end of month 1. That stock is drawn down through month 3, which still needs 100 units of overtime, because building ahead was not enough by itself against a capped regular capacity. Month 4 throttles back to 550, exactly enough to leave the promised 50 units.

The model did not run 200 units of overtime in month 3 and skip the inventory, and it did not build a mountain of stock in month 1. It located the crossover, and the crossover depends on four numbers — the overtime premium, the holding rate, the capacity, and the demand shape — that no manager holds in mind simultaneously.

**Where this generalizes.** Add a product index and the model becomes multi-product planning: $R_{jt}$, $I_{jt}$, one balance constraint per product per month. Add a plant index and it becomes a supply-chain plan. The balance constraint is the same sentence every time. 

---

### 5.5  Model 5 — Transportation: What Moves From Where?

**The situation.** A manufacturer ships a single commodity from three plants to four distribution centers. Plant capacities and center requirements are known for the month, and the freight cost per unit depends on the lane. Total supply equals total demand. What is the cheapest shipping plan?

| Cost (\$/unit) | DC 1 | DC 2 | DC 3 | DC 4 | **Supply** |
|---|---|---|---|---|---|
| **Plant 1** | 4 | 6 | 9 | 5 | **300** |
| **Plant 2** | 7 | 3 | 5 | 8 | **500** |
| **Plant 3** | 6 | 8 | 4 | 3 | **400** |
| **Demand** | **250** | **350** | **300** | **300** | 1,200 |

**Decisions.** One quantity for every lane, which is what the second index is for. With $I$ the set of plants and $J$ the set of distribution centers:

> $x_{ij}$ = units shipped from plant $i$ to distribution center $j$ this month

Three plants times four centers is twelve variables. Indexing them $x_{11}$ through $x_{34}$ is what makes the model writable at all.

**Objective.** Total freight cost, in dollars:

$$\min \sum_{i \in I} \sum_{j \in J} c_{ij} x_{ij}$$

**Constraints.** Two families, and the free index tells you how many constraints each produces:

$$
\begin{aligned}
\sum_{j \in J} x_{ij} &\le s_i && \text{for all } i \in I \qquad \text{(3 constraints: don't ship more than a plant has)}\\
\sum_{i \in I} x_{ij} &\ge d_j && \text{for all } j \in J \qquad \text{(4 constraints: every center gets what it needs)}\\
x_{ij} &\ge 0 && \text{for all } i \in I,\, j \in J
\end{aligned}
$$

In the first, the sum is over $j$, so it adds everything *leaving plant $i$*, and the index $i$ is free, so there is one such constraint per plant. The second sums over $i$, everything *arriving at center $j$*, with one constraint per center. Reversing the two is the most common error in this family, and the check is mechanical: the summed index is the one being added across, and the free index is the one copies are made for.

**The answer** (computed; total cost **\$4,400**):

| Units shipped | DC 1 | DC 2 | DC 3 | DC 4 |
|---|---|---|---|---|
| Plant 1 | **250** | 0 | 0 | **50** |
| Plant 2 | 0 | **350** | **150** | 0 |
| Plant 3 | 0 | 0 | **150** | **250** |

Every plant ships out its full supply and every center receives exactly its requirement. Plant 2 has the cheapest lane into DC 3 at \$5, yet DC 3's requirement is split with plant 3 at \$4, because plant 3's capacity is also wanted at DC 4, where it holds the cheapest lane in the table. Cheapest-lane-first is not the optimal plan, for the same reason highest-margin-first was not in §5.1.

**Integrality comes free here.** Every shipment came out a whole number, and nothing in the formulation asked for that. Transportation models, and network models generally, have a structure that returns integer solutions automatically whenever the supplies and demands are integers.

---

## 6  Recognizing the Family

Read a new problem and ask, in order:

| Question | Family |
|---|---|
| How much of each of several things to produce or sell, competing for shared capacity? | Allocation / product mix (§5.1) |
| In what proportions to combine inputs so the result meets a content or quality spec? | Blending (§5.2) |
| How many units of a resource to schedule, where one unit satisfies several requirements at once? | Covering (§5.3) |
| How much to do in each period, when one period's decision changes what the next has available? | Multi-period planning (§5.4) |
| How much to move between pairs of places? | Transportation (§5.5) |

Real problems combine them. A multi-period transportation model with blending at each plant is one model containing all three structures, and it is written by writing each structure down in turn. Composition of this kind is the practical payoff of learning shapes rather than memorizing examples.

---

## 7  Where Formulations Go Wrong

The errors below produce a model that runs and is wrong, which is the only kind worth worrying about, since a model that fails to run announces its own failure. They specialize the Five-Minute Verification Routine.

| Error | The check |
|---|---|
| Undefined variables (§2.1) | State the thing, the period, and the unit. If you cannot, stop. |
| Mixed units inside one constraint (§2.2) | Add up the units on the left; they must match each other and the right side. |
| A ratio left as a ratio (§5.2) | A variable in a denominator is not linear. Clear it. |
| A balance written as an inequality (§5.4) | Conservation is an equality. An inequality lets the model manufacture material. |
| Summing over the wrong index (§5.5) | Name the constraint out loud: "for each plant, total shipped out is at most supply." |
| A constraint count that does not match the English list | Write the constraints in English first, then count them in the model. A dropped constraint never announces itself; it returns a better objective value than the truth. |
| Missing non-negativity | Most solvers assume it, some do not. State it. |

**Where AI helps and where it does not.** AI tools are reliable on AMPL syntax, on converting a formulation you have already written into working code, and on explaining an error message. They could be unreliable at the translation step: they may read "at least four chairs per table" as "exactly four," they may drop a constraint that appeared only in the last sentence of a paragraph, and they return a well-formatted model of a problem adjacent to the one asked. Draft with them and verify against your own English constraint list before running anything.

---

## 8  Summary — the Vocabulary of Week 2

| Term | Meaning |
|---|---|
| Linear program (LP) | Linear objective, linear constraints, continuous variables |
| Index | A label identifying which member of a list a quantity refers to |
| Index set | The collection an index runs over, e.g. $j \in P$ |
| Summation notation | $\sum_{j \in P} c_j x_j$ — "add $c_j x_j$ over every $j$ in $P$" |
| Free index | An index not summed away; it replicates the constraint, one copy per value |
| Proportionality | Doubling a decision doubles its contribution |
| Additivity | Contributions add with no interaction terms |
| Divisibility | Fractional values of a variable are meaningful |
| Certainty | Every parameter is known exactly |
| Binding constraint | Satisfied with no room left; it is what is holding the plan back |
| Batch constraint | The equality fixing total quantity in a blending model |
| Composition constraint | A content or quality specification, written after clearing the ratio |
| Inventory balance | $I_{t-1} + \text{production}_t - \text{demand}_t = I_t$ |

---

## Practice — Recognizing and Formulating

Ungraded, and worth twenty minutes before starting Homework 1. For each, name the family from §6, then define the decision variables in words. Do not solve them.

1. A regional bakery has four ovens and six product lines and wants next week's most profitable production schedule.
2. A municipal fleet manager must decide how many drivers to bring on for each of three overlapping daily shifts so that every route is covered.
3. A coatings plant must combine five resins so the finished batch has at least 40% solids and at most 0.5% volatile content, at minimum cost.
4. A hospital laundry serves eight units from two central facilities and wants to minimize delivery mileage.
5. An HVAC manufacturer faces a summer demand spike and must decide how much to build in each of the six months leading up to it.

---

---

## Sources and References

These notes were prepared with the assistance of Claude (Anthropic) and draw on the instructor's own ISYE 671 (Spring 2026) course materials, re-leveled for this course. No passage is copied from a textbook; the wording is original. The subject matter is standard operations research, and the optional reference texts treat it at the locations listed below. None is required reading.

**Where the reference texts treat this material.**

- Linear programming formulation: Hillier & Lieberman, Ch. 3; Rardin, Ch. 4; Taha, Ch. 2.
- Indexing and summation in large models: Rardin, §2.3.
- The model families of §5: allocation (Rardin, §4.1), blending (§4.2), shift scheduling and staff planning (§4.4), time-phased models (§4.5).
- Transportation models: Hillier & Lieberman, Ch. 9; Rardin, §10.6; Taha, Ch. 5.

**Specific results, methods, data and tools.**

- All companies and data are constructed for teaching.

**References.**

- Hillier, F. S., & Lieberman, G. J. (2021). *Introduction to Operations Research* (11th ed.). McGraw-Hill Education.
- Rardin, R. L. (2017). *Optimization in Operations Research* (2nd ed.). Pearson.
- Taha, H. A. (2023). *Operations Research: An Introduction* (11th ed.). Pearson.
