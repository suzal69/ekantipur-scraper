import json
import re
from playwright.sync_api import Page, sync_playwright


def extract_entertainment_news(page: Page) -> list[dict]:
    page.wait_for_selector("div.category-main-wrapper div.category")
    cards = page.query_selector_all("div.category-main-wrapper div.category")
    results = []
    for card in cards[:5]:
        title_el = card.query_selector("h2 a")
        title = title_el.inner_text().strip() if title_el else None

        img_el = card.query_selector("img")
        image_url = None
        if img_el:
            data_src = img_el.get_attribute("data-src")
            if data_src and data_src.strip():
                image_url = data_src.strip()
            else:
                src = img_el.get_attribute("src")
                image_url = src.strip() if src else None

        author_el = card.query_selector("div.author-name p a")
        author = author_el.inner_text().strip() if author_el else None

        results.append({
            "title": title,
            "image_url": image_url,
            "category": "मनोरञ्जन",
            "author": author,
        })
    return results


def extract_cartoon_of_the_day(page: Page) -> dict:
    wrapper = page.locator("section.cartoon-main-wrapper div.cartoon-wrapper").first
    img = wrapper.locator("figure img").first
    image_url = img.get_attribute("data-src") or img.get_attribute("src")

    desc_text = wrapper.locator(".cartoon-description p").first.inner_text().strip()
    desc_text = desc_text.replace("\xa0", " ")

    match = re.match(r"^(.*?)\s*-\s*(.*)$", desc_text)
    if match:
        title = match.group(1).strip()
        author = match.group(2).strip() or None
    else:
        title = desc_text.strip()
        author = None

    return {
        "title": title,
        "image_url": image_url,
        "author": author,
    }


def main():
    output_path = "output.json"

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        page.goto("https://ekantipur.com/entertainment", wait_until="domcontentloaded")
        articles = extract_entertainment_news(page)

        page.goto("https://ekantipur.com/cartoon", wait_until="domcontentloaded")
        page.wait_for_selector("section.cartoon-main-wrapper div.cartoon-wrapper")
        cartoon = extract_cartoon_of_the_day(page)

        browser.close()

    output = {
        "entertainment_news": articles,
        "cartoon_of_the_day": cartoon,
    }

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(output, f, ensure_ascii=False, indent=2)

    print(f"Saved {len(articles)} articles and 1 cartoon to {output_path}")


if __name__ == "__main__":
    main()