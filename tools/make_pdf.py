#!/usr/bin/env python3
"""Build the final-book PDF.

Usage:
    python tools/make_pdf.py
    python tools/make_pdf.py --out books/my-edition.pdf
"""
from __future__ import annotations

import argparse
from pathlib import Path

from build_book_pdf import OUT_PDF, build_pdf


def main() -> None:
    parser = argparse.ArgumentParser(description="Build the final-book PDF.")
    parser.add_argument(
        "--out",
        type=Path,
        default=OUT_PDF,
        help=f"output PDF path (default: {OUT_PDF})",
    )
    args = parser.parse_args()
    build_pdf(args.out)


if __name__ == "__main__":
    main()
