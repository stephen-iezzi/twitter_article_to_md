#!/usr/bin/env python3
"""Convert a Twitter/X article URL to a markdown file."""

import argparse
import re
import sys
from datetime import datetime

from playwright.sync_api import sync_playwright


ARTICLE_TITLE_SELECTOR = '[data-testid="twitter-article-title"]'
USER_NAME_SELECTOR = '[data-testid="User-Name"]'
BODY_BLOCK_SELECTOR = '[class*="longform-"][data-offset-key]'
CODE_BLOCK_SELECTOR = '[data-testid="markdown-code-block"]'
ARTICLE_IMAGE_SELECTOR = 'article img[src*="pbs.twimg.com/media"]'
EMBEDDED_TWEET_SELECTOR = '[data-testid="tweetText"]'
VIDEO_SELECTOR = 'article video'

BLOCK_TYPE_MAP = {
    "longform-header-one": "h1",
    "longform-header-two": "h2",
    "longform-header-three": "h3",
    "longform-unstyled": "paragraph",
    "longform-ordered-list-item": "ordered-list-item",
    "longform-unordered-list-item": "unordered-list-item",
    "longform-blockquote": "blockquote",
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


def _extract_code_block(el):
    """Extract a code block element, returning its language and content."""
    code_el = el.query_selector("code")
    if not code_el:
        return None, el.text_content() or ""

    # Language from class like "language-python"
    classes = code_el.get_attribute("class") or ""
    language = None
    for cls in classes.split():
        if cls.startswith("language-"):
            language = cls[len("language-"):]
            break

    return language, code_el.text_content() or ""


def _extract_media(page):
    """Extract media elements (images, embedded tweets, video) from the article.

    Returns a list of dicts with type and content, each also carrying a _dom_index
    assigned later for interleaving with text blocks.
    """
    media = []

    # Images
    for img in page.query_selector_all(ARTICLE_IMAGE_SELECTOR):
        src = img.get_attribute("src") or ""
        alt = img.get_attribute("alt") or ""
        if src:
            media.append({"type": "image", "content": f"![{alt}]({src})", "_el": img})

    # Embedded tweets: detect actual quote-tweet embeds via tweetText elements
    for tweet_el in page.query_selector_all(EMBEDDED_TWEET_SELECTOR):
        link_info = tweet_el.evaluate(
            """el => {
                // Walk up to find a containing link to a tweet status
                let node = el;
                while (node) {
                    if (node.tagName === 'A' && node.href && node.href.includes('/status/'))
                        return {href: node.href};
                    // Also check sibling/child links in the embed container
                    const a = node.querySelector && node.querySelector('a[href*="/status/"]');
                    if (a) return {href: a.href};
                    node = node.parentElement;
                }
                return null;
            }"""
        )
        if link_info and link_info.get("href"):
            href = link_info["href"]
            parts = href.rstrip("/").split("/")
            try:
                status_idx = parts.index("status")
                handle = parts[status_idx - 1] if status_idx > 0 else "unknown"
            except ValueError:
                handle = "unknown"
            text = f"[Embedded tweet from @{handle}]({href})"
            if not any(b["content"] == text for b in media):
                media.append({"type": "embedded_tweet", "content": text, "_el": tweet_el})

    # Video
    for video in page.query_selector_all(VIDEO_SELECTOR):
        src = video.get_attribute("src") or ""
        poster = video.get_attribute("poster") or ""
        # Try to find a source child
        if not src:
            source_el = video.query_selector("source")
            if source_el:
                src = source_el.get_attribute("src") or ""
        url = src or poster or ""
        if url:
            media.append({"type": "video", "content": f"[Video]({url})", "_el": video})

    return media


def extract_body(page):
    """Extract body blocks from the article, returning structured block data.

    Each block is a dict with keys: type, content, and offset_key (for longform blocks),
    type/content/language (for code blocks), or type/content (for media).
    All items are returned in DOM order.
    """
    # Collect text/code elements
    text_elements = page.query_selector_all(
        f"{BODY_BLOCK_SELECTOR}, {CODE_BLOCK_SELECTOR}"
    )
    media_items = _extract_media(page)

    # Assign DOM-order indices to all elements for interleaving
    all_with_source = []
    for el in text_elements:
        all_with_source.append(("text", el))
    for item in media_items:
        all_with_source.append(("media", item))

    if not all_with_source:
        return []

    # Use JS to get DOM order by comparing document positions
    # Build a flat list of elements and sort by position
    handles = []
    for source_type, obj in all_with_source:
        if source_type == "text":
            handles.append(obj)
        else:
            handles.append(obj["_el"])

    # Get DOM order indices via evaluate
    ordered_indices = page.evaluate(
        """(elements) => {
            return elements
                .map((el, i) => ({i, el}))
                .sort((a, b) => {
                    const pos = a.el.compareDocumentPosition(b.el);
                    if (pos & Node.DOCUMENT_POSITION_FOLLOWING) return -1;
                    if (pos & Node.DOCUMENT_POSITION_PRECEDING) return 1;
                    return 0;
                })
                .map(x => x.i);
        }""",
        handles,
    )

    # Process in DOM order
    seen_keys = set()
    blocks = []
    for idx in ordered_indices:
        source_type, obj = all_with_source[idx]

        if source_type == "media":
            blocks.append({"type": obj["type"], "content": obj["content"]})
            continue

        el = obj
        test_id = el.get_attribute("data-testid")
        if test_id == "markdown-code-block":
            language, content = _extract_code_block(el)
            blocks.append({
                "type": "code",
                "content": content,
                "language": language,
            })
            continue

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


def _slugify(text):
    """Convert text to a URL-friendly slug."""
    text = text.lower()
    text = re.sub(r"[^\w\s-]", "", text)
    text = re.sub(r"[\s_]+", "-", text).strip("-")
    return text


def build_markdown(metadata, body, source_url):
    """Build a markdown string from metadata and body blocks."""
    lines = []

    # Metadata header
    lines.append(f"# {metadata['title']}")
    lines.append("")
    meta_parts = []
    if metadata.get("author_display_name") and metadata.get("author_handle"):
        meta_parts.append(f"**Author:** {metadata['author_display_name']} ({metadata['author_handle']})")
    if metadata.get("date"):
        meta_parts.append(f"**Date:** {metadata['date']}")
    meta_parts.append(f"**Source:** {source_url}")
    lines.extend(meta_parts)
    lines.append("")
    lines.append("---")
    lines.append("")

    # Body
    ol_counter = 0
    for block in body:
        btype = block["type"]
        if btype == "code":
            lang = block.get("language") or ""
            lines.append(f"```{lang}")
            lines.append(block["content"])
            lines.append("```")
        elif btype == "ordered-list-item":
            ol_counter += 1
            lines.append(f"{ol_counter}. {block['content']}")
            continue  # no blank line between list items
        elif btype == "unordered-list-item":
            ol_counter = 0
            lines.append(f"- {block['content']}")
            continue
        elif btype == "blockquote":
            ol_counter = 0
            lines.append(f"> {block['content']}")
        elif btype in ("image", "embedded_tweet", "video"):
            ol_counter = 0
            lines.append(block["content"])
        else:
            ol_counter = 0
            prefix = {"h1": "# ", "h2": "## ", "h3": "### "}.get(btype, "")
            lines.append(f"{prefix}{block['content']}")

        ol_counter = 0 if btype != "ordered-list-item" else ol_counter
        lines.append("")

    md = "\n".join(lines)
    # Normalize excess whitespace: collapse 3+ newlines to 2
    md = re.sub(r"\n{3,}", "\n\n", md)
    return md.rstrip() + "\n"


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
        body = extract_body(page)
        browser.close()

        md = build_markdown(metadata, body, args.url)

        # Build filename: handle-slugified-title.md
        handle = (metadata.get("author_handle") or "@unknown").lstrip("@")
        slug = _slugify(metadata["title"])
        filename = f"{handle}-{slug}.md"

        with open(filename, "w") as f:
            f.write(md)

        print(filename)


if __name__ == "__main__":
    main()
