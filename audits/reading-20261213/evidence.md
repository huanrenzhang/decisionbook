# Evidence, exercises and verification

[Editorial letter](README.md) · [Chapter notes](chapter-notes.md) · [Read-only check script](check_routes.py)

Reviewed 13 December 2026 against the active Quarto manuscript at Git revision `f93c62902d6b0b0d9e6866bf03020fa8d23ab85a`. Locations below use source lines at that revision. No proposed change has been applied to the book.

## Critical corrections before the next release

These affect what someone could reasonably learn from a result or an answer explanation. The corrections are local. None requires discarding the chapter’s central example.

| Passage | What the evidence supports | Recommended action |
|---|---|---|
| [Chapter 5, line 198](../../chapters/05-expectations.qmd) calls teacher expectancy effects moderate | [Jussim and Harber’s 2005 review](https://journals.sagepub.com/doi/10.1207/s15327957pspr0902_3) finds generally small self-fulfilling effects, with possible larger effects for some groups subject to stigma. Teachers may also accurately anticipate later outcomes. The review leaves effects on intelligence unsettled. | Keep the classic experiment and distinguish it from the review. Suggested replacement for the last sentence follows below. |
| [Chapter 26, lines 219–223](../../chapters/26-social-norms-and-conformity.qmd) describes the face-rubbing contrast as stronger | From the [chapter figure](../../figures/mimicry-study-redraw.svg) and [Chartrand and Bargh, Experiment 1](https://pages.ucsd.edu/~johnson/COGS260/Chartrand%26Bargh1999.pdf#page=7), the mean difference for face rubbing was 0.57 − 0.35 = 0.22 actions per minute. For foot shaking it was 0.73 − 0.45 = 0.28. The first met the conventional significance threshold and the second had a p-value of 0.06. | State the direction of both differences. Separate significance tests do not establish which response was more strongly affected. Avoid inferring a reliable difference in the other direction from the raw means either. |
| [Part III, question 9, lines 347–352](../../assessments/bank/part-3.md) explains the €8 distractor using a 10% rate | The correct answer is €72. Under [Chapter 20’s present-value convention, lines 362–366](../../chapters/20-intertemporal-decision-making.qmd), the annual factor 0.9 corresponds to a rate of 1/0.9 − 1, about 11.11%. The fraction of value lost in discounting is 0.1. | Keep the key and replace the €8 explanation with “This multiplies the expected €80 by the fraction removed, 0.1. The amount retained is 0.9 × €80 = €72.” |
| [Chapter 15, lines 262 and 368](../../chapters/15-randomness-and-overconfidence.qmd) and [references, line 3238](../../references.qmd) date the article on prediction accuracy to 2014, volume 20 | The [Mellers, Stone and colleagues article](https://pubmed.ncbi.nlm.nih.gov/25581088/) appeared in 2015, volume 21, issue 1, pages 1–14. It identifies predictors including time spent deliberating and frequency of updating. [Mellers, Ungar and colleagues](https://www.psychologicalscience.org/journals/psychological-science/0956797614524255/) published a distinct tournament article in 2014, correctly listed in [Chapter 41, line 532](../../chapters/41-decision-hygiene.qmd). | Correct the year and volume in Chapter 15, use the appropriate source for each claim and regenerate the reference list. Do not globally replace Mellers 2014. Present the full seven-part practical recommendation as the book’s synthesis unless each element has direct support. |

**Possible wording for Chapter 5**

> Teachers often have good reasons for expecting some pupils to do well. Their expectations can also affect the opportunities pupils receive. Jussim and Harber (2005) found that these self-fulfilling effects were usually small, although they could be larger for some pupils from stigmatized groups. How much they change intelligence remains uncertain.

**Possible wording for Chapter 26**

> Participants rubbed their faces more often with a partner who rubbed their face. They also shook their feet more often with a partner who shook a foot. The evidence against a zero difference was clearer for face rubbing, even though the observed difference in actions per minute was slightly larger for foot shaking.

## Major clarifications about what was measured

| Passage | What could be misunderstood | A repair that preserves the lesson |
|---|---|---|
| [Chapter 6, line 368](../../chapters/06-valuation.qmd) | The ending about adding information could be read as a validated gain in forecasting new songs. [Berns and Moore, page 4 of the paper file](https://stanford.edu/~knutson/bad/berns12.pdf#page=4) report correlations with log sales of 0.110 for liking and 0.32 for activity during listening. They also fit models to these data. | Keep the existing retrospective qualification. Ask how much error would fall on new songs if the measure were added to a forecast using ratings. The two separate significance results cannot answer that. |
| [Chapter 7, lines 78–82](../../chapters/07-rationalization.qmd) | The stated evidence for an attitude “shift” consists of post-task group means. | Say that the group receiving the smaller payment subsequently reported greater enjoyment. Retain the two interpretations. |
| [Chapter 18, lines 67–71, 85–103 and 136–138](../../chapters/18-decisions-from-experience.qmd) | An underrepresented event is said to be incapable of much influence. The chapter later explains how a single experience can stop sampling. | Separate seeing nothing from seeing one severe outcome. Keep 86% and 46% for the independent-draw illustration. Both require 15 chances to encounter that event. If only seven draws are from the risky option, the probability of missing a 5% event is about 70%. |
| [Chapter 41, lines 239–252](../../chapters/41-decision-hygiene.qmd) | The best forgone use of resources includes additional teaching-assistant time absent from the initial menu. | Either include this option from the start or identify the omission at review. That is exactly the oversight the exercise is designed to catch. |
| [Chapter 42, lines 20–24, 69–73](../../chapters/42-deciding-with-data-and-ai.qmd) | A change from roughly 80% to 15% looks like a clean measure of the model’s effect. The chapter’s own footnote gives the important qualification. | Say at first mention that locations and the remaining stock of pipes changed between periods. Use “a 2019 modification of the settlement” for historical precision. The [filed modification, pages 3–5](https://www.nrdc.org/sites/default/files/notice-modified-settlement-agreement-flint-20190212.pdf#page=3) describes the excavation lists and model. Keep the simulated comparison separate. |
| [Appendix E, lines 59–65 and 238–262](../../appendices/appendix-f-when-evidence-breaks.qmd) | Using “not reproduced” for fresh samples blurs the earlier distinction between rerunning an analysis and repeating a study. | Change the status label for new samples while retaining the limits of each protocol. In the deadline example, keep the separate account of the [journal’s retraction notice](https://journals.sagepub.com/doi/full/10.1177/09567976261488042) and the independent replication. |

## Practice questions and access to the answer

Retain the five chapter questions and ten per part, including feedback on incorrect options. The short transfer exercise can ask for more than selecting the best explanation. A reader should have a way to check *why* a proposed action follows.

| Item | Recommendation |
|---|---|
| [Part I, question 6, lines 323–325](../../assessments/bank/part-1.md) | Ask which comparison isolates **the effect of a price label** when coffee is held constant. Random labels remove physical coffee differences as an explanation. The design still leaves expectancy, attention and response to perceived demand in play, as [Chapter 5, line 266](../../chapters/05-expectations.qmd) recognizes. |
| [Chapter 15, question 1, line 284](../../assessments/bank/part-2.md) | Put independent tosses in the stem, where the model is specified. The answer already uses independence. |
| [Part II, question 10, lines 395–397](../../assessments/bank/part-2.md) | Preserve the comparison between calibration and resolution. If it becomes the worked example proposed for Chapter 15, change the quiz quantities so students still have to reason. |
| [Chapter 21, question 5, lines 235–237](../../assessments/bank/part-3.md) | Ask which comparison tests whether a near miss predicts later wins. A difference in later outcomes would still need an explanation before it could count as evidence of acquired skill. |
| [Chapter 34, question 4, lines 187–189](../../assessments/bank/part-5.md) and [Part VII, question 7, lines 211–213](../../assessments/bank/part-7.md) | Give a main-text example of the information supplied by an acquaintance and of enjoyment during an activity. The relevant extended discussions are optional. Keep the longer research treatments there. |

**A sample self-check for a transfer exercise.** In the [Part IV review](../../parts/part-4-review.qmd) the team supports migrating on Friday. A strong answer identifies what would be learned from each procedure. Asking members privately could reveal a dissenter. Asking each to disclose a fact others may lack could reveal a failed test even when everyone favors Friday. Asking everyone to acknowledge the same timetable could resolve uncertainty about who knows it. Give credit for a different procedure if it distinguishes the explanations and the reader says what to do with the result.

## Minor editorial and reference work

- [Chapter 7, lines 54 and 272](../../chapters/07-rationalization.qmd) and [Chapter 11, lines 110 and 199](../../chapters/11-anchors-halos-and-decoys.qmd) use 1977 and 1977a for two Nisbett and Wilson articles. Assign consistent a/b suffixes across the book after ordering both titles.
- [Chapter 31, line 46](../../chapters/31-storytelling.qmd) names Lisa Cron and Will Storr. Identify the works if attributing specific advice, or mark the questions as the author’s own synthesis of craft advice.
- Check whether these entries in lists of cited works belong to further reading. I did not locate corresponding author-year mentions in the respective chapter discussions. Candidates include [Thaler 2018 in Chapter 1](../../chapters/01-understanding-decision-making.qmd), [Simon 1978 in Chapter 2](../../chapters/02-structuring-a-decision.qmd), [Bruner 1991 in Chapter 31](../../chapters/31-storytelling.qmd), [Locke 1690 in Chapter 33](../../chapters/33-communication.qmd), [Rogers and Roethlisberger 1952 in Chapter 34](../../chapters/34-connection.qmd) and [Follett 1940 in Chapter 37](../../chapters/37-integrative-negotiation.qmd). Check epigraphs, notes and adapted examples before removing anything.
- Expand specialized terms at first use, including hertz and functional magnetic resonance imaging in Chapter 3 (61, 94), bargaining abbreviations in Chapter 36 (35–47) and the local average treatment effect in Appendix D (165). Give the reader the everyday meaning first.

## Scope and reproducibility

The review follows the current [web](../../_quarto-html.yml) and [electronic book](../../_quarto-epub.yml) profiles, which list the same 69 source files in the same order. The reading covered the Preface, both guides, the seven part introductions, all 42 chapters, seven reviews, seven appendices and About. The review also covered the 280 practice questions and explanations across the team. The concept index and bibliography were checked structurally and sampled for meaning. Retired chapters, legacy material and earlier drafts were excluded.

### What can be checked locally

Run these commands from the book root with the reviewed files and existing rendered edition available. The first command uses the repo’s own parsers and figure generator. It writes no figures or book files.

```sh
python3 -B audits/reading-20261213/check_routes.py
python3 -B scripts/sync_references.py --check
python3 -B scripts/build_practice.py --check
```

| Check | Result and boundary |
|---|---|
| Reading load | Counted word-like sequences including numbers in the main content of the 42 existing web chapters. Includes headings, ordinary tables, figure captions and some box labels. Excludes end practice, references, footnotes, marked mathematics, scripts and hidden accessibility text. Initially open counts omit collapsed sections. Expanded counts include their bodies. Medians in the letter are rounded to whole words. These are approximate text counts, independent of actual reading behavior. |
| Navigation | 3,836 internal page or fragment links in the main content resolved in the configured web edition. Counted 587 concept anchors. A working destination may still be too general. External links, image contents and site navigation outside the main content were outside this check. |
| References and assessments | The reference synchronization check found 1,307 unique chapter and appendix references. All 49 practice sets were current, containing 280 questions. These checks cover consistency of generated materials. They cannot establish that every source supports its claim or that every answer is unambiguous. |
| [Appendix B](../../appendices/appendix-b-evolutionary-explanations-of-value-choice-and-rationality.qmd) | Ran the existing generator in memory. Mean neighboring shares were 0.4834, 0.6377 and 0.6805. Moves by sweep were 36, 6, 2 and 0. The figure text matched the stored graphic exactly. This reproduces the declared example only. |
| [Appendix D](../../appendices/appendix-e-how-behavioral-evidence-is-built.qmd) | Recomputed the teaching simulation in Python with seed 20260830. The counts were 380 and 417 of 600 per group. The estimated difference was 6.17 percentage points, with an approximate 95% confidence interval from 0.83 to 11.50 percentage points. |
| [Appendix E](../../appendices/appendix-f-when-evidence-breaks.qmd) | Recomputed two-sided probabilities from the [stored simulation estimates and standard errors](../../figures/source/selected-literature-simulation.csv). At the 0.05 threshold, 328 of 2,000 were selected, their mean was 0.49048 and four were negative. The selection flags agreed. This checks the calculation from the stored data. |

Additional checks used [the practice checker](../../scripts/qa_practice.py) in a temporary copy and [the figure and table checker](../../scripts/qa_float_references.py) with the existing web files and extracted electronic book. The practice check passed for 49 web sets, 280 electronic book items and 49 answer sections. The local reference check for 66 figures and 183 tables reported no issues. These additional checks are independent of the three commands above.

**Limits.** External source checks were selective. I did not verify every reference, reproduce the empirical literature, audit every visual, rebuild either edition, test interactions in a browser or on a reading device, or collect reader outcomes. The proposed activities and case numbers in the editorial letter are illustrations. Their learning benefits remain to be tested.
