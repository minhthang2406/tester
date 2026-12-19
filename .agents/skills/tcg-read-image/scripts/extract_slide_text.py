#!/usr/bin/env python3
"""Extract concise slide text from slide_full.pptx and list files in images/."""
import sys
from pathlib import Path
from pptx import Presentation

PPTX_PATH = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("./claude_docs/tcg/slide_full.pptx")
IMG_DIR = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("./claude_docs/tcg/images")
IMG_EXTS = {".png", ".jpg", ".jpeg", ".webp", ".bmp", ".gif"}


def main():
    if IMG_DIR.exists():
        imgs = sorted(
            f.name for f in IMG_DIR.iterdir()
            if f.is_file() and not f.name.startswith(("~$", ".")) and f.suffix.lower() in IMG_EXTS
        )
    else:
        imgs = []
    print(f"IMAGES ({len(imgs)}): {', '.join(imgs) if imgs else 'NONE'}")

    if not PPTX_PATH.exists():
        print(f"ERROR: Not found: {PPTX_PATH}")
        sys.exit(1)

    prs = Presentation(str(PPTX_PATH))
    print(f"SLIDES ({len(prs.slides)}):")
    for idx, slide in enumerate(prs.slides, 1):
        texts = []
        pic_count = 0
        for sh in slide.shapes:
            if sh.shape_type.name == "PICTURE":
                pic_count += 1
            elif sh.has_text_frame:
                t = " ".join(sh.text_frame.text.split())
                if t:
                    texts.append(t)
        summary = " | ".join(texts)[:220]
        print(f"- Slide {idx} [pics={pic_count}]: {summary}")


if __name__ == "__main__":
    main()
