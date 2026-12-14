"""CLI to generate a Table of Contents for a Markdown file."""

import argparse
from pathlib import Path
from src.toc import build_toc


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate Markdown TOC")
    parser.add_argument("file", type=Path)
    parser.add_argument("--min-level", type=int, default=2)
    parser.add_argument("--max-level", type=int, default=4)
    args = parser.parse_args()
    text = args.file.read_text(encoding="utf-8")
    print(build_toc(text, min_level=args.min_level, max_level=args.max_level))


if __name__ == "__main__":
    main()
