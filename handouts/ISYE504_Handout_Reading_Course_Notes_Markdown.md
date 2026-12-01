# Reading and Editing the Course Notes (`.md` Files)

*This handout was prepared with the assistance of Claude (Anthropic). The instructor is responsible for all content and any errors.*

---

> **Learning objective.** Open, read, and — if you want to — edit the course's Markdown (`.md`)
> files, with the mathematics rendering properly rather than showing up as raw symbols.

---

## What a `.md` file is, and why the notes come as one

Markdown is plain text with a few formatting marks in it. `# Heading`, `**bold**`, a table drawn
with `|` characters, and mathematics written between dollar signs like `$100T + 30C$`.

The advantage is that it is *just text*: it opens on any machine, weighs nothing, works on a
locked-down work laptop, and does not need Word. The catch is that if you open it in Notepad you
see the marks instead of the formatting — headings with `#` in front of them and equations as raw
symbols. Nothing is broken. You just need something that renders it.

**Two routes below. Route A takes ten minutes and is all you need. Route B is for people who
like tools.**

---

## Route A — read them in Chrome with MarkView (recommended for everyone)

We recommend this class to use the extension **MarkView**. The reason is simple — it
renders the mathematics automatically. There is no math setting to hunt for and switch on, which
was the step people used to get stuck on. Install it, allow it to read your files, and every
`.md` file in this course opens cleanly, equations and all.

### Step 1. Install MarkView

1. Open Chrome and go to the Chrome Web Store, `chromewebstore.google.com`.
2. Search for **MarkView**. The full name is *MarkView: Markdown Viewer with Mermaid Diagrams,
   Math & Export*.
3. Click **Add to Chrome**, then **Add extension**.

### Step 2. Let it read files from your computer

Chrome extensions cannot open local files until you allow it. This is the one step people skip,
and skipping it is why the file shows up as raw text.

1. Go to `chrome://extensions` (type it into the address bar), or click the puzzle-piece icon in
   Chrome's toolbar and pick the Extensions menu.
2. Find **MarkView** and click **Details**.
3. Turn on **Allow access to file URLs**. It is off by default.

### Step 3. Open a file

Download a `.md` file from the course LMS or this repository, then drag it into a Chrome window. Simple as that.

>Two tips:
> - **Ctrl+Shift+L** toggles a table of contents down the side, so you can jump between sections.
> - **Ctrl+Shift+D** switches between light and dark themes, for reading at 9 pm.

### If it still looks wrong

| What you see | Fix |
|---|---|
| Raw text with `#` marks | "Allow access to file URLs" is still off — redo Step 2 |
| Nothing renders at all | Another Markdown extension is conflicting; disable the others and retry |
| It renders but looks cramped | Toggle the theme with **Ctrl+Shift+D**, or adjust the font in MarkView's options |
| Any other issue | Ask AI or contact the instructor for help|

---

## Route B — read *and edit* them in VS Code (optional, more capable)

Worth it if you want to take notes inside the course files, or if you end up liking Markdown
enough to write your own homework in it. VS Code is free, from Microsoft, and installs on
Windows, Mac, and Linux.

1. Install **Visual Studio Code** from `code.visualstudio.com`.
2. Open a `.md` file: **File → Open File**.
3. Press **Ctrl+Shift+V** (**Cmd+Shift+V** on a Mac) for a rendered preview beside the source.
   Edit on the left, watch it render on the right.
4. Mathematics renders in the preview with no extra setup. Nothing to configure.

**One caution.** VS Code is a programmer's tool and it will offer you things you do not need —
extensions, source control, a terminal. Ignore all of it. You are using it as a text editor with
a preview pane, and that is a perfectly respectable way to use it.

For advanced ways of using VS Code for Markdown, any AI will give you very good instructions.

---

## Writing mathematics yourself

If you want your homework to render like the notes, write equations between dollar signs. Use one
`$` for math inside a sentence and two `$$` for an equation on its own line.

- Inline: `The optimum is $100T + 30C$.` renders as *The optimum is $100T + 30C$.*
- Display:

  ```
  $$\text{maximize } 100T + 30C \quad \text{subject to } 20T + 5C \le 200$$
  ```
renders as
$$\text{maximize } 100T + 30C \quad \text{subject to } 20T + 5C \le 200$$

A handful of symbols covers most of what this course needs: `\le` and `\ge` for the inequalities,
`x_1` for a subscript, `x^2` for a superscript, `\frac{a}{b}` for a fraction, and `\sum_{i=1}^{n}`
for a sum. Anything fancier, look it up — a search for "LaTeX symbol for ___" always finds it.

If you find it hard to typeset your homework, any of the following options is also acceptable:
- Plain text (`maximize 100*T + 30*C s.t.
20*T + 5*C <= 200`), 
- Microsoft Word's equation editor, or 
- a clear photo of neat handwriting.

---

*ISYE 504, Fall 2026 · Northern Illinois University · Dr. Ziteng Wang*