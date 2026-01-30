# x_article_to_md - Spec

A standalone Python CLI script that converts Twitter/X articles to markdown files using Playwright.

**Dependency management**: uv

**Note**: Playwright headless mode may trigger X's bot detection. If extraction fails, consider adding `playwright-stealth` or running with `headless=False` as a fallback. Address when/if it becomes an issue.

**Note**: After installing dependencies with uv, `playwright install chromium` must be run separately to download the browser binary.

---

## Tasks

### 1. Project scaffolding and Playwright setup
- [x] Initialize as git repo
- [x] Initialize project with uv (`uv init`, add `playwright` dependency)
- [x] Create `x_article_to_md.py` with CLI argument parsing (accepts a single URL)
- [x] Script launches headless Chromium, navigates to the URL, waits for the article title selector (`[data-testid="twitter-article-title"]`), and prints a success/failure message
- [x] No extraction yet - just prove the browser automation works

### 2. Extract title, author, and date
- [x] Extract the article title from `[data-testid="twitter-article-title"]`
- [x] Extract the author display name and handle from the `[data-testid="User-Name"]` area
- [x] Extract the date from the `<time>` element's `datetime` attribute
- [x] Print the extracted metadata to stdout for verification

### 3. Extract body text (paragraphs, headings, bold/italic, links)
- [ ] Extract all `longform-*` classed elements with `data-offset-key` in DOM order
- [ ] Deduplicate by `data-offset-key`
- [ ] Identify block types: `longform-unstyled` (paragraph), `longform-header-one/two/three` (headings)
- [ ] Detect inline bold and italic formatting (both per-span and whole-block)
- [ ] Extract inline hyperlinks (`<a>` tags) within text and convert to markdown links
- [ ] Return structured block data

### 4. Extract lists, blockquotes, and code blocks
- [ ] Handle `longform-ordered-list-item` and `longform-unordered-list-item`
- [ ] Handle `longform-blockquote`
- [ ] Extract code blocks from `[data-testid="markdown-code-block"]` elements, including the language annotation from the `language-*` CSS class on the `<code>` element

### 5. Extract media (images, embedded tweets, video)
- [ ] Extract images as `![alt](src)` from `<img>` elements within the article body
- [ ] Detect embedded tweets (linked tweet URLs or `[data-testid="tweetText"]` within the article) and render as `[Embedded tweet from @handle](url)`
- [ ] Detect video elements and render as `[Video](url)`
- [ ] All media items should appear in their correct position in the document flow

### 6. Convert extracted data to markdown and save to file
- [ ] Build the markdown string from the structured block data:
  - [ ] Metadata block at the top (author, date, source URL)
  - [ ] All body content in correct order with proper markdown formatting
  - [ ] Normalize excess whitespace
- [ ] Slugify the title, prepend the author handle, and save as `author-slugified-title.md` in the current directory
- [ ] Print the output file path to stdout
