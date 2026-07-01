#!/usr/bin/env python3
"""Extract plain text from Office documents (docx / xlsx / pptx) and PDFs.

docx / xlsx / pptx are parsed with the stdlib only (zipfile + ElementTree),
so this script runs anywhere Python 3 runs — no pip install required.

PDF uses pypdf (or PyPDF2) if installed. When neither is available the script
prints a `[PDF-EXTRACTION-UNAVAILABLE]` marker instead of failing, so the
calling agent knows to fall back to its own native PDF-reading capability.

Legacy binary formats (.doc / .xls / .ppt) are not supported; a marker line
is printed so the agent can decide whether the file matters enough to convert.

Usage:
  python extract_text.py [--max-chars N] FILE [FILE ...]
"""

import argparse
import re
import sys
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path


def _local(tag: str) -> str:
    return tag.rsplit("}", 1)[-1]


def _xml_paragraphs(xml_bytes: bytes, para_tag: str, text_tag: str) -> str:
    root = ET.fromstring(xml_bytes)
    paras = []
    for p in root.iter():
        if _local(p.tag) != para_tag:
            continue
        pieces = []
        for e in p.iter():
            t = _local(e.tag)
            if t == text_tag and e.text:
                pieces.append(e.text)
            elif t in ("br", "cr"):
                pieces.append("\n")
            elif t == "tab":
                pieces.append("\t")
        paras.append("".join(pieces))
    return "\n".join(paras)


def docx_text(path: Path) -> str:
    with zipfile.ZipFile(path) as z:
        parts = []
        for member in ("word/document.xml", "word/footnotes.xml", "word/endnotes.xml"):
            if member in z.namelist():
                parts.append(_xml_paragraphs(z.read(member), para_tag="p", text_tag="t"))
        return "\n".join(p for p in parts if p.strip())


def pptx_text(path: Path) -> str:
    with zipfile.ZipFile(path) as z:
        slides = sorted(
            (n for n in z.namelist()
             if re.match(r"ppt/(slides|notesSlides)/[^/]+\.xml$", n)),
            key=lambda n: (n.split("/")[1], int(re.search(r"(\d+)\.xml$", n).group(1))),
        )
        parts = []
        for name in slides:
            text = _xml_paragraphs(z.read(name), para_tag="p", text_tag="t")
            if text.strip():
                parts.append(f"--- {name} ---\n{text}")
        return "\n\n".join(parts)


def xlsx_text(path: Path) -> str:
    with zipfile.ZipFile(path) as z:
        shared = []
        if "xl/sharedStrings.xml" in z.namelist():
            root = ET.fromstring(z.read("xl/sharedStrings.xml"))
            for si in root:
                shared.append("".join(
                    e.text or "" for e in si.iter() if _local(e.tag) == "t"))
        parts = []
        sheets = sorted(
            (n for n in z.namelist() if re.match(r"xl/worksheets/sheet\d+\.xml$", n)),
            key=lambda n: int(re.search(r"(\d+)\.xml$", n).group(1)),
        )
        for name in sheets:
            root = ET.fromstring(z.read(name))
            rows = []
            for row in root.iter():
                if _local(row.tag) != "row":
                    continue
                cells = []
                for c in row:
                    if _local(c.tag) != "c":
                        continue
                    ctype = c.get("t")
                    v = None
                    for child in c.iter():
                        lt = _local(child.tag)
                        if lt == "v":
                            v = child.text
                        elif lt == "t" and ctype == "inlineStr":
                            v = child.text
                    if v is None:
                        continue
                    if ctype == "s":
                        try:
                            v = shared[int(v)]
                        except (ValueError, IndexError):
                            pass
                    cells.append(str(v))
                if cells:
                    rows.append("\t".join(cells))
            if rows:
                parts.append(f"--- {name} ---\n" + "\n".join(rows))
        return "\n\n".join(parts)


def pdf_text(path: Path) -> str | None:
    reader_cls = None
    try:
        from pypdf import PdfReader as reader_cls  # type: ignore
    except ImportError:
        try:
            from PyPDF2 import PdfReader as reader_cls  # type: ignore
        except ImportError:
            return None
    reader = reader_cls(str(path))
    return "\n".join((page.extract_text() or "") for page in reader.pages)


def extract(path: Path) -> str:
    ext = path.suffix.lower()
    if ext == ".docx":
        return docx_text(path)
    if ext == ".pptx":
        return pptx_text(path)
    if ext == ".xlsx":
        return xlsx_text(path)
    if ext == ".pdf":
        text = pdf_text(path)
        if text is None:
            return (f"[PDF-EXTRACTION-UNAVAILABLE] {path}\n"
                    "pypdf is not installed. Read this PDF with the agent's "
                    "native PDF capability, or `pip install pypdf` and retry.")
        return text
    if ext in (".doc", ".xls", ".ppt"):
        return (f"[LEGACY-FORMAT-UNSUPPORTED] {path}\n"
                "Legacy binary Office formats are not supported. Convert to "
                "the OOXML equivalent (docx/xlsx/pptx) if this file matters.")
    # plain text fallback
    return path.read_text(encoding="utf-8", errors="replace")


def main() -> int:
    if sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("files", nargs="+")
    ap.add_argument("--max-chars", type=int, default=200_000,
                    help="truncate output per file (default: 200000)")
    args = ap.parse_args()

    status = 0
    for f in args.files:
        path = Path(f).expanduser()
        print(f"===== {path} =====")
        try:
            text = extract(path)
        except Exception as e:  # noqa: BLE001 - report and continue with remaining files
            print(f"[EXTRACTION-ERROR] {type(e).__name__}: {e}")
            status = 1
            continue
        if len(text) > args.max_chars:
            text = text[:args.max_chars] + f"\n[TRUNCATED at {args.max_chars} chars]"
        print(text)
        print()
    return status


if __name__ == "__main__":
    sys.exit(main())
