"""Read PDFs page by page: check text quality, extract text, or render pages as images.

    python tools/pdf_pages.py "file.pdf" --info
    python tools/pdf_pages.py "file.pdf" --text --pages 1-20
    python tools/pdf_pages.py "file.pdf" --images --pages 1-16 --grid 2

Images go to .cache/pdf/, as sheets of grid x grid pages. Needs PyMuPDF: pip install pymupdf
"""
import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def parse_pages(spec, count):
    """'1-3,7' -> zero-based page indexes, limited to the pages that exist."""
    if not spec:
        return list(range(count))
    pages = []
    for part in spec.split(","):
        first, _, last = part.strip().partition("-")
        pages.extend(range(int(first), int(last or first) + 1))
    return [p - 1 for p in pages if 1 <= p <= count]


def main():
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument("pdf", type=Path)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--info", action="store_true", help="page count and text per page")
    mode.add_argument("--text", action="store_true", help="print the text layer")
    mode.add_argument("--images", action="store_true", help="render pages to PNG sheets")
    parser.add_argument("--pages", help="e.g. 1-20 or 3,5,8-10 (default: all)")
    parser.add_argument("--grid", type=int, default=2, help="pages per row and column (default: 2)")
    parser.add_argument("--width", type=int, default=800, help="pixels per page (default: 800)")
    parser.add_argument("--out", type=Path, help="output folder for images")
    args = parser.parse_args()
    if args.grid < 1 or args.width < 1:
        parser.error("--grid and --width must be at least 1")

    try:
        import pymupdf
    except ImportError:
        sys.exit("PyMuPDF is missing. Install it with: pip install pymupdf")

    # Windows consoles often can't print math symbols in their default encoding.
    sys.stdout.reconfigure(encoding="utf-8")

    if not args.pdf.is_file():
        sys.exit(f"File not found: {args.pdf}")
    doc = pymupdf.open(args.pdf)
    try:
        pages = parse_pages(args.pages, doc.page_count)
    except ValueError:
        parser.error("--pages must look like 1-20 or 3,5,8-10")
    if not pages:
        sys.exit(f"No such pages: the file has {doc.page_count}")

    if args.info:
        chars = [len(doc[p].get_text().strip()) for p in pages]
        empty = sum(c < 20 for c in chars)
        print(f"{doc.page_count} pages, checked {len(pages)}")
        print(f"average {sum(chars) // len(chars)} characters per page, {empty} pages with almost no text")
        if empty > len(pages) / 2:
            print("Mostly images: probably scanned or handwritten, use --images")
        else:
            print("Has a text layer. Check a few pages for garbled formulas before relying on it.")
        toc = doc.get_toc()
        if toc:
            print("\nTable of contents:")
            for level, title, page in toc[:150]:
                print(f"{'  ' * (level - 1)}{title} (PDF p.{page})")
    elif args.text:
        for p in pages:
            print(f"\n--- PDF p.{p + 1} ---\n{doc[p].get_text().strip()}")
    else:
        out = args.out or ROOT / ".cache" / "pdf" / args.pdf.stem
        out.mkdir(parents=True, exist_ok=True)
        size = args.grid**2
        for start in range(0, len(pages), size):
            group = pages[start : start + size]
            cell_w = args.width
            cell_h = max(cell_w * doc[p].rect.height / doc[p].rect.width for p in group)
            columns = min(args.grid, len(group))
            rows = -(-len(group) // args.grid)
            sheet_doc = pymupdf.open()
            sheet = sheet_doc.new_page(width=cell_w * columns, height=cell_h * rows)
            for i, p in enumerate(group):
                x, y = (i % args.grid) * cell_w, (i // args.grid) * cell_h
                # Render to pixels first, so handwritten annotations are included.
                image = doc[p].get_pixmap(matrix=pymupdf.Matrix(*[cell_w / doc[p].rect.width] * 2))
                sheet.insert_image(pymupdf.Rect(x, y, x + cell_w, y + cell_h), pixmap=image)
            name = out / f"p{group[0] + 1:04d}-{group[-1] + 1:04d}.png"
            sheet.get_pixmap().save(name)
            print(name)


if __name__ == "__main__":
    main()
