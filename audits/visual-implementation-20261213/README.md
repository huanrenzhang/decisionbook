# Figure and table revisions

*Decision in the Making* · 13 December 2026

[Search the 176 changes](index.html) · [Read the revised book](../../docs/index.html) · [Open the EPUB](../../docs/Decision-in-the-Making.epub) · [Original review](../visual-review-20261213/overview.html)

The revision covers the 44 figures and 132 tables selected in the review. The [change list](changes.csv) pairs each original number with its destination, including replacements that changed format. Numbers in this report refer to the revised web edition unless labeled original.

| Material | Before | Original displays still numbered | New displays | After |
|---|---:|---:|---:|---:|
| Figures | 66 | 56 | 3 | 59 |
| Tables | 180 | 122 | 12 | 134 |
| Total | 246 | 178 | 15 | 193 |

Six figures and 28 tables were marked for removal. Other standalone displays became exercises, paragraphs, combined comparisons or tools elsewhere in the book. A reader following an old link still lands at the relevant point. All 246 original identifiers remain in the web edition.

## Where the reading experience changed

- [The Preface](../../docs/index.html#fig-master-loop) invites readers to change the size of the first batch of bikes and then the timing of an apartment deposit. One discovery can change the forecast. The other can change what the reader is willing to risk.
- The [sensory illustrations](../../docs/chapters/03-limited-attention.html#fig-sensory-windows) and [neighborhood scene](../../docs/chapters/12-framing.html#fig-framing-three-windows) each gained a second view. A reader can inspect the window frames before opening the street scene.
- The subscription menu, Monty Hall and fixed payment dates now use native tables. The [opening offers](../../docs/chapters/36-distributive-negotiation.html#fig-offer-ranges) use a shared price scale. These three tables and the new range plot account for four changes of format.
- Chapter 27 keeps a three-link feedback loop. The other causes of a price increase and the limits on buying are in the case. The Fed chart retains the published spacing and identifies its uneven time scale. The earnings chart highlights the two identifiable outer ends over days 60–90. That styling has no statistical meaning.
- Appendix F holds the additional judgment safeguards. Appendix G divides all 104 indexed cases among eight linked tables. Longer comparisons stack in the narrow layout. Short numerical tables retain side-by-side columns.

## Checks and boundaries

The [web report](../../QA_REPORT.md) and [EPUB report](../../EPUB_QA_REPORT.md) passed. There are 69 sources in the same order, 3,875 working internal links in the main HTML content, and 280 practice questions across 49 sets. Every active figure and table has an in-text reference. The web edition includes the rotating hollow-face demonstration. The EPUB describes the animation in text, giving 58 figures and 134 tables.

The [layout measurements](dimensions.csv) cover the web edition at 1,300 and 390 CSS pixels and unpacked EPUB chapters at 720 and 390 pixels. At 390 pixels, all 134 tables fit their reading panes. Figures 15.1, 27.1, 27.2, 27.3 and 27.5 retain horizontal scrolling on small screens to keep detailed paths and labels legible. No other figure needed horizontal scrolling in these checks. The review used local Chromium and included inspection of the drawings, comparison tasks, photo layouts, captions, and selected tables. Individual reading apps may override styling, page breaks, or collapsible sections.

The original 325 files under the figure directory and the reference list matched their pre-edit copies byte for byte. The two generators produce 25 separate SVGs with PNG companions. The finance check compares vector paths with the retained originals. The Schelling drawing reuses the 756 original marks and the histogram reads the simulation CSV with the original bins. The reward-delay drawing shifts only the illustrative omission segment to match the expected time. The review checked the presented values against the retained material. It did not repeat the underlying research.

The EPUB checks now test the two Chapter 4 questions and their criteria for detecting errors in prose. They also check the revised wording on direct replications, decision records and responsibility for interventions. The checks for navigation, archived resources, links, media, table borders, and practice content remain in effect.

## Reproduce the checks

Run from the project root with Quarto, Python, Node, Playwright and local Chrome available. The [figure scripts](../../scripts/README.md) document how to rebuild the drawings. Use a fresh temporary directory for the extracted EPUB and browser measurements.

```sh
python3 -B scripts/build_finance_reading.py --check
python3 -B scripts/qa_figure_connectors.py
python3 -B scripts/sync_references.py
python3 -B scripts/build_practice.py
quarto render --profile html
quarto render --profile epub
python3 -B scripts/qa_quarto_book.py
python3 -B scripts/qa_epub_release.py
python3 -B scripts/qa_practice.py --rendered
python3 -B audits/reading-20261213/check_routes.py
work=$(mktemp -d)
review=audits/visual-implementation-20261213
python3 -B -m zipfile -e docs/Decision-in-the-Making.epub "$work/reader"
python3 -B scripts/qa_float_references.py --rendered --epub-dir "$work/reader/EPUB" --output "$work/floats.json"
node "$review/measure.cjs" "$work"
python3 -B "$review/build_crosswalk.py" "$work"
```
