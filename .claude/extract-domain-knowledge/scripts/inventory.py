#!/usr/bin/env python3
"""Inventory files under one or more folders, prioritized for domain-knowledge extraction.

Walks each folder, skips junk (VCS dirs, build artifacts, binaries), classifies
remaining files into priority tiers, and emits a JSON report to stdout. The
calling agent uses this to decide which files to actually read.

Tiers:
  1 = documents (md, txt, docx, xlsx, pptx, pdf, ...)   -> read fully
  2 = semi-structured (html, csv, eml, ...)             -> read selectively
  3 = source code / config                              -> comments and docstrings only

Stdlib only. Portable across agent providers.

Usage:
  python inventory.py [--max-files N] FOLDER [FOLDER ...]
"""

import argparse
import json
import os
import sys
import unicodedata
from pathlib import Path

SKIP_DIRS = {
    ".git", ".svn", ".hg", "node_modules", "__pycache__", ".venv", "venv",
    ".mypy_cache", ".pytest_cache", ".ruff_cache", "dist", "build", ".cache",
    ".idea", ".vscode", ".DS_Store", "$RECYCLE.BIN", "System Volume Information",
}

SKIP_EXTS = {
    # images / media
    ".png", ".jpg", ".jpeg", ".gif", ".bmp", ".ico", ".svg", ".webp",
    ".mp3", ".mp4", ".wav", ".avi", ".mov", ".mkv",
    # archives / binaries
    ".zip", ".7z", ".rar", ".tar", ".gz", ".bz2", ".xz",
    ".exe", ".dll", ".so", ".dylib", ".bin", ".obj", ".o", ".pyc",
    ".db", ".sqlite", ".sqlite3", ".parquet", ".pkl", ".npy", ".npz",
    ".woff", ".woff2", ".ttf", ".otf", ".eot",
    ".lock",
}

TIER1_EXTS = {
    ".md", ".txt", ".rst", ".adoc", ".org", ".tex",
    ".docx", ".xlsx", ".pptx", ".pdf",
    ".doc", ".xls", ".ppt",  # legacy office: flagged, extraction may be limited
}

TIER2_EXTS = {
    ".html", ".htm", ".csv", ".tsv", ".eml", ".msg", ".rtf", ".xml", ".json",
}

# Filename keywords that suggest high knowledge density (case-insensitive).
BOOST_KEYWORDS = [
    "readme", "spec", "manual", "guide", "memo", "note", "faq", "howto",
    "handover", "onboarding", "glossary", "wiki",
    "仕様", "手順", "議事", "設計", "マニュアル", "ノウハウ", "規程", "規約",
    "ルール", "用語", "引継", "引き継", "覚書", "覚え書", "メモ", "資料",
    "報告", "打合", "打ち合わせ", "要件", "要領", "基準", "契約", "運用",
]

TIER_BASE_SCORE = {1: 100, 2: 50, 3: 10}
BOOST = 30
MAX_TEXT_SIZE = 20 * 1024 * 1024  # files larger than this are listed but flagged


def classify(path: Path) -> int:
    ext = path.suffix.lower()
    if ext in TIER1_EXTS:
        return 1
    if ext in TIER2_EXTS:
        return 2
    return 3


def score(path: Path, tier: int) -> int:
    s = TIER_BASE_SCORE[tier]
    name = unicodedata.normalize("NFC", path.name.lower())
    if any(kw in name for kw in BOOST_KEYWORDS):
        s += BOOST
    return s


def inventory_folder(root: Path, max_files: int) -> dict:
    files = []
    skipped = 0
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS and not d.startswith(".")]
        for fn in filenames:
            p = Path(dirpath) / fn
            ext = p.suffix.lower()
            if ext in SKIP_EXTS or fn.startswith("~$"):
                skipped += 1
                continue
            try:
                size = p.stat().st_size
            except OSError:
                skipped += 1
                continue
            if size == 0:
                skipped += 1
                continue
            tier = classify(p)
            files.append({
                "path": str(p.relative_to(root)),
                "size": size,
                "tier": tier,
                "score": score(p, tier),
                "too_large": size > MAX_TEXT_SIZE,
            })
    files.sort(key=lambda f: (-f["score"], f["size"]))
    return {
        "root": str(root),
        "total_files": len(files) + skipped,
        "listed": min(len(files), max_files),
        "skipped_binary_or_empty": skipped,
        "truncated": len(files) > max_files,
        "tier_counts": {
            str(t): sum(1 for f in files if f["tier"] == t) for t in (1, 2, 3)
        },
        "files": files[:max_files],
    }


def main() -> int:
    if sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("folders", nargs="+")
    ap.add_argument("--max-files", type=int, default=300,
                    help="max files listed per folder (default: 300)")
    args = ap.parse_args()

    report = {}
    for folder in args.folders:
        root = Path(folder).expanduser().resolve()
        if not root.is_dir():
            print(f"error: not a directory: {folder}", file=sys.stderr)
            return 1
        report[folder] = inventory_folder(root, args.max_files)

    json.dump(report, sys.stdout, ensure_ascii=False, indent=1)
    print()
    return 0


if __name__ == "__main__":
    sys.exit(main())
