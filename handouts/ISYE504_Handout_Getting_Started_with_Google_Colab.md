# Getting Started with Google Colab

*This handout was prepared with the assistance of Claude (Anthropic). The instructor is responsible for all content and any errors.*

---

> **Learning objective.** Open Google Colab, save your own copy of a notebook, run code,
> and write formatted text — starting from zero. No prior Python and no prior coding assumed.
>
> **AI use.** Permitted and encouraged for learning the tool — ask an AI assistant to explain
> any error message or button. You are still responsible for understanding what your notebook does.
>
> **Expected time on task.** About 25 minutes, with the example notebook open beside you.

---

## The one-paragraph version

**Python** is a language for telling a computer what to do. A **notebook** is a document that
mixes short blocks of Python (**code cells**) with blocks of formatted writing (**text cells**),
so you can run a calculation and explain it in the same place. **Google Colab** runs these
notebooks in your web browser — nothing to install, nothing to set up, and the same on a Mac, a
PC, or a locked-down work laptop. If you can open a web page and sign in with a Google account,
you can run everything in this course.

---

## 1. Open Colab and sign in

1. Go to **[colab.research.google.com](https://colab.research.google.com)**.
2. Sign in with a **Google account** (your personal Gmail is fine).
3. You'll open the course notebooks from links in the course LMS (or from this repository). Clicking a link opens the notebook
   in Colab in **read-only** mode — which is why the very first thing you do is save your own copy.
4. **To reopen a notebook you've already saved**, you don't need the original link again — go to
   **[drive.google.com](https://drive.google.com)**, find the `.ipynb` file (your saved copies land
   in a *Colab Notebooks* folder), and **double-click it**. It opens right back in Colab. If
   double-clicking ever offers a different app, choose **Open with → Google Colaboratory**.

---

## 2. Save your own copy — do this first

When you open a course notebook, you are looking at the instructor's copy and cannot save changes
to it. Make your own editable copy right away: **File → Save a copy in Drive**. Colab creates a
copy in *your* Google Drive and switches you to it. From then on, your work saves automatically.

![Saving a copy in Drive](Colab_images/save_copy.png)

*If you skip this step, your typing may seem to vanish when you reload — that just means you were
editing a read-only copy. Save a copy and try again.*

---

## 3. The notebook at a glance

Here is what you're looking at. A notebook is just a stack of **cells** running top to bottom.

![The Colab notebook interface, labeled](Colab_images/colab_overview.png)

| Where | What it does |
|---|---|
| **Menu bar** (File, Edit, …) | File → *Save a copy in Drive*; Runtime → *Run all* / *Restart* |
| **+ Code / + Text** | Add a new code cell or a new text cell |
| **▶ play button** (left of a code cell) | Runs that one cell |
| **Output area** (under a code cell) | Where results appear after you run it |

---

## 4. Colab words, in plain English

A handful of terms show up in menus and error messages. Here is all of them, plainly:

| Term | What it really means |
|---|---|
| **Notebook** (`.ipynb`) | The document itself — the stack of cells. This is the file you save and submit. |
| **Cell** | One block in the notebook. Every cell is either a *code* cell or a *text* cell. |
| **Code cell** | A block of Python you can run; results appear beneath it. |
| **Text cell** | A block of formatted writing (Markdown); it has no output. |
| **Output** | Whatever a code cell produced the last time it ran — a number, text, or a chart — shown under the cell. |
| **Runtime** *(also called the* ***session****)* | The temporary computer in Google's cloud that actually runs your code. Two names, same thing. |
| **Kernel** | The part of the runtime that runs Python and remembers your variables. You'll see it in menu items like *Restart*. |
| **Connect** | Getting a runtime assigned to your notebook. Colab does this automatically the first time you run a cell — nothing to click. |

**So what is a "runtime"?** When you run your first cell, Google hands you a temporary computer in
the cloud — the runtime. It holds your variables and does the actual calculating. Two things are
worth knowing. First, it **resets if you leave it idle** too long or close the tab for a while.
Second, when it resets it **forgets every variable** — but your notebook file and all its text are
safe in Google Drive; only the in-memory values are lost. The fix is always the same: reconnect and
**run your cells again from the top**. Nothing is broken; the computer just started fresh.

---

## 5. Running code

A **code cell** is a box with a **▶ play button** on its left. Type Python in it, then run it one
of two ways:

- Click the **▶ play button** on its left, **or**
- Press **Shift + Enter** (runs the cell and moves to the next one).

The result prints directly underneath.

![A code cell with its run button and output](Colab_images/code_cell.png)

**Three things that trip up everyone at first:**

- **Order matters.** Cells share their results downward. If a later cell uses something an earlier
  cell created, run the earlier one first. When in doubt, **Runtime → Run all** runs the whole
  notebook top to bottom.
- **A cell that's still running** shows a spinning circle instead of the play button. Let it finish.
- **If things get tangled up**, **Runtime → Restart session** gives you a clean slate; then run
  the cells again from the top. This fixes the large majority of "it stopped working" moments.

---

## 6. Writing text (like editing Markdown)

A **text cell** holds formatted writing — headings, bold, lists, even math. You use these to
label your work and write up your answers. **Double-click** a text cell to edit it; you'll see the
plain text with a few formatting marks. Press **Shift + Enter** to render it back to clean text.

![A text cell: the marks you type on the left, the formatted result on the right](Colab_images/text_cell.png)

The marks you'll actually use:

| You type | You get |
|---|---|
| `# Title` and `## Section` | A large heading and a smaller one |
| `**bold**` | **bold** |
| `*italic*` | *italic* |
| `- item` (dash, then a space) | A bullet point |
| `$100T + 30C$` | Math, rendered as $100T + 30C$ |

That last one is the same math notation used throughout the course notes. One `$` on each side
puts math inside a sentence; two `$$` puts an equation on its own line. Anything fancier, just ask
an AI assistant for "the LaTeX for ___" — it always knows.

---

## 7. Handy actions you'll use all the time

None of these are essential on day one, but you'll reach for them constantly once you get going.

**Running cells**

| Action | How |
|---|---|
| Run one cell | **▶** button, or **Shift + Enter** |
| Run a cell but stay on it | **Ctrl + Enter** |
| Run the whole notebook top to bottom | **Runtime → Run all** |
| Run everything *above* the current cell | **Runtime → Run before** |
| Stop a cell that's taking too long | **Runtime → Interrupt execution** (or click the **■** stop square where the play button was) |

**Clearing output**

| Action | How |
|---|---|
| Clear one cell's output | The **⋮** menu on that cell → *Clear output* (or right-click the output) |
| Clear *every* output in the notebook | **Edit → Clear all outputs** — do this before submitting, so the file is clean and small |

Clearing output only hides results; it does **not** forget your variables. To also forget variables, restart the runtime (below).

**Managing the runtime (session)**

| Action | How | What it does |
|---|---|---|
| Restart | **Runtime → Restart session** | Forgets all variables, keeps your code. The single most useful fix when things act up. |
| Restart and re-run everything | **Runtime → Restart session and run all** | A clean run from a blank slate in one click. |
| Shut it down completely | **Runtime → Disconnect and delete runtime** | Frees the computer; you'll reconnect automatically next time you run a cell. |

**Working with cells**

| Action | How |
|---|---|
| Add a cell | **+ Code** / **+ Text**, or hover between two cells and click |
| Delete a cell | The **trash** icon on the cell's toolbar |
| Move a cell up or down | The **↑ / ↓** icons on the cell's toolbar |
| Fold (collapse) a code cell | Click the little **triangle ▾** in the margin at the cell's top-left — hides long code out of the way |
| Fold a whole section | A heading text cell (`#`, `##`) has a **triangle ▾** beside it; click it to collapse everything under that heading. Great for long notebooks. |
| Comment out / uncomment code | Select the lines, press **Ctrl + /** (adds or removes the `#`) |
| Jump between sections | Open the **Table of contents** (the list icon in the left sidebar) and click a heading |
| See every shortcut | **Tools → Keyboard shortcuts**, or press **Ctrl + M** then **H** |

*(On a Mac, use **⌘ Cmd** wherever this says **Ctrl**.)*

---

## 8. A few Python basics you'll actually use

You do not need to *learn Python*. You need to recognize five things when you see them.

| Idea | Looks like | Means |
|---|---|---|
| **Variable** | `tables = 8` | Give the name `tables` the value `8` |
| **Arithmetic** | `+  -  *  /` | add, subtract, multiply, divide |
| **Show a result** | `print(profit)` | Display a value in the output area |
| **Comment** | `# uses all the wood` | A note for humans; Python ignores it |
| **Text vs. number** | `"chairs"` vs `8` | Anything in quotes is text; no quotes is a number |

That's genuinely enough to read and run everything in Week 1.

---

## 9. Walk through the example notebook

Open the companion file **`ISYE504_Colab_Intro.ipynb`** in Colab (open it from the course LMS or this repository, or from
your Google Drive once you've saved a copy — see Section 1), **save a copy in Drive**, and run it
top to bottom. In about five minutes it has you:

1. Run your first cell (`print("Hello, ISYE 504!")`),
2. Make variables for a carpenter's `tables` and `chairs`,
3. Compute profit as $100T + 30C$ and check that the plan fits in 200 board-feet of wood,
4. Change a number, re-run, and watch the answer change,
5. Double-click a text cell to see how the formatting works.

It uses the same product-mix example that runs through the first weeks of the course, so the
numbers will already look familiar when they come back.

---

## 10. When something goes wrong

Almost every early problem is one of these three:

| What you see | What it means | Fix |
|---|---|---|
| Your edits don't stick after reload | You're in a read-only copy | **File → Save a copy in Drive**, then work in that copy |
| `NameError: '…' is not defined` | You ran a cell before the one that creates that name | Run the earlier cell first, or **Runtime → Run all** |
| A cell hangs, or results look wrong | The session got into a tangled state | **Runtime → Restart session**, then run from the top |
| "Your runtime was disconnected" / variables suddenly gone | The runtime reset after being idle (see Section 4) | Reconnect and **Runtime → Run all** to rebuild everything |

Anything else: copy the red error message, paste it to an AI assistant with "what does this mean
and how do I fix it," and — if it's still stuck — email the instructor with a link to your notebook.

---

## Quick reference

| Action | How |
|---|---|
| Run one cell | **Shift + Enter**, or the **▶** button |
| Run the whole notebook | **Runtime → Run all** |
| Stop a running cell | **Runtime → Interrupt execution**, or the **■** stop square |
| Start fresh (forget variables) | **Runtime → Restart session** |
| Clear one cell's output | The cell's **⋮** menu → *Clear output* |
| Clear all outputs | **Edit → Clear all outputs** |
| Add a cell | **+ Code** or **+ Text** |
| Delete a cell | The **trash** icon on the cell |
| Fold a cell or section | The **triangle ▾** in the cell's margin, or beside a heading |
| Edit a text cell | **Double-click** it |
| Comment out lines | Select them, **Ctrl + /** |
| All keyboard shortcuts | **Ctrl + M**, then **H** |
| Save your own copy | **File → Save a copy in Drive** |

---

*ISYE 504, Fall 2026 · Northern Illinois University · Dr. Ziteng Wang*

---

## Sources

Google Colaboratory (Colab), Google Drive and Chrome are products of Google LLC. The screenshots in `Colab_images/` show the Colab interface and are included for instructional purposes; the interface may have changed since Fall 2026.
