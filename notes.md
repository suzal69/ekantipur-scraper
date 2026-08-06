
# Scraper Implementation & Submission Notes

## 1. Overview
This project automates the extraction of structured news data and daily visual features from eKantipur (`ekantipur.com`). The scraper extracts two primary sections:
1. **Entertainment News (`/entertainment`):** The top 5 articles, capturing title, image URL, category, and author.
2. **Cartoon of the Day (`/cartoon`):** Today's highlighted cartoon from the dedicated gallery, parsing title, author, and high-resolution image URL into `output.json`.

---

## 2. Technical Stack & Dependencies
* **Language:** Python 3.10+
* **Environment & Package Management:** `uv`
* **Automation Framework:** `playwright` (Sync API with Chromium headless browser)
* **Standard Libraries:** `json`, `re`

---

## 3. Implementation Details & Strategy

### A. Entertainment News Scraping (`extract_entertainment_news`)
* **Target Route:** `https://ekantipur.com/entertainment`
* **DOM Traversal:**
  * Waits for `div.category-main-wrapper div.category` to ensure dynamic cards are mounted.
  * Iterates through the first 5 elements (`cards[:5]`).
* **Attributes Extracted:**
  * **Title:** `h2 a` inner text.
  * **Image URL:** Prefers `data-src` (lazy-loaded attribute) to capture full resolution, falling back to `src`.
  * **Author:** Extracted from `div.author-name p a`.
  * **Category:** Hardcoded to `मनोरञ्जन`.

### B. Cartoon of the Day Scraping (`extract_cartoon_of_the_day`)
* **Target Route:** `https://ekantipur.com/cartoon`
* **Date & Ordering Verification:**
  * Targets the very first `.cartoon-wrapper` element inside `section.cartoon-main-wrapper` using Playwright's `.first` locator.
  * This guarantees capturing the top-most (most recent / today's) cartoon entry.
* **Text & Title Parsing:**
  * Cleaned non-breaking space characters (`\xa0`).
  * Used regex (`^(.*?)\s*-\s*(.*)$`) to split combined description strings (e.g., `"Title - Author"`) into distinct `title` and `author` fields.

---

## 4. Key Selectors & Output Schema

| Section | Target Selector | Extracted Fields |
| :--- | :--- | :--- |
| **Entertainment Cards** | `div.category-main-wrapper div.category` | `title`, `image_url`, `category`, `author` |
| **Cartoon Entry** | `section.cartoon-main-wrapper div.cartoon-wrapper` | `title`, `image_url`, `author` |

### JSON Output Structure (`output.json`)
```json
{
  "entertainment_news": [
    {
      "title": "string",
      "image_url": "string (URL)",
      "category": "मनोरञ्जन",
      "author": "string"
    }
  ],
  "cartoon_of_the_day": {
    "title": "string",
    "image_url": "string (URL)",
    "author": "string or null"
  }
}