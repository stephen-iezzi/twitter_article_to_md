#!/usr/bin/env python3
"""Convert a Twitter/X article URL to a markdown file."""

import argparse
import sys

from playwright.sync_api import sync_playwright


ARTICLE_TITLE_SELECTOR = '[data-testid="twitter-article-title"]'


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
            title = page.text_content(ARTICLE_TITLE_SELECTOR)
            print(f"Success — found article title: {title}")
        except Exception as e:
            print(f"Failed to find article title: {e}", file=sys.stderr)
            browser.close()
            sys.exit(1)

        browser.close()


if __name__ == "__main__":
    main()
