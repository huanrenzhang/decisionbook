# Build and quality-assurance scripts

The checked-in QMD files are the canonical book source. The prebuilt `docs/` directory is the student-facing HTML release.

## Chapter openings

Each chapter starts with its H1/sidebar title, one italic subtitle, an epigraph, and an opening scene without a section heading. The Core Idea and Learning goals follow the scene. When shortening a title, retain its explanatory phrase as the subtitle and remove any older tagline that would create a second subtitle. Keep legacy anchors when removing a heading. Numbered stages of the main discussion begin after the Learning goals.

## Release checks

First synchronize the master bibliography and render both release formats:

```bash
python3 scripts/sync_references.py
quarto render --profile html
quarto render --profile epub
```

The profiles use separate output directories. `sync_epub_release.py` is called
after either render, nests numbered chapters under their Part titles in the
staged EPUB navigation, and copies the EPUB into `docs/`. Running the two
commands in either order therefore preserves both release formats.

Then run the canonical source-and-output audit:

```bash
python3 scripts/qa_quarto_book.py
python3 scripts/qa_epub_release.py
```

The commands rewrite the HTML/source/citation QA artifacts and `EPUB_QA_REPORT.md`. They check the 42-chapter order, recurring chapter architecture, source/render parity, references, author–year correspondence, links, alternative text, SVG metadata, PNG fallbacks, duplicate IDs, connectors in every reader-facing SVG, EPUB ZIP/package integrity, Part and interlude titles, chapter numbering, appendices, compilation date, and required illustrations. Publish only when both reports say **PASS**.

After the three Lecture Notes source audits have been reconciled into
`audits/lecture-notes-coverage.csv`, regenerate the exact-path editorial
disposition ledger with:

```bash
python3 scripts/build_lecture_notes_integration_report.py
```

This writes `audits/lecture-notes-final-integration.csv` and its concise Markdown
summary. It records incorporation, duplicate/derivative handling, non-content,
and rights/provenance exclusions without altering the source folder.

After changing an SVG, regenerate its high-resolution PNG companion from the final vector source:

```bash
NODE_PATH=/path/to/node_modules node scripts/render_svg_png_fallbacks.cjs figures/example.svg
```

`build_reading_figures.py` regenerates the compact conceptual diagrams it owns. Chapter 1’s `decision-loop.svg` and `decision-making-according-to-behavioral-evidence.svg` are preserved illustrations and are not regenerated here. Figure 2.1 (`option-information-portrait.svg`) is maintained by this generator. Its SVGs carry `data-layout="compact"` and are excluded from the text-normalizer’s default sweep. Add `.phone-fit` to a QMD figure only after checking its labels and connectors at a 390-pixel viewport. Other wide diagrams keep a contained scroll pane; changing that class alone does not make a dense drawing readable.

Use `python3 -B scripts/build_column_figures.py` for the December reading-column figures and `python3 -B scripts/build_finance_reading.py` for both finance derivatives. These write separate SVGs. Keep the underlying illustrations, simulation CSV and digitized paths in place. Regenerate the PNGs from the book root with the renderer above, passing `figures/*-reading.svg figures/offer-ranges.svg`. The finance generator accepts `--check` for a read-only comparison. The release checks and layout review are documented in [the implementation report](../audits/visual-implementation-20261213/README.md).

The renderer requires Playwright and a local Chrome or Chromium executable. It uses the SVG's declared canvas and an opaque light background so the fallback does not acquire extra whitespace or disappear in dark readers.

For a labeled visual-review set covering every configured book figure, use the bundled artifact Python runtime (or any Python with Pillow):

```bash
python3 scripts/render_figure_contact_sheets.py
```

## Lecture-slide image coverage

Generate the occurrence-level raw inventory directly from the eight editable PowerPoint packages:

```bash
python3 scripts/audit_pptx_images.py "/path/to/Slides 2026" --out-dir audits/slide-images-raw
```

The inventory includes hidden slides, embedded or linked images, native chart/diagram objects, media hashes, duplicate groups, object metadata, dimensions, and crop data. It is deliberately rights-neutral. After editorial review, `audits/slide-images-reviewed.csv` gives each occurrence a pedagogical role, provenance assessment, rights status, treatment, destination, and completion state.

When editorial review is split into several ledgers, merge them deterministically in raw-inventory order before validation:

```bash
python3 scripts/merge_slide_image_ledgers.py /path/to/ledger-1.csv /path/to/ledger-2.csv
```

Validate exact occurrence coverage and rights/treatment consistency with:

```bash
python3 scripts/qa_slide_image_coverage.py
```

The older `qa_repository.py` audits the earlier hand-built static release and is retained only for historical reproducibility.

The optional browser-interaction audit checks search, dark mode, responsive navigation, figures, tables, chapter navigation, the references page, the complete-book page, and the EPUB:

```bash
pip install playwright beautifulsoup4
playwright install chromium
python scripts/browser_qa.py
```

It rewrites `browser-qa.json` and stores screenshots under `qa-screenshots/`.

## Source-conversion provenance

`base_docx_conversion.py` and `source_conversion_pipeline.py` preserve the original DOCX-to-Markdown extraction logic. They require the original source files at the paths named inside the scripts and reproduce an earlier conversion layer, not every subsequent editorial revision in this release. The finished Markdown chapters, part pages, appendices, figures, citation audit, and prebuilt HTML are therefore the authoritative release assets.
