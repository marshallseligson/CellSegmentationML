#!/usr/bin/env python3
"""
Build a single zip archive of CellBinDB for Google Colab.

Colab's file picker does not upload nested folders well; upload this one .zip
instead, then run the notebook's "Google Colab" cell to extract it.

Usage (from this folder):
  python3 package_for_colab.py
  python3 package_for_colab.py --output ~/Desktop/CellBinDB_for_colab.zip
"""

from __future__ import annotations

import argparse
import zipfile
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser(description="Zip CellBinDB for Colab upload.")
    parser.add_argument(
        "--output",
        "-o",
        type=Path,
        default=None,
        help="Output zip path (default: CellBinDB_for_colab.zip next to this script)",
    )
    args = parser.parse_args()

    root = Path(__file__).resolve().parent
    src = root / "CellBinDB"
    out = args.output if args.output is not None else root / "CellBinDB_for_colab.zip"

    if not src.is_dir():
        raise SystemExit(f"Missing dataset folder: {src}")

    files = [p for p in src.rglob("*") if p.is_file()]
    if not files:
        raise SystemExit(f"No files under {src}")

    out.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as zf:
        for p in sorted(files):
            arc = p.relative_to(root)
            zf.write(p, arc)

    size_mb = out.stat().st_size / (1024 * 1024)
    print(f"Wrote {out}")
    print(f"  Files: {len(files)}")
    print(f"  Size:  {size_mb:.1f} MiB")
    print("\nNext: upload this zip in Colab using the notebook's Colab setup cell.")


if __name__ == "__main__":
    main()
