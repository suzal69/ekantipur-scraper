# eKantipur Entertainment & Cartoon Scraper

A Playwright-based scraper that extracts structured data from [ekantipur.com](https://ekantipur.com), a Nepali news site. Built as part of a technical assessment for a Data Engineering Intern role.

## What it does

- Extracts the top 5 articles from the Entertainment (मनोरञ्जन) section — title, image URL, category, and author
- Extracts the most recent "Cartoon of the Day" from ekantipur.com/cartoon — title, image URL, and cartoonist name
- Outputs everything as clean, valid JSON with correct Devanagari (Nepali script) encoding

## Tech stack

- Python 3.11+
- [Playwright](https://playwright.dev/python/) (sync API, Chromium)
- [uv](https://docs.astral.sh/uv/) for dependency management

## Setup

```bash
uv init
uv add playwright
uv run playwright install chromium
```

## Usage

```bash
uv run python scraper.py
```

This generates `output.json` in the project root.

## Output format

```json
{
  "entertainment_news": [
    {
      "title": "Article headline",
      "image_url": "https://...",
      "category": "मनोरञ्जन",
      "author": "Author name or null"
    }
  ],
  "cartoon_of_the_day": {
    "title": "गजब छ बा!",
    "image_url": "https://...",
    "author": "Cartoonist name or null"
  }
}
```

## Notable implementation details

- **Lazy-loaded images**: the site inconsistently serves images via `src` (already loaded) or `data-src` (lazy-loaded, with a placeholder `src`), depending on scroll position. The scraper checks `data-src` first and falls back to `src`.
- **Missing fields handled gracefully**: author is `None` if not present on a card, rather than raising an exception.
- **No fixed sleeps**: uses Playwright's `wait_for_selector` to wait for real DOM content instead of arbitrary delays.
- **Cartoon title/author parsing**: the site combines title and author in one string (e.g. `"गजब छ बा! - अविन"`). A regex split handles inconsistent spacing and non-breaking space characters around the separator.

See [`notes.md`](./notes.md) for the DevTools inspection process, the AI prompts used during development, and a debugging writeup of a real bug caught and fixed along the way.
