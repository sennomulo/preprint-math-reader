#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Verify a LaTeX-built math reader PDF.

Checks:
  1. page size in mm
  2. page count, TOC/bookmark count, link counts
  3. all \\ref, \\eqref, \\hyperref targets exist in .aux
  4. banned words absent from .tex sources
  5. main.log has no fatal build/reference warnings

Usage:
  python verify_pdf.py --pdf main.pdf --tex-dir . --width-mm 160.4 --height-mm 226.8
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

try:
    import pymupdf  # PyMuPDF >= 1.24
except ImportError:  # pragma: no cover
    import fitz as pymupdf  # type: ignore


TEX_FILES = ["front.tex"] + [f"ch{i:02d}.tex" for i in range(1, 8)] + ["appendix.tex"]


def strip_comments(text: str) -> str:
    return "\n".join(re.sub(r"(?<!\\)%.*$", "", line) for line in text.splitlines())


def read_tex_sources(tex_dir: Path, fallback_glob: bool = True) -> str:
    parts = []
    found = 0
    for name in TEX_FILES:
        p = tex_dir / name
        if p.exists():
            parts.append(p.read_text(encoding="utf-8"))
            found += 1
    if found == 0 and fallback_glob:
        for p in sorted(tex_dir.glob("*.tex")):
            parts.append(p.read_text(encoding="utf-8"))
    return "\n".join(parts)


def check(cond: bool, message: str, failures: list[str]) -> None:
    mark = "PASS" if cond else "FAIL"
    print(f"[{mark}] {message}")
    if not cond:
        failures.append(message)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--pdf", default="main.pdf")
    ap.add_argument("--tex-dir", default=".")
    ap.add_argument("--width-mm", type=float, default=160.4)
    ap.add_argument("--height-mm", type=float, default=226.8)
    ap.add_argument("--tol-mm", type=float, default=0.15)
    ap.add_argument("--banned", default="显然,易得,同理")
    ap.add_argument("--min-toc", type=int, default=1)
    ap.add_argument("--min-links", type=int, default=1)
    args = ap.parse_args()

    pdf = Path(args.pdf)
    tex_dir = Path(args.tex_dir)
    failures: list[str] = []

    print("== PDF checks ==")
    if not pdf.exists():
        print(f"[FAIL] PDF not found: {pdf}")
        return 1
    doc = pymupdf.open(pdf)
    pages = doc.page_count
    width_mm = doc[0].rect.width / 72 * 25.4
    height_mm = doc[0].rect.height / 72 * 25.4
    print(f"pages={pages}  size_mm={width_mm:.2f} x {height_mm:.2f}  bytes={pdf.stat().st_size}")
    check(abs(width_mm - args.width_mm) <= args.tol_mm, f"width {width_mm:.2f} mm ~ {args.width_mm} mm", failures)
    check(abs(height_mm - args.height_mm) <= args.tol_mm, f"height {height_mm:.2f} mm ~ {args.height_mm} mm", failures)

    toc = doc.get_toc()
    check(len(toc) >= args.min_toc, f"TOC/bookmark entries = {len(toc)}", failures)

    total_links = 0
    internal_links = 0
    uri_links = 0
    for page in doc:
        for link in page.get_links():
            total_links += 1
            if link.get("kind") == pymupdf.LINK_URI or link.get("uri"):
                uri_links += 1
            elif link.get("page", -1) >= 0:
                internal_links += 1
    print(f"links={total_links}  internal={internal_links}  uri={uri_links}")
    check(total_links >= args.min_links, f"total links >= {args.min_links} (got {total_links})", failures)

    print("== TeX checks ==")
    if tex_dir.exists():
        tex_raw = read_tex_sources(tex_dir)
        tex = strip_comments(tex_raw)

        aux_path = pdf.with_suffix(".aux")
        if not aux_path.exists():
            aux_path = tex_dir / "main.aux"
        if aux_path.exists():
            aux = aux_path.read_text(encoding="utf-8", errors="ignore")
            labels = set(re.findall(r"\\newlabel\{([^}]+)\}", aux))
            refs = set(re.findall(r"\\ref\{([^}]+)\}", tex))
            refs |= set(re.findall(r"\\eqref\{([^}]+)\}", tex))
            refs |= set(re.findall(r"\\hyperref\[([^\]]+)\]", tex))
            missing = sorted(refs - labels)
            print(f"labels={len(labels)}  refs={len(refs)}  missing={len(missing)}")
            if missing:
                for m in missing[:20]:
                    print("  missing label:", m)
            check(not missing, "all internal references resolve", failures)
        else:
            print(f"[WARN] .aux not found ({aux_path}); skipping reference check")

        banned = [w.strip() for w in args.banned.split(",") if w.strip()]
        for w in banned:
            count = tex.count(w)
            check(count == 0, f"banned term {w!r} count = {count}", failures)
    else:
        print(f"[FAIL] tex dir not found: {tex_dir}")
        failures.append("tex dir missing")

    log_path = tex_dir / "main.log"
    if log_path.exists():
        log = log_path.read_text(encoding="utf-8", errors="ignore")
        bad_patterns = {
            "Overfull box": r"Overfull \\(?:hbox|vbox)",
            "undefined reference": r"LaTeX Warning: (?:Reference|Hyper reference) .* undefined",
            "multiply defined label": r"Label .* multiply defined|There were multiply-defined labels",
            "missing character": r"Missing character:",
            "hyperref PDF-string warning": r"Token not allowed in a PDF string",
        }
        print("== Log checks ==")
        for name, pat in bad_patterns.items():
            hits = re.findall(pat, log)
            check(not hits, f"log free of {name} (hits: {len(hits)})", failures)
    else:
        print("[WARN] main.log not found; skipping log checks")

    print("== Result ==")
    if failures:
        print(f"FAILED ({len(failures)} item(s))")
        for f in failures:
            print(" -", f)
        return 1
    print("ALL CHECKS PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
