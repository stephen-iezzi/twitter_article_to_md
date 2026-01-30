#!/usr/bin/env python3
"""Convert a Twitter/X article URL to a markdown file."""

import argparse
import sys
from datetime import datetime

from playwright.sync_api import sync_playwright


ARTICLE_TITLE_SELECTOR = '[data-testid="twitter-article-title"]'
USER_NAME_SELECTOR = '[data-testid="User-Name"]'


def extract_metadata(page):
    """Extract title, author, and date from the article page."""
    title = page.text_content(ARTICLE_TITLE_SELECTOR).strip()

    user_name_el = page.query_selector(USER_NAME_SELECTOR)
    if not user_name_el:
        raise RuntimeError("Could not find author element")

    spans = user_name_el.query_selector_all("span")
    display_name = None
    handle = None
    for span in spans:
        text = span.text_content().strip()
        if not text:
            continue
        if text.startswith("@") and handle is None:
            handle = text
        elif display_name is None and not text.startswith("@"):
            display_name = text

    time_el = page.query_selector("time[datetime]")
    raw_date = time_el.get_attribute("datetime") if time_el else None
    if raw_date:
        date = datetime.fromisoformat(raw_date.replace("Z", "+00:00")).strftime("%B %d, %Y")
    else:
        date = None

    return {
        "title": title,
        "author_display_name": display_name,
        "author_handle": handle,
        "date": date,
    }


def main():
    parser = argparse.ArgumentParser(description="Convert a Twitter/X article to markdown.")
    parser.add_argument("url", help="URL of the Twitter/X article")
    args = parser.parse_args()

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        print(f"Navigating to {args.url} ...")
        page.goto(args.url, wait_until="domcontentloaded")

        try:
            page.wait_for_selector(ARTICLE_TITLE_SELECTOR, timeout=15000)
        except Exception as e:
            print(f"Failed to find article title: {e}", file=sys.stderr)
            browser.close()
            sys.exit(1)

        metadata = extract_metadata(page)
        print(f"Title:  {metadata['title']}")
        print(f"Author: {metadata['author_display_name']} ({metadata['author_handle']})")
        print(f"Date:   {metadata['date']}")

        browser.close()


if __name__ == "__main__":
    main()
