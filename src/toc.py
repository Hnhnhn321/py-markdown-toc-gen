"""Markdown heading parser and Table of Contents builder."""

import re
from dataclasses import dataclass

HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*#*\s*$")
FENCE_RE = re.compile(r"^```|^~~~")


@dataclass(frozen=True)
class Heading:
    level: int
    title: str
    slug: str


def slugify(title: str, seen: dict[str, int]) -> str:
    """Create a GitHub-compatible anchor slug, deduplicating repeated titles."""
    base = re.sub(r"[^\w\s-]", "", title.lower()).strip()
    base = re.sub(r"\s+", "-", base)
    count = seen.get(base, 0)
    seen[base] = count + 1
    return base if count == 0 else f"{base}-{count}"


def extract_headings(markdown_text: str, min_level: int = 1, max_level: int = 4) -> list[Heading]:
    """Extract Markdown headings outside fenced code blocks."""
    headings: list[Heading] = []
    seen: dict[str, int] = {}
    in_fence = False

    for line in markdown_text.splitlines():
        if FENCE_RE.match(line.strip()):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        match = HEADING_RE.match(line)
        if not match:
            continue
        level = len(match.group(1))
        if min_level <= level <= max_level:
            title = match.group(2).strip()
            headings.append(Heading(level=level, title=title, slug=slugify(title, seen)))
    return headings


def build_toc(markdown_text: str, min_level: int = 2, max_level: int = 4) -> str:
    """Render a bullet-list Markdown TOC string."""
    headings = extract_headings(markdown_text, min_level=min_level, max_level=max_level)
    if not headings:
        return ""
    base_level = min(h.level for h in headings)
    lines = []
    for h in headings:
        indent = "  " * (h.level - base_level)
        lines.append(f"{indent}- [{h.title}](#{h.slug})")
    return "\n".join(lines)
