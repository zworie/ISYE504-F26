# ISYE 504: Operations Research Models for ISYE Applications

**Website:** https://zworie.github.io/ISYE504-F26/

Open course materials from ISYE 504 as taught in Fall 2026 by Dr. Ziteng Wang, Department of Industrial and Systems Engineering, Northern Illinois University.

ISYE 504 is an introductory graduate survey of operations research for working professionals. It covers linear, integer and network optimization in the first half and Bayesian modeling, Markov chains, Markov decision processes and queuing in the second. The emphasis is on formulation, computation in Google Colab, interpretation, and the audit of AI-generated models. No calculus is required.

## Contents

| Folder | What it holds |
|---|---|
| [`syllabus/`](syllabus/) | The Fall 2026 syllabus (public edition) |
| [`lectures/`](lectures/) | One folder per week: lecture notes, figures, lab notebooks, and slides where available |
| [`homework/`](homework/) | Ten homework sets and their starter notebooks |
| [`exam-prep/`](exam-prep/) | Prep guides for the midterm and the final |
| [`handouts/`](handouts/) | Tool guides (Colab, AMPL, reading Markdown), the Five-Minute Verification Routine, and two ungraded exercises |
| [`project/`](project/) | Course project requirements |
| [`REFERENCES.md`](REFERENCES.md) | Every textbook, paper and tool cited in the materials |

Every document is provided as Markdown (`.md`, for reading on GitHub) and as PDF (for download). Notebooks (`.ipynb`) open in Google Colab.

## Schedule

| Week | Topic | Materials | Homework |
|---|---|---|---|
| 1 | Course overview and the OR mindset | Notes, slides, optional notebook | |
| 2 | Introduction to linear optimization models | Notes | HW1 |
| 3 | Writing and solving models in AMPL | Notes, lab, Week 2 models in AMPL | HW2 |
| 4 | Sensitivity analysis | Notes, lab; optional supplement on advanced LP models | HW3 |
| 5 | Integer optimization models | Notes | HW4 |
| 6 | Solving integer models | Notes, lab | HW5 |
| 7 | Networks: transshipment and minimum-cost flow | Notes, lab | HW6 (Weeks 7–8) |
| 8 | Networks: shortest path and maximum flow | Notes, lab | |
| 9 | Midterm (Weeks 2–5) | Midterm prep guide | |
| 10 | Bayesian modeling | Notes, lab | HW7 |
| 11 | Markov chains | Notes, lab | HW8 |
| 12 | Markov decision processes | Notes, lab | HW9 |
| 13 | Queuing systems | Notes, lab, data file, case reading, slides | HW10 |
| Final | Weeks 7, 8, 10 and 11 | Final prep guide | |

## For students and self-learners

1. Start with the syllabus and the Week 1 notes.
2. Read [Getting Started with Google Colab](handouts/ISYE504_Handout_Getting_Started_with_Google_Colab.md) before the first notebook. Nothing is installed on your computer.
3. Each week, read the notes, then work the lab notebook. Open a notebook in Colab from the **Colab** links on the website, or through `https://colab.research.google.com/github/zworie/ISYE504-F26/blob/main/<path>.ipynb`.
4. The homework sets are for practice. Solutions are not published.

**AMPL license.** The optimization notebooks (Weeks 1, 3, 4, 6, 7 and several homework starters) use AMPL with the Gurobi solver. The class license used in Fall 2026 is not distributed here. Obtain your own license, for example a free AMPL Community Edition license from <https://ampl.com/ce> (academic options: <https://ampl.com/courses>), and replace `YOUR-AMPL-LICENSE-UUID` in each setup cell with its UUID. Community Edition terms, including any size limits on commercial solvers, are set by AMPL. The course models are small. Notebooks for Weeks 8, 10–13 use only standard Python libraries and need no license.

## For instructors

- The notes are written to be read on their own and to be spoken in a recorded lecture of about 90 minutes per week.
- Each lab follows the same pattern: problem statement, code, interpretation. Every model is written as an AMPL `.mod` file plus a `.dat` file.
- AI use is permitted and integrated. Assignments say where AI use is expected and how understanding is evidenced; the syllabus states the disclosure policy.
- Instructor keys, solutions, exams and practice exams are withheld to protect assessment integrity. Instructors who wish to adopt the course may contact the author.

## What this public edition omits

Homework solutions and keys, the midterm and final exams with their keys, the practice exams with their keys, license credentials, student information, the project case bank, and all copyrighted textbook material. Course logistics (Blackboard, deadlines, dates) are kept as an archive of how the course ran.

## AI assistance

These materials were prepared by the instructor with the assistance of Claude (Anthropic). Each document carries a disclosure statement. The instructor is responsible for all content and any errors.

## Sources and citation

The optional reference texts are Hillier & Lieberman, *Introduction to Operations Research* (11th ed.); Rardin, *Optimization in Operations Research* (2nd ed.); and Taha, *Operations Research: An Introduction* (11th ed.). No textbook content is reproduced. Each lecture note ends with a Sources and References section; the full list is in [REFERENCES.md](REFERENCES.md).

To cite these materials: Wang, Z. (2026). *ISYE 504: Operations Research Models for ISYE Applications, Fall 2026 course materials.* Northern Illinois University.

## License

Course content (text, figures, PDFs) is licensed under [Creative Commons Attribution-NonCommercial-ShareAlike 4.0](LICENSE-CONTENT.md). Code in the notebooks is licensed under the [MIT License](LICENSE). The Northern Illinois University name and logo are trademarks of Northern Illinois University and are not covered by either license. AMPL, Gurobi and Google Colab are products of their respective owners.

## Contact

Dr. Ziteng Wang · zwang3@niu.edu · Northern Illinois University

## Updating the website (maintainer notes)

The site is plain HTML generated from the Markdown files and served by GitHub Pages
(Settings → Pages → Deploy from a branch → `main` / root).

```bash
pip install pypandoc_binary pyyaml   # once; provides pandoc and a YAML reader
python3 tools/build.py                # regenerates index.html and every *.html page
```

- Everything specific to this course (title, home-page text, weeks, homework, resources) is in
  `course.yml`. To add material, put the file in the right folder and add an entry there.
- `tools/build.py` and `assets/` are the shared site engine from
  [zworie/course-site-template](https://github.com/zworie/course-site-template); avoid course-specific edits there.
- Keep `YOUR-AMPL-LICENSE-UUID` in every notebook; never commit a real license UUID.
- `.gitignore` and `tools/build.py` both block files whose names look like solutions, keys or exams.

