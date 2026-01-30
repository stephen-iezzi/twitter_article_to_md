# x_article_to_md

A CLI tool that converts Twitter/X articles to markdown files using Playwright.

## What it extracts

- Title, author, and date
- Paragraphs, headings (h1–h3), bold, italic, and links
- Ordered and unordered lists, blockquotes, and fenced code blocks (with language)
- Images, embedded tweets, and video

## Requirements

- Python 3.13+
- [uv](https://github.com/astral-sh/uv)

## Setup

```sh
uv sync
uv run playwright install chromium
```

## Usage

```sh
uv run python x_article_to_md.py <article-url>
```

The output file is saved in the current directory as `handle-slugified-title.md`.

## Testing

```sh
uv run pytest
```

## Notes

- Playwright headless mode may trigger X's bot detection. If extraction fails, consider adding `playwright-stealth` or running with `headless=False`.
