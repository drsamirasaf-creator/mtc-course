# MTC Course Site

Course companion for *Mathematical Theory of Capital* — a Quarto site published to GitHub Pages.
One page per chapter, plus foundations/labs/schedule/syllabus/slides, carrying per-chapter
companion artifacts (notebook + workbook + slide deck), all driven by seeded engines that
reproduce the book's exact numbers.

## Live status
- **Parts I & II (Chapters 1–7): fully live** — pages, notebooks, workbooks, slides, validation.
- Parts III–V (Chapters 8–16): graceful placeholders; activated Part-by-Part.

## Build & publish
```bash
quarto render
quarto publish gh-pages
```

## Structure
- `_quarto.yml` — site config, navbar, sidebar (Parts I–V)
- `index.qmd`, `labs.qmd`, `schedule.qmd`, `syllabus.qmd`, `slides.qmd`
- `chapters/chNN.qmd` — one page per chapter
- `downloads/` — notebooks (.py) + workbooks (.xlsx) + shared `engine_lib/`
- `slides/chNN.qmd` — reveal.js decks
- `theme.scss`, `styles.css` — sibling-book identity (ink navy / parchment / brass / slate)

The webapp URL is a placeholder (`https://PLACEHOLDER`) until the Lovable app domain exists;
swap it with `sed` then re-render (see DEPLOY.md).
