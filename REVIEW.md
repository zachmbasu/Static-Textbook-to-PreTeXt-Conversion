# Review report — GM12 interactive textbook (Chapters 1–2)

Reviewed as a whole-book pass covering the 256 STACK questions, the 33 JSXGraph
figure files, and the PreTeXt build. This review ran actual verification tooling
rather than reading alone; everything below is reproducible from the commands
listed.

## Verification executed

| Check | Tool | Result |
|---|---|---|
| Structural validity, all questions | `validate_stack_xml.py` | 256/256 pass |
| Reference integrity (every identifier in castext, model answers, PRTs and tests resolves; test notes exist on branches; seeds match randomisation) | `review_lint.py` (new) | 256/256 clean |
| Figure builders construct under real JSXGraph | `test-statplots.js` | 12/12 pass |
| Histogram explorer bins numerically correct | `verify-bins.js` | pass (bins 6,3,4,2,3,2,1; all 21 values binned) |
| Boxplot explorer reproduces the book's five-number summary for the Example 25 data | `verify-boxplot.js` (new) | pass (Q1 25.5, M 71, Q3 109.5, fence 235.5, one outlier 264) |
| Full book build | `pretext build web` | 0 errors, 0 warnings |
| Built-site cross-references (256 question embeds, 33 figure files, 31 slate↔board pairs) | inline script | 0 missing, 0 unmatched |

## Defects found and fixed in this review

1. **2G randomisation could produce negative physical quantities.** In
   `ex2g-08` (salaries) and `ex2g-09` (exercise hours), the random mean/SD
   ranges allowed mean − 3·SD < 0 — a salary interval reaching below zero.
   `ex2g-01` had the same flaw in abstract form. Ranges tightened so every
   bound stays positive in every variant. *(Class: randomisation degeneracy —
   exactly the kind of defect the pre-deployment variant review is for.)*
2. **Dead quartile code in `statplots-interactive.js`.** An unused
   interpolation-based quartile helper contradicted the split-halves method the
   explorer actually uses; a future editor could have "fixed" the wrong one.
   Removed; numerical check still passes.
3. **Review linter itself hardened** (multi-assignment lines, string literals) —
   its first run flagged 63 files, all false positives; after hardening, the
   true defect count from reference analysis is zero.

## Strengths (what should not be changed)

- **Answers are computed, not transcribed.** Every summary statistic in Chapter
  2's marking is derived from the data list by Maxima using the book's own
  split-halves quartile method (`q2help.stats_block`). A transcription error in
  the key is structurally impossible, and switching quartile conventions later
  is a one-function change.
- **Misconception-targeted marking.** Most questions carry named diagnostic
  branches (wrong base for percentage change, ÷10 vs ÷11 for GST, whisker
  confused with fence, additive treatment of equivalent ratios, forgetting to
  halve the 27% band in 2G). This is formative assessment doing its actual job:
  telling the student *which* error they made.
- **Randomisation is design-backwards.** Answers are chosen first, prompts
  built from them, so every variant is as clean as the printed instance.
- **The explorers teach conventions as conventions.** The histogram explorer
  shows the modal interval moving when only the starting point changes; the
  boxplot explorer's draggable fence multiplier shows "outlier" is a rule
  applied to data, not a property of it. Both make points a static page cannot.
- **Print-edition fidelity where it matters.** Numbering gaps (no "Now try
  this" 16–17, none for Examples 1–4) are preserved rather than silently
  renumbered, so the book can be used alongside the print edition.

## Issues remaining (known, deliberate, or requiring human action)

1. **Not yet executed against live Maxima.** All question tests are validated
   structurally and by reference analysis, but have not run on a STACK server.
   *Action: import to Moodle, run the bundled question tests, review ~5 random
   variants per randomised question, then deploy reviewed seeds.* This is the
   single most important outstanding step.
2. **Some 2D shape questions describe displays verbally** ("column heights
   1,4,9,7,5..." / "dots pile up at the low end") rather than showing a
   rendered histogram inside the question. Defensible — the verbal form tests
   the same recognition — but embedding a JSXGraph board *inside* STACK
   questions (STACK's JSXGraph question block) would be the premium version.
   Noted as future work rather than done now, since it changes the question
   architecture.
3. **Report-writing is not machine-marked.** The 2I/Review "write a report"
   tasks mark the numerical spine (both medians, both IQRs, comparative
   choices) and flag the prose as a classroom task. Right call for STACK, but
   teachers should know the prose step still needs them.
4. **Fixed data sets in Chapter 2 exercises.** Where the printed data set *is*
   the exercise (real heights, real prices), questions are deliberately not
   randomised; STACK will show them as single-variant. Chapter 1 and 2G remain
   fully randomised. This is a documented trade-off, not an oversight.
5. **MC option order is fixed** (correct answer position varies by question but
   not by attempt). STACK shuffles radio options only if authored with
   `shuffle`; consider enabling per-question if used summatively.

## Enhancements added in this review

- **Mean-vs-median drag explorer** (`mean-median-drag.js`), embedded in 2E's
  "Comparing the mean and the median": nine draggable data points with a live
  mean triangle and median bar. Dragging the maximum far right shows the mean
  chasing the tail while the median holds — the section's central claim, made
  kinetic.
- **Stem plots embedded in Examples 17 and 18** (previously text-only): the
  odd-n and even-n median procedures now point at a visible plot.
- Both verified headlessly and present in the built site.

## Recommended next interactive elements (not yet built)

1. **SD-as-ruler explorer (2G):** a bell curve with draggable mean/SD sliders
   and a shaded band; student predicts the percentage before revealing.
2. **STACK-internal JSXGraph** for the 2D shape questions (see issue 2).
3. **Scatterplot explorer** — belongs to Chapter 7 (bivariate data), the natural
   next chapter to convert; the `statplots.js` architecture extends directly.
4. **Cumulative "skills checklist" quiz** per chapter: one STACK question per
   checklist line, drawn at random — the checklist as a self-test rather than a
   list.

## Commands to reproduce this review

```bash
python build_questions.py                                  # regenerate 256 questions
python validate_stack_xml.py source/external/stack/*.xml   # structural: 256 pass
python review_lint.py                                      # references: 0 problems
node test-statplots.js                                     # figures: 12/12
node verify-bins.js                                        # histogram numerics
node verify-boxplot.js                                     # boxplot numerics
pretext build web                                          # 0 errors, 0 warnings
```
