import unittest
from src.toc import build_toc, extract_headings


SAMPLE_MD = """# Project Title

## Overview
```python
# Not a heading inside code!
## Also ignored
```
### Setup
### Setup
## Usage
"""


class TestMarkdownToc(unittest.TestCase):
    def test_ignores_fenced_headings(self):
        headings = extract_headings(SAMPLE_MD, min_level=1, max_level=4)
        titles = [h.title for h in headings]
        self.assertEqual(titles, ["Project Title", "Overview", "Setup", "Setup", "Usage"])

    def test_deduplicates_slugs_and_renders_indent(self):
        toc = build_toc(SAMPLE_MD, min_level=2, max_level=3)
        expected = "\n".join([
            "- [Overview](#overview)",
            "  - [Setup](#setup)",
            "  - [Setup](#setup-1)",
            "- [Usage](#usage)",
        ])
        self.assertEqual(toc, expected)


if __name__ == "__main__":
    unittest.main()
