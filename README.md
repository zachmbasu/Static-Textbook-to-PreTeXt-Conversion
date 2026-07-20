# GM12 — interactive PreTeXt conversion (Chapters 1 and 2)

> **Status.** Chapters 1 and 2 are both **complete**: every section (1A–1F,
> 2A–2I), every worked example, every "Now try this", every exercise and both
> chapter Reviews are converted. The print edition's Chapter 2 ends at section
> 2I — there is no 2J–2L. Total: **256 STACK questions**, **33 JSXGraph figure
> files** (4 of them draggable explorers), 81 HTML pages, clean build.
> A structured review pass is documented in [REVIEW.md](REVIEW.md).



An experimental conversion of Chapter 1, *Review of percentages and ratios*
(pages 1–33) of **General Mathematics VCE Units 1 & 2**, Cambridge Senior
Mathematics VCE, 2nd edition (Jones, Lipson, Main, Tulloch, Humberstone,
Karakoussis & Staggard; Cambridge University Press & Assessment, 2023).

> **Copyright.** The source text is in copyright. This conversion is a private
> authoring experiment and is not for distribution or publication.

## Build

```bash
pretext build web      # → output/web/
pretext view web
```

Built clean on PreTeXt CLI 2.36.0: 22 HTML pages, no errors, no warnings.

## What's in it

| | Count |
|---|---|
| Sections (1A–1F) + Review | 7 |
| Worked examples (`<example>`) | 23 |
| "Now try this" STACK questions | 22 |
| Exercise STACK questions (1A–1F) | 70 |
| Review STACK questions (7 MC + 15 short answer) | 22 |
| **Total STACK questions** | **114** |
| Interactive JSXGraph figures | 4 |

## Layout

```
project.ptx                     build targets
publication/publication.ptx     external dir + HTML options
source/
  main.ptx                      book wrapper
  ch-percentages-ratios.ptx     the chapter
  external/
    stack/*.xml                 114 Moodle-STACK questions (generated)
    figures/*.js                4 JSXGraph figures
    figures/*-preview.html      open in a browser to try each figure
stackgen.py                     XML emitter for STACK questions
qhelp.py                        shorthand for the common question shapes
q_nowtry.py  q_ex_ab.py  q_ex_cf.py  q_review.py     question specs
build_questions.py              regenerates source/external/stack/*.xml
validate_stack_xml.py           structural validator
verify.js                       headless JSXGraph verifier
```

The STACK questions are **generated from Python specs**, not hand-written XML.
To change a question, edit its spec and re-run:

```bash
python build_questions.py
python validate_stack_xml.py source/external/stack/*.xml   # all 114 pass
```

## Conversion decisions

**Exercises are one randomised question per numbered exercise, not per lettered
part.** The printed parts a–j mostly drill one skill on different numbers, which
is what STACK randomisation exists to replace; ~70 randomised questions cover the
same skill space as ~250 near-duplicates. Where parts ask genuinely *different*
things (find the discount, *then* the sale price) they are kept as separate
inputs with separate PRTs, so partial credit survives.

**Questions are randomised design-backwards.** The answer (or the objects that
determine it) is chosen first and the prompt built from it, so every variant is
as clean as the printed instance — no accidental $23.7142857 answers.

**Marking targets misconceptions, not just correctness.** Most questions carry
2–3 diagnostic PRT branches that name a specific error rather than saying
"incorrect": using the new value as the base for a percentage change, dividing by
10 when the price already includes GST, giving the discount instead of the sale
price, comparing mm directly with cm, treating equivalent ratios additively. The
printed **Hints** survive as each question's general feedback.

**Ratios use one numerical input per term.** Maxima parses `:` as assignment, so
a single `a:b` box is not viable. Separate boxes also let the marking distinguish
*equivalent but not simplified* and *right numbers, wrong order* from a genuinely
wrong ratio.

**There is no "Now try this 17".** The print edition presents Example 17 without
a follow-up task. That gap is preserved rather than silently renumbered.

## The four figures are additions, not conversions

Chapter 1 of the original contains **no graphs or charts** — its figures are
decorative photographs and two plain data tables. So the interactive figures here
visualise concepts the print edition can only state in words:

| Figure | Section | What it shows |
|---|---|---|
| `percentage-bar.js` | 1A | A percentage is a fixed *proportion*; the value it stands for changes with the whole. |
| `gst-tenths-model.js` | 1C | The GST block is one **tenth** of the pre-GST bar but one **eleventh** of the inclusive bar — the whole reason the two rules differ. |
| `ratio-divider.js` | 1E | A quantity cut into `a+b+c` *equal* parts, then grouped into shares. |
| `unitary-double-number-line.js` | 1F | "One item" as the hinge: divide down to one, multiply back up. |

All four were verified headlessly (`node verify.js <file>`) and their board ids
match their PreTeXt slate ids.

## Before using with students

1. **Import the questions into Moodle** (Question bank → Import → Moodle XML) and
   **preview several random variants of each**, looking for degeneracy. Each file
   ships `<deployedseed>` values so it also renders through the STACK API
   standalone, but those seeds are arbitrary — deploy a *reviewed* set.
2. **Run the question tests** on the Question tests & deployed versions page.
   Every question carries `<qtest>` cases for the correct answer and for each
   diagnostic branch; they should be green across the board. These were written
   by construction and validated structurally, but have **not** been executed
   against a live STACK instance — that is the one verification step still
   outstanding.
3. **Check the figures in a browser** via the `*-preview.html` files. Headless
   verification catches build errors, not visual ones.

---

# Chapter 2 — Investigating and comparing data distributions

## What is done

| | |
|---|---|
| Sections converted | **all of 2A–2I** plus the chapter Review |
| Worked examples | **28** of 28 |
| Interactive figure files | **29** (incl. 4 draggable explorers) |
| STACK questions | **142** (12 Now-try-this + 109 exercises + 21 Review) |

Chapter 2 numbering starts at "Now try this 5": the print edition's Examples 1–4
carry no follow-up task. That gap is preserved rather than renumbered.

## The figure library

Chapter 2 is chart-heavy, so `source/external/figures/statplots.js` implements the
eight display types the chapter needs, once each:

`barChart` · `histogram` · `dotPlot` · `stemPlot` · `boxPlot` ·
`parallelBoxplots` · `backToBackStem` · `normalCurve`

and `statplots-interactive.js` adds the two **draggable explorers**:

`histogramExplorer` — drag column width and starting point
`boxplotExplorer` — drag the fence multiplier and watch outliers appear/disappear

All eight are smoke-tested headlessly against real JSXGraph:

```bash
node test-statplots.js        # 10 passed, 0 failed
node verify-bins.js           # checks the explorer's bin counts numerically
```

A figure file is then a few lines of data — see
`figures/eg06-lunch-bar-chart.js`. Each builder computes its own bounding box, so
figures do not need hand-tuning. In PreTeXt the library is loaded alongside the
figure by listing both in `source`:

```xml
source="figures/statplots.js figures/eg06-lunch-bar-chart.js"
```

## Two conversion decisions worth reviewing

**Chart-drawing tasks.** Several tasks ask the student to *draw* a chart, which a
STACK input cannot accept. Rather than drop them, they are converted into the
decisions that determine the chart — what each axis measures, how tall the tallest
bar is on each scale. That is what the printed Hints for those tasks actually
coach. See `nt2-06-bar-chart-from-table`.

**Report-writing tasks.** Section 2B is entirely about writing a report, which is
not auto-markable prose. Those become a choice among candidate summaries — one
accurate, the others carrying the specific faults the printed Hints warn against
(naming the wrong modal category, omitting the group size, listing every
percentage instead of ranking them) — plus the key figure the report must quote.
This is markable and targets the same judgement, but it is *not* the same task as
writing prose. If you want genuine written responses, those questions need a
human-marked essay input instead.

## Theming

`publication/publication.ptx` sets `<css colors="blue_red"/>`. PreTeXt 2.36
exposes HTML theming only through the `css` element's fixed attributes and a set
of prebuilt themes; **arbitrary custom CSS is not supported** in this version —
`theme` is not a valid target attribute, and the `cssbuilder` script needed to
compile a custom SCSS theme is not present in this install. So the styling
approximates the print edition's warm palette rather than reproducing it. The
book's *structure* — Learning intentions, Section summary, Now try this,
Building/Developing/Testing exercise bands, Review — is preserved exactly, via
PreTeXt's semantic elements.

Reproducing Cambridge's exact page design would in any case be copying their
trade dress, which is a separate matter from the copyright note above.

## Chapter 2 review conversion notes

The printed Review has 23 multiple-choice questions, 7 short-answer and 3
written-response. MC items sharing one stimulus (the hours-worked histogram
serves Q5–8, one data set serves Q9–11, one boxplot Q15–18, the three-company
boxplots Q21–23) became one multi-part STACK question each, so the 23 MC items
ship as 11 files. The written-response items keep their machine-markable spine
(table completion, percentages, and WR3's fill-in-the-blanks summary report);
the free-prose report itself is flagged as a classroom task.

All Chapter 2 summary statistics on printed data sets are computed inside each
question by Maxima (`q2help.stats_block`) using the book's split-halves quartile
method — no transcribed answers anywhere in the marking.

Verification status: `python validate_stack_xml.py source/external/stack/*.xml`
— all 256 pass; `node test-statplots.js` — 10/10 builders; `node verify-bins.js`
— explorer bin counts check numerically; `pretext build web` — no errors, no
warnings. As with Chapter 1, the question tests have not yet been executed
against a live STACK/Maxima instance; run them after importing into Moodle.
