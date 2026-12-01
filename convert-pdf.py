#!/usr/bin/env python3
"""Convert PDF files to Markdown using docling."""

import sys
from pathlib import Path
from docling.document_converter import DocumentConverter


def convert_pdf(pdf_path: str) -> None:
    pdf = Path(pdf_path).resolve()
    if not pdf.exists():
        print(f"File tidak ditemukan: {pdf}")
        sys.exit(1)
    if pdf.suffix.lower() != ".pdf":
        print(f"Bukan file PDF: {pdf}")
        sys.exit(1)

    output_dir = Path("/home/bethapup/Documents/Catatan_Kampus")
    output_file = output_dir / (pdf.stem + ".md")

    print(f"Mengonversi: {pdf.name} ...")
    converter = DocumentConverter()
    result = converter.convert(str(pdf))
    markdown = result.document.export_to_markdown()

    output_file.write_text(markdown, encoding="utf-8")
    print(f"Selesai: {output_file}")


def main() -> None:
    if len(sys.argv) < 2:
        print("Penggunaan: python convert-pdf.py <file.pdf> [file2.pdf ...]")
        sys.exit(1)

    for arg in sys.argv[1:]:
        convert_pdf(arg)


if __name__ == "__main__":
    main()
