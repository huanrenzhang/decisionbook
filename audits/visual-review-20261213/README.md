# A smaller set of visuals that readers can use

*Decision in the Making* · Review of the revised manuscript · 13 December 2026

[Open the illustrated review](index.html) · [Try the proposed layouts](index.html#try) · [Search all 246 items](index.html#all) · [Download the full inventory](inventory.csv)

**My first edit would be to take the diagram out of the Preface.** At lunch a friend says the first batch of bikes sold out. A reader can ask how many bikes were in that batch, or wonder how much money a move will leave available. Those questions lead to different inquiries. The seven boxes interrupt the story to announce the order of steps that the caption then says can occur out of order. Let the reader discover the difference. Table 1.3 and the dated note in Chapter 1 give the questions a second life.

I would keep one conspicuous feedback loop, the one in [Chapter 27](index.html#feedback). A rise in price can make an asset less attractive to a buyer who still expects to resell it for €40. For the same person expecting €55, the conclusion can change. Let the reader vary that expectation and see which link breaks. It earns a return arrow because the price the buyer responds to can itself be changed by the response.

## Decisions for the current edition

| Material | Keep | Tighten | Recast | Merge | Move | Drop | Total |
|---|---:|---:|---:|---:|---:|---:|---:|
| Figures | 22 | 22 | 16 | 0 | 0 | 6 | 66 |
| Tables | 48 | 47 | 41 | 13 | 3 | 28 | 180 |

The counts give each current display one primary recommendation. Recasting can produce an exercise, a different visual or live text. Some mergers absorb a list into a table. The eventual number of displays will depend on those choices. No target reduction was imposed.

### The six figures I would remove

| Web figure | What carries the explanation afterward |
|---|---|
| [Preface, Figure 1](index.html#review-fig-master-loop) | The two lunch questions and the dated note. Leave the existing fragment at the replacement passage. Rewrite the map references in the reading guide, the two in Chapter 1 and the closing return in Chapter 42. |
| [4.8, predictive processing](index.html#review-fig-predictive-processing-decision) | Ask whether switching on the light or avoiding the dark corner gives better evidence about the chair. Keep estimated reliability and the visual–tactile evidence. This is Figure 4.7 in the EPUB. |
| [12.2, egg menu](index.html#review-fig-assumed-choice-eggs) | Ask “Do you want an egg?” and “Would you like one egg or two?” Have the reader restore the missing refusal, then repair the delivery question. |
| [19.1, investment horizon](index.html#review-fig-mental-accounting-evidence-redraw) | Keep the group sizes, hypothetical allocation and two medians in the existing evidence paragraph. Ask for the direction before revealing them. |
| [27.5, trading rules](index.html#review-fig-bubble-trader-strategies-redraw) | The adjacent paragraph gives all four shares. Preserve the number of classifications, session count, consistency criterion and treatment of ties. |
| [39.1, planning prompt](index.html#review-fig-vaccination-plans) | Keep the two rates and denominators, the raw four-point difference and the adjusted 4.2-point estimate with its interval. The distinction between estimates is the useful part of this comparison. |

### Which diagrams to change

Eight current SVGs contain end markers. They include two axes in the elaboration plot and time steps in a simulation. The first two cuts above concern explanatory diagrams. I would give the other six different treatments.

- **7.1** shows the covert switch with a double arrow between portraits that remain in their original positions. Pair the face chosen with the face returned. Keep the experimental deception explicit.
- **14.2** labels three doors but diagrams only one host. Use the same six equally weighted cases twice. Four switch wins survive among six goat reveals for the informed host. Two survive among four for the random host. The changed denominator explains the changed inference.
- **27.4** needs just one loop. Keep the benchmark, the possible role of credit and the reasons a rise can stall in the accompanying case. The prototype lets a reader change the resale forecast.
- **30.1** should earn its space as an exercise. Place two colleagues on continuous axes. Ask what the presenter could change for an interested employee short of time and for a capable employee who sees little reason to care. Avoid a second list of four profiles.
- **B.1** needs the grids. The numbered snapshots already indicate order. Stack them on phones and omit the arrows. Keep the seed and the vacancy rule.
- **D.1** should become two clinic designs that can come apart. One randomizes treatment among volunteers. The other samples patients at random and lets staff choose treatment. Preserve the distinction between an excluded person and a control patient, including the later references in the spillover example and exercise.

### Where tables cost the most

1. **Repeated decisions.** Keep Table 7.3 as the process–outcome matrix. In 18.2, replace the matrix with a supplier whose reliability has never been tested by the relevant disruption. In 41.4, ask whether slow sales justify abandoning the rule about protecting promised deliveries.
2. **Communication.** Chapter 34 has ten tables. Protect the examples of words the reader can try in 34.4 and the observer prompts in 34.10. Replace the ladder and self-check in 34.2 and 34.5 with one wrong paraphrase and a correction. The reader should hear the repair.
3. **Negotiation.** Turn 36.5 into five offers on a common price axis. Combine the two six-field records in 38.1 and 38.2 around one supplier promise. Keep 37.3 and Figure 37.1 together. The table shows the trade. The plot asks which package clears both outside options.
4. **Methods and reference.** In D.4, outcomes are observed for more patients than received the assigned reminder. Keep both denominators. A funnel would wrongly imply that every observed patient had received the message. Give the 21 long rows of E.4 and E.5 dated entries. Split G.2’s 104 cases by part, preserving links, evidence types and the question each case answers.

## Corrections and production priorities

**Before polishing, check Figure 27.1.** The current [SVG](../../figures/finance-fed-announcement.svg) places 09:30, 14:00 and 16:00 at horizontal coordinates 90.648, 407.22941 and 571.608. The middle tick sits 65.82% along the span. On a linear clock it would sit at 270/390, or 69.23%. The [generator](../../scripts/build_finance_news_figures.py#L48) uses normalized paths from the [stored slide](../ch27-finance-lecture-20260921/slide11.xml) and attaches the event to the second path. The discrepancy concerns spacing. It gives no reason to change the announcement time. Retain the path and label the positions “Open,” “Fed announcement, 14:00 ET,” and “Close,” with a note that horizontal distances follow the source illustration. A quantitative time axis would require verified timestamps. Moving only the marker would detach it from the jump.

**Then address three smaller ambiguities.** In Figure 18.1, replace the unexplained 11–19 band with marks at seven and fifteen opportunities to see the risky event. Table 19.1 highlights only one of two equal 32s in the dinner row. Explain what the bold type encodes or remove it. In Figure 21.2 the [schematic generator](../../scripts/build_dopamine_figures.py#L39) puts the due time at 3.6 in D and 4 in A–C. Align the expected time and its dip across panels while retaining the delayed reward and response in D. These coordinates are illustrative.

**Fix the tasks before the other wide displays.** At 390 CSS pixels the initial views of Figures 8.1 and 26.1 omit most of the items required to do the exercise. The [prototypes](index.html#try) show the observed panes and alternative layouts. Of 180 tables, 86 have more than two pixels of sideways movement within a pane, 52 have more than 24 and 25 have more than 100. At the same width, 103 tables are at least 900 pixels tall with optional sections open. Table F.4 is 3,856 pixels tall. Put its three targets and results first and preserve the rest as an optional journal. Avoid solving width problems by shrinking all text.

**When implementing cuts**, keep raw assets, source data, code and earlier versions. Leave existing fragment IDs at the replacement text and remove obsolete numbered references. Update neighboring prompts, alternative text and captions together. For changed plots, revise the generator and regenerate any raster companion. Recheck both book profiles, cross-references, activity order and the actual screens. The [project guide](../../QUARTO_EDITING_GUIDE.md) describes the production conventions.

## Scope and reproducibility

This is a review and a set of prototypes. The book, generated editions and raw materials were left intact. The inventory reflects the local revised manuscript, including the changes recorded in the [December implementation report](../reading-20261213/implementation.md). The last committed version alone would give a different inventory.

I used the configured pages and their actual captions, excluding covers, the author portrait, unused assets and legacy anchors. All 66 web figures were inspected at rendered desktop size and in contact sheets. The table review used their contents, neighboring text and related displays. Chrome measured every numbered object in the web edition at 1,300 and 390 pixels and in extracted EPUB chapters at 720 and 390. The 65 shared static images matched their source files byte for byte. EPUB links out to the Chapter 4 animation. Narrow views were inspected selectively. These are browser results. I did not test a physical reading device, run a reader study or independently check every empirical source.

The [CSV](inventory.csv) records the current number, stable ID, source location, recommendation, measured sizes and scroll amounts. PASS describes the structural screen. BLOCKED highlights the three priority issues above in 8.1, 26.1 and 27.1. It is an editorial flag for the review. The book’s build checks passed. The optional SVG type-size estimate scales rendered text by the image’s fitted dimensions. It excludes raster labels and cannot say which labels are essential. The 24-pixel filter is a review aid. The 55 SVGs passed the connector screen and had no duplicate IDs within a file or detected text outside the rendered canvas. Each has a PNG companion. Companion image fidelity was outside this review.

To refresh the inventory against this edition, start in the project root with Python 3, Node, Playwright and a local Chrome or Chromium available. Set `CHROME_PATH` if needed. The review scripts write only to the temporary directory and the review folder. The build script checks the exact set of IDs and requires fresh editorial judgments when those change.

```sh
work=$(mktemp -d)
review=audits/visual-review-20261213
python3 -B -m zipfile -e docs/Decision-in-the-Making.epub "$work/reader"
python3 -B scripts/qa_figure_connectors.py
python3 -B scripts/qa_float_references.py --rendered --epub-dir "$work/reader/EPUB" --output "$work/floats.json"
node "$review/measure.cjs" "$work"
python3 -B "$review/build_review.py" "$work"
```
