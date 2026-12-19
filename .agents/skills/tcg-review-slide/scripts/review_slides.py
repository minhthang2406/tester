#!/usr/bin/env python3
"""Review layout & aesthetics of slide_full.pptx using python-pptx.
Prints ONLY slides that have detected issues to minimize token output.
"""
import io
import sys
from pathlib import Path
from pptx import Presentation

PPTX_PATH = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("./claude_docs/tcg/slide_full.pptx")
EMU_PER_INCH = 914400
TOL = int(0.05 * EMU_PER_INCH)


def overlap_area(a, b) -> int:
    x_ov = max(0, min(a[2], b[2]) - max(a[0], b[0]))
    y_ov = max(0, min(a[3], b[3]) - max(a[1], b[1]))
    return x_ov * y_ov


def main():
    if not PPTX_PATH.exists():
        print(f"ERROR: Not found: {PPTX_PATH}")
        sys.exit(1)

    prs = Presentation(str(PPTX_PATH))
    sw, sh_slide = prs.slide_width, prs.slide_height
    issues_by_slide = {}

    for idx, slide in enumerate(prs.slides, 1):
        issues = []
        boxes = []
        fonts = set()
        total_chars = 0

        for sh in slide.shapes:
            l, t, w, h = sh.left, sh.top, sh.width, sh.height
            if l < -TOL or t < -TOL or l + w > sw + TOL or t + h > sh_slide + TOL:
                issues.append(f"OOB: '{sh.name}' exceeds slide bounds")

            is_content = False
            if sh.shape_type.name == "PICTURE":
                is_content = True
                if w < 0.8 * EMU_PER_INCH or h < 0.8 * EMU_PER_INCH:
                    issues.append(f"TINY_IMG: '{sh.name}' ({w/EMU_PER_INCH:.2f}x{h/EMU_PER_INCH:.2f}\")")
                try:
                    from PIL import Image
                    im = Image.open(io.BytesIO(sh.image.blob))
                    nat_r = im.width / max(im.height, 1)
                    sh_r = w / max(h, 1)
                    if abs(nat_r - sh_r) / nat_r > 0.12:
                        issues.append(f"DISTORTED_IMG: '{sh.name}' ratio {sh_r:.2f} vs native {nat_r:.2f}")
                except Exception:
                    pass
            elif sh.has_text_frame:
                txt = sh.text_frame.text.strip()
                if txt:
                    is_content = True
                    total_chars += len(txt)
                    for p in sh.text_frame.paragraphs:
                        for r in p.runs:
                            if r.font.name:
                                fonts.add(r.font.name)
                            if r.font.size and r.font.size.pt < 12:
                                issues.append(f"SMALL_FONT: '{sh.name}' {r.font.size.pt:.1f}pt")

            if is_content and w > 0 and h > 0:
                boxes.append((sh.name, (l, t, l + w, t + h), w * h))

        for i in range(len(boxes)):
            for j in range(i + 1, len(boxes)):
                n1, b1, a1 = boxes[i]
                n2, b2, a2 = boxes[j]
                ov = overlap_area(b1, b2)
                if ov > 0.15 * min(a1, a2):
                    issues.append(f"OVERLAP: '{n1}' & '{n2}'")

        if len(fonts) > 3:
            issues.append(f"MANY_FONTS: {sorted(fonts)}")
        if total_chars > 900:
            issues.append(f"DENSE_TEXT: {total_chars} chars")

        if issues:
            # deduplicate while preserving order
            issues_by_slide[idx] = list(dict.fromkeys(issues))

    print(f"REVIEW: {len(prs.slides)} slides checked, {len(issues_by_slide)} slides with issues.")
    for s_idx, iss in issues_by_slide.items():
        print(f"Slide {s_idx}: " + " ; ".join(iss))


if __name__ == "__main__":
    main()
