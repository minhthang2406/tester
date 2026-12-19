#!/usr/bin/env python3
"""Analyze all templates in ./claude_docs/tcg/temp/ and write ./claude_docs/tcg/template.md.
Prints only a concise summary (and lists any image templates that need visual inspection).
"""
import sys
from pathlib import Path

TEMP_DIR = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("./claude_docs/tcg/temp")
OUT_FILE = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("./claude_docs/tcg/template.md")
EMU_PER_INCH = 914400
IMG_EXTS = {".png", ".jpg", ".jpeg", ".webp", ".bmp", ".gif"}
TEXT_EXTS = {".md", ".txt", ".csv", ".json"}


def emu_in(val) -> float:
    return round(val / EMU_PER_INCH, 2) if val is not None else 0.0


def parse_pptx(path: Path) -> str:
    from pptx import Presentation

    prs = Presentation(str(path))
    w, h = emu_in(prs.slide_width), emu_in(prs.slide_height)
    lines = [f"- **Kích thước slide:** {w}\" x {h}\"", f"- **Số slide mẫu:** {len(prs.slides)}", ""]

    lines.append("## Slide Layouts")
    for idx, layout in enumerate(prs.slide_layouts):
        phs = [f"{ph.placeholder_format.idx}:{ph.name}" for ph in layout.placeholders]
        lines.append(f"- Layout {idx}: `{layout.name}` | Placeholders: {', '.join(phs) or 'none'}")

    lines.append("\n## Cấu trúc từng slide mẫu")
    for s_idx, slide in enumerate(prs.slides, 1):
        lines.append(f"\n### Slide {s_idx} (Layout: `{slide.slide_layout.name}`)")
        for sh in slide.shapes:
            pos = f"({emu_in(sh.left)}, {emu_in(sh.top)}, {emu_in(sh.width)}x{emu_in(sh.height)}\")"
            extra = []
            if sh.has_text_frame:
                txt = " ".join(sh.text_frame.text.split())[:80]
                fonts = set()
                for p in sh.text_frame.paragraphs:
                    for r in p.runs:
                        if r.font.name or r.font.size:
                            sz = f"{r.font.size.pt:.0f}pt" if r.font.size else "?"
                            fonts.add(f"{r.font.name or '?'}/{sz}")
                if fonts:
                    extra.append(f"font={','.join(sorted(fonts))}")
                if txt:
                    extra.append(f"text=\"{txt}\"")
            elif sh.has_table:
                extra.append(f"table={len(sh.table.rows)}x{len(sh.table.columns)}")
            info = (" | " + " | ".join(extra)) if extra else ""
            lines.append(f"- `{sh.name}` [{sh.shape_type.name}] {pos}{info}")
    return "\n".join(lines)


def parse_xlsx(path: Path) -> str:
    import openpyxl

    wb = openpyxl.load_workbook(str(path), read_only=True, data_only=True)
    lines = [f"- **Sheets:** {', '.join(wb.sheetnames)}"]
    for name in wb.sheetnames:
        ws = wb[name]
        lines.append(f"\n### Sheet: {name} ({ws.max_row}x{ws.max_column})")
        for row in ws.iter_rows(max_row=5, values_only=True):
            vals = [str(v) if v is not None else "" for v in row]
            if any(vals):
                lines.append("- " + " | ".join(vals))
    wb.close()
    return "\n".join(lines)


def parse_docx(path: Path) -> str:
    from docx import Document

    doc = Document(str(path))
    lines = [f"- **Paragraphs:** {len(doc.paragraphs)}, **Tables:** {len(doc.tables)}"]
    for p in doc.paragraphs:
        if p.text.strip() and (p.style.name or "").lower().startswith("heading"):
            lines.append(f"- [{p.style.name}] {p.text.strip()}")
    return "\n".join(lines)


def main():
    if not TEMP_DIR.exists():
        print(f"ERROR: Folder not found: {TEMP_DIR}")
        sys.exit(1)

    files = sorted(
        f for f in TEMP_DIR.iterdir()
        if f.is_file() and not f.name.startswith(("~$", ".")) and f.suffix.lower() != ".py"
    )
    if not files:
        print(f"EMPTY: No template files in {TEMP_DIR}")
        sys.exit(0)

    sections = []
    images = []
    skipped = []
    multi = len(files) > 1

    for f in files:
        ext = f.suffix.lower()
        if ext == ".pptx":
            body = parse_pptx(f)
        elif ext == ".xlsx":
            body = parse_xlsx(f)
        elif ext == ".docx":
            body = parse_docx(f)
        elif ext in TEXT_EXTS:
            body = f.read_text(encoding="utf-8", errors="replace").strip()
        elif ext in IMG_EXTS:
            images.append(f.name)
            body = "_[Ảnh template — cần xem trực quan để mô tả bố cục/màu sắc/font]_"
        else:
            skipped.append(f.name)
            continue
        sections.append(f"# Template: {f.name}\n\n{body}" if multi else body)

    OUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUT_FILE.write_text("\n\n---\n\n".join(sections) + "\n", encoding="utf-8")
    print(
        f"OK: Wrote {OUT_FILE} | files={len(sections)}, images_to_inspect={images}, skipped={skipped}"
    )


if __name__ == "__main__":
    main()
