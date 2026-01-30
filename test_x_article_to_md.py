"""Tests for x_article_to_md — pure function unit tests."""

from x_article_to_md import _slugify, build_markdown


# --- _slugify ---

class TestSlugify:
    def test_basic(self):
        """Lowercase words are joined with hyphens."""
        assert _slugify("Hello World") == "hello-world"

    def test_strips_punctuation(self):
        """Apostrophes, question marks, and exclamation points are removed."""
        assert _slugify("What's New? A Guide!") == "whats-new-a-guide"

    def test_collapses_whitespace(self):
        """Multiple consecutive spaces become a single hyphen."""
        assert _slugify("too   many   spaces") == "too-many-spaces"

    def test_strips_leading_trailing_hyphens(self):
        """Hyphens at the start and end of the slug are stripped."""
        assert _slugify("--leading and trailing--") == "leading-and-trailing"

    def test_unicode(self):
        """Accented characters are kept as word characters; symbols like & are removed."""
        result = _slugify("Café & Résumé")
        assert "caf" in result
        assert "&" not in result


# --- build_markdown ---

def _meta(title="Test Title", author="John Doe", handle="@johndoe", date="January 01, 2025"):
    return {
        "title": title,
        "author_display_name": author,
        "author_handle": handle,
        "date": date,
    }


class TestBuildMarkdown:
    def test_metadata_header(self):
        """Output starts with an h1 title followed by author, date, source, and a horizontal rule."""
        md = build_markdown(_meta(), [], "https://x.com/article")
        assert md.startswith("# Test Title\n")
        assert "**Author:** John Doe (@johndoe)" in md
        assert "**Date:** January 01, 2025" in md
        assert "**Source:** https://x.com/article" in md
        assert "---" in md

    def test_paragraphs(self):
        """Consecutive paragraphs are separated by a blank line."""
        body = [
            {"type": "paragraph", "content": "First paragraph."},
            {"type": "paragraph", "content": "Second paragraph."},
        ]
        md = build_markdown(_meta(), body, "https://x.com/a")
        assert "First paragraph.\n\nSecond paragraph." in md

    def test_headings(self):
        """h1, h2, and h3 blocks get the correct number of # prefixes."""
        body = [
            {"type": "h1", "content": "Big heading"},
            {"type": "h2", "content": "Medium heading"},
            {"type": "h3", "content": "Small heading"},
        ]
        md = build_markdown(_meta(), body, "https://x.com/a")
        assert "# Big heading" in md
        assert "## Medium heading" in md
        assert "### Small heading" in md

    def test_ordered_list(self):
        """Ordered list items are numbered sequentially with no blank lines between them."""
        body = [
            {"type": "ordered-list-item", "content": "First"},
            {"type": "ordered-list-item", "content": "Second"},
            {"type": "ordered-list-item", "content": "Third"},
        ]
        md = build_markdown(_meta(), body, "https://x.com/a")
        assert "1. First\n2. Second\n3. Third" in md

    def test_unordered_list(self):
        """Unordered list items are prefixed with dashes with no blank lines between them."""
        body = [
            {"type": "unordered-list-item", "content": "Alpha"},
            {"type": "unordered-list-item", "content": "Beta"},
        ]
        md = build_markdown(_meta(), body, "https://x.com/a")
        assert "- Alpha\n- Beta" in md

    def test_ordered_list_counter_resets(self):
        """A non-list block between two ordered lists resets the numbering back to 1."""
        body = [
            {"type": "ordered-list-item", "content": "One"},
            {"type": "ordered-list-item", "content": "Two"},
            {"type": "paragraph", "content": "Break"},
            {"type": "ordered-list-item", "content": "Again one"},
        ]
        md = build_markdown(_meta(), body, "https://x.com/a")
        assert "1. One\n2. Two" in md
        assert "1. Again one" in md

    def test_blockquote(self):
        """Blockquote blocks are prefixed with >."""
        body = [{"type": "blockquote", "content": "Wise words"}]
        md = build_markdown(_meta(), body, "https://x.com/a")
        assert "> Wise words" in md

    def test_code_block(self):
        """Code blocks are wrapped in fenced backticks with the language annotation."""
        body = [{"type": "code", "content": "print('hi')", "language": "python"}]
        md = build_markdown(_meta(), body, "https://x.com/a")
        assert "```python\nprint('hi')\n```" in md

    def test_code_block_no_language(self):
        """Code blocks without a language use plain fenced backticks."""
        body = [{"type": "code", "content": "some code", "language": None}]
        md = build_markdown(_meta(), body, "https://x.com/a")
        assert "```\nsome code\n```" in md

    def test_image(self):
        """Image blocks are rendered as markdown image syntax."""
        body = [{"type": "image", "content": "![alt](https://img.png)"}]
        md = build_markdown(_meta(), body, "https://x.com/a")
        assert "![alt](https://img.png)" in md

    def test_embedded_tweet(self):
        """Embedded tweet blocks are rendered as markdown links with the author handle."""
        body = [{"type": "embedded_tweet", "content": "[Embedded tweet from @foo](https://x.com/foo/status/123)"}]
        md = build_markdown(_meta(), body, "https://x.com/a")
        assert "[Embedded tweet from @foo](https://x.com/foo/status/123)" in md

    def test_video(self):
        """Video blocks are rendered as markdown links."""
        body = [{"type": "video", "content": "[Video](https://video.twimg.com/v.mp4)"}]
        md = build_markdown(_meta(), body, "https://x.com/a")
        assert "[Video](https://video.twimg.com/v.mp4)" in md

    def test_whitespace_normalization(self):
        """Three or more consecutive newlines are collapsed to two (one blank line)."""
        body = [
            {"type": "paragraph", "content": "A"},
            {"type": "paragraph", "content": ""},
            {"type": "paragraph", "content": ""},
            {"type": "paragraph", "content": "B"},
        ]
        md = build_markdown(_meta(), body, "https://x.com/a")
        assert "\n\n\n" not in md

    def test_ends_with_single_newline(self):
        """Output always ends with exactly one trailing newline."""
        md = build_markdown(_meta(), [], "https://x.com/a")
        assert md.endswith("\n")
        assert not md.endswith("\n\n")

    def test_missing_author(self):
        """When author fields are None, the Author line is omitted entirely."""
        meta = _meta(author=None, handle=None)
        md = build_markdown(meta, [], "https://x.com/a")
        assert "Author" not in md
        assert "**Date:**" in md

    def test_mixed_content_ordering(self):
        """Body blocks appear in the output in the same order they were provided."""
        body = [
            {"type": "paragraph", "content": "Intro"},
            {"type": "image", "content": "![](img.png)"},
            {"type": "paragraph", "content": "After image"},
            {"type": "code", "content": "x = 1", "language": "python"},
            {"type": "paragraph", "content": "After code"},
        ]
        md = build_markdown(_meta(), body, "https://x.com/a")
        assert md.index("Intro") < md.index("img.png") < md.index("After image") < md.index("x = 1") < md.index("After code")
