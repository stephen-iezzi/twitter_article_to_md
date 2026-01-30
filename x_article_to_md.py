#!/usr/bin/env python3
"""Convert a Twitter/X article URL to a markdown file."""

import argparse
import sys
from datetime import datetime

from playwright.sync_api import sync_playwright


ARTICLE_TITLE_SELECTOR = '[data-testid="twitter-article-title"]'
USER_NAME_SELECTOR = '[data-testid="User-Name"]'
BODY_BLOCK_SELECTOR = '[class*="longform-"][data-offset-key]'

BLOCK_TYPE_MAP = {
    "longform-header-one": "h1",
    "longform-header-two": "h2",
    "longform-header-three": "h3",
    "longform-unstyled": "paragraph",
}


def _classify_block(el):
    """Determine the block type from the element's CSS classes."""
    classes = el.get_attribute("class") or ""
    for cls, block_type in BLOCK_TYPE_MAP.items():
        if cls in classes:
            return block_type
    return "paragraph"


def _extract_inline(el):
    """Extract inline content from a block element, preserving bold, italic, and links.

    Returns a markdown-formatted string for the block's inline content.
    """
    parts = []

    for node in el.evaluate_handle(
        """el => {
            const walk = document.createTreeWalker(el, NodeFilter.SHOW_TEXT | NodeFilter.SHOW_ELEMENT);
            const results = [];
            let node;
            while ((node = walk.nextNode())) {
                if (node.nodeType === Node.TEXT_NODE) {
                    // Collect ancestor info for bold/italic
                    let bold = false, italic = false;
                    let parent = node.parentElement;
                    while (parent && parent !== el) {
                        const tag = parent.tagName.toLowerCase();
                        const style = parent.style;
                        if (tag === 'b' || tag === 'strong' || style.fontWeight === 'bold' || parseInt(style.fontWeight) >= 700) bold = true;
                        if (tag === 'i' || tag === 'em' || style.fontStyle === 'italic') italic = true;
                        parent = parent.parentElement;
                    }
                    results.push({type: 'text', text: node.textContent, bold, italic});
                } else if (node.nodeType === Node.ELEMENT_NODE && node.tagName === 'A') {
                    const href = node.href;
                    const text = node.textContent;
                    results.push({type: 'link', text, href});
                    // Skip children of the link
                    walk.nextSibling();
                }
            }
            return results;
        }"""
    ).json_value():
        if node["type"] == "link":
            parts.append(f"[{node['text']}]({node['href']})")
        else:
            text = node["text"]
            if not text:
                continue
            if node.get("bold") and node.get("italic"):
                text = f"***{text}***"
            elif node.get("bold"):
                text = f"**{text}**"
            elif node.get("italic"):
                text = f"*{text}*"
            parts.append(text)

    return "".join(parts)


def extract_body(page):
    """Extract body blocks from the article, returning structured block data.

    Each block is a dict with keys: type (h1/h2/h3/paragraph), content (markdown string),
    and offset_key (for deduplication).
    """
    elements = page.query_selector_all(BODY_BLOCK_SELECTOR)

    seen_keys = set()
    blocks = []
    for el in elements:
        offset_key = el.get_attribute("data-offset-key")
        if offset_key in seen_keys:
            continue
        seen_keys.add(offset_key)

        block_type = _classify_block(el)
        content = _extract_inline(el)

        blocks.append({
            "type": block_type,
            "content": content,
            "offset_key": offset_key,
        })

    return blocks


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

        body = extract_body(page)
        print(f"\n--- Body ({len(body)} blocks) ---")
        for block in body:
            prefix = {"h1": "# ", "h2": "## ", "h3": "### "}.get(block["type"], "")
            print(f"{prefix}{block['content']}")
            print()

        browser.close()


if __name__ == "__main__":
    main()
