#!/usr/bin/env python3
"""Convert all documents in ./claude_docs/tcg/doc/ to ./claude_docs/tcg/tailieu.md.
Drops columns titled 'Thu âm' or 'Ghi âm'. Prints only a concise summary.
"""
import os
import sys
from pathlib import Path

from docx import Document
from docx.oxml.table import CT_Tbl
from docx.oxml.text.paragraph import CT_P
from docx.table import Table
from docx.text.paragraph import Paragraph

DOC_DIR = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("./claude_docs/tcg/doc")
OUT_FILE = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("./claude_docs/tcg/tailieu.md")
DROP_HEADERS = ("thu âm", "ghi âm")


def iter_block_items(doc):
    for child in doc.element.body.iterchildren():
        if isinstance(child, CT_P):
            yield Paragraph(child, doc)
        elif isinstance(child, CT_Tbl):
            yield Table(child, doc)


def clean_cell(text: str) -> str:
    return " ".join(text.replace("|", "\\|").split())


def format_table(table: Table):
    rows = [[clean_cell(c.text) for c in row.cells] for row in table.rows]
    if not rows:
        return "", False
    header = rows[0]
    drop_idx = {
        i for i, h in enumerate(header)
        if any(k in h.lower() for k in DROP_HEADERS)
    }
    keep_idx = [i for i in range(len(header)) if i not in drop_idx]
    if not keep_idx:
        return "", bool(drop_idx)
    filtered = [[r[i] if i < len(r) else "" for i in keep_idx] for r in rows]
    lines = [
        "| " + " | ".join(filtered[0]) + " |",
        "| " + " | ".join(["---"] * len(keep_idx)) + " |",
    ]
    for r in filtered[1:]:
        lines.append("| " + " | ".join(r) + " |")
    return "\n".join(lines), bool(drop_idx)


def parse_docx(path: Path):
    doc = Document(str(path))
    parts = []
    headings = 0
    tables = 0
    dropped_cols = 0
    for item in iter_block_items(doc):
        if isinstance(item, Paragraph):
            txt = item.text.strip()
            if not txt:
                continue
            style = (item.style.name or "").lower()
            if style.startswith("heading"):
                lvl = "".join(ch for ch in style if ch.isdigit())
                lvl = min(max(int(lvl) if lvl else 2, 1), 6)
                parts.append(f"{'#' * lvl} {txt}")
                headings += 1
            elif "list" in style:
                parts.append(f"- {txt}")
            else:
                parts.append(txt)
        elif isinstance(item, Table):
            md_tbl, had_drop = format_table(item)
            if md_tbl:
                parts.append(md_tbl)
                tables += 1
            if had_drop:
                dropped_cols += 1
    return "\n\n".join(parts), headings, tables, dropped_cols


def main():
    if not DOC_DIR.exists():
        print(f"ERROR: Folder not found: {DOC_DIR}")
        sys.exit(1)

    files = sorted(
        f for f in DOC_DIR.iterdir()
        if f.is_file() and not f.name.startswith(("~$", "."))
    )
    if not files:
        print(f"EMPTY: No readable files in {DOC_DIR}")
        sys.exit(0)

    sections = []
    skipped = []
    total_h = total_t = total_d = 0
    multi = len(files) > 1

    for f in files:
        ext = f.suffix.lower()
        if ext == ".docx":
            content, h, t, d = parse_docx(f)
            total_h += h
            total_t += t
            total_d += d
        elif ext in (".md", ".txt"):
            content = f.read_text(encoding="utf-8", errors="replace").strip()
        else:
            skipped.append(f.name)
            continue
        if multi:
            sections.append(f"# Nguồn: {f.name}\n\n{content}")
        else:
            sections.append(content)

    OUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUT_FILE.write_text("\n\n---\n\n".join(sections) + "\n", encoding="utf-8")
    print(
        f"OK: Wrote {OUT_FILE} | files={len(sections)}, headings={total_h}, "
        f"tables={total_t}, tables_with_dropped_audio_col={total_d}, skipped={skipped}"
    )


if __name__ == "__main__":
    main()
