"""Extract structured text and metadata from FRA343 lecture slides (Pages 1-113)."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import pymupdf


def detect_slide_title(page: pymupdf.Page, fallback_lines: list[str]) -> str:
    """Detect slide title using largest font span, falling back to first meaningful line."""
    best_text = ""
    best_size = 0.0
    blocks = page.get_text("dict").get("blocks", [])
    for block in blocks:
        if block.get("type") != 0:
            continue
        for line in block.get("lines", []):
            spans = line.get("spans", [])
            if not spans:
                continue
            line_text = "".join(s.get("text", "") for s in spans).strip()
            if not line_text or line_text.isdigit():
                continue
            max_span_size = max(float(s.get("size", 0.0)) for s in spans)
            if max_span_size > best_size + 0.5:
                best_size = max_span_size
                best_text = line_text
            elif abs(max_span_size - best_size) <= 0.5 and best_text and len(best_text) < 80:
                if line_text not in best_text:
                    best_text = f"{best_text} {line_text}"

    if best_text:
        return best_text.strip()
    for ln in fallback_lines:
        if not ln.isdigit():
            return ln
    return "[Untitled Slide]"


def extract_slides(pdf_path: Path, start_page: int, end_page: int, out_dir: Path) -> None:
    doc = pymupdf.open(pdf_path)
    total_pages = len(doc)
    start_idx = max(0, start_page - 1)
    end_idx = min(total_pages, end_page)

    slides = []
    md_lines = [
        f"# FRA343 Basic ML — Extracted Slides (Pages {start_page}–{end_idx} of {total_pages})",
        "",
        f"> Source: `{pdf_path.as_posix()}`",
        "",
    ]

    for idx in range(start_idx, end_idx):
        page_num = idx + 1
        page = doc[idx]
        raw_text = page.get_text("text", sort=True)
        cleaned_lines = [ln.strip() for ln in raw_text.splitlines() if ln.strip()]
        title = detect_slide_title(page, cleaned_lines)
        images = page.get_images(full=True)

        slide_record = {
            "page": page_num,
            "title": title,
            "image_count": len(images),
            "text": "\n".join(cleaned_lines),
        }
        slides.append(slide_record)

        md_lines.append(f"## Page {page_num:03d} — {title}")
        if images:
            md_lines.append(f"*[Contains {len(images)} embedded image(s)/diagram(s)]*")
        md_lines.append("")
        md_lines.append("\n".join(cleaned_lines) if cleaned_lines else "*[No text]*")
        md_lines.append("")
        md_lines.append("---")
        md_lines.append("")

    doc.close()
    out_dir.mkdir(parents=True, exist_ok=True)

    json_path = out_dir / f"slides_p{start_page:03d}_p{end_idx:03d}.json"
    md_path = out_dir / f"slides_p{start_page:03d}_p{end_idx:03d}.md"

    json_path.write_text(json.dumps(slides, ensure_ascii=False, indent=2), encoding="utf-8")
    md_path.write_text("\n".join(md_lines), encoding="utf-8")

    print(f"Extracted {len(slides)} pages ({start_page}..{end_idx}) -> {json_path} and {md_path}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Extract FRA343 PDF slides.")
    parser.add_argument(
        "--pdf",
        type=Path,
        default=Path("class-slide/FRA343_BasicML -Student.pdf"),
        help="Path to PDF slide deck",
    )
    parser.add_argument("--start", type=int, default=1, help="1-indexed start page")
    parser.add_argument("--end", type=int, default=113, help="1-indexed end page (inclusive)")
    parser.add_argument("--out", type=Path, default=Path("extracted"), help="Output directory")
    args = parser.parse_args()

    extract_slides(args.pdf, args.start, args.end, args.out)


if __name__ == "__main__":
    main()
