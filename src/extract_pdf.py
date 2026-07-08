from pathlib import Path
import json
import fitz
from src.config.settings import settings
from preprocessors.cleaner import clean_text
from metadata.metadata_extractor import extract_section

PDF_FOLDER = settings.PDF_FOLDER
OUTPUT_FOLDER = settings.PROCESSED_FOLDER


def extract_pdf(pdf_path: Path):

    print(f"\nReading: {pdf_path.name}")

    doc = fitz.open(pdf_path)

    pages = []

    for page_number, page in enumerate(doc, start=1):

        text = clean_text(page.get_text()).strip()

        # Skip empty pages
        if len(text) < 50:
            continue

        pages.append(
            {
                "page": page_number,
                "section": extract_section(text),
                "text": text
            }
        )

    output = {
        "document_name": pdf_path.stem,
        "total_pages": len(doc),
        "pages": pages
    }

    output_file = OUTPUT_FOLDER / f"{pdf_path.stem}.json"

    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(output, f, ensure_ascii=False, indent=4)

    print(f"Pages Extracted : {len(pages)}")
    print(f"Total PDF Pages : {len(doc)}")
    print(f"Saved : {output_file}")


def main():

    pdf_files = list(PDF_FOLDER.glob("*.pdf"))

    if not pdf_files:
        print("No PDF found!")
        return

    for pdf in pdf_files:
        extract_pdf(pdf)


if __name__ == "__main__":
    main()
