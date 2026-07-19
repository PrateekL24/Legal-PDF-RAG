import json
from langchain_text_splitters import RecursiveCharacterTextSplitter
from src.config.settings import settings
import re


INPUT_FOLDER = settings.PROCESSED_FOLDER
OUTPUT_FOLDER = settings.PROCESSED_FOLDER

CHUNK_SIZE = settings.CHUNK_SIZE
CHUNK_OVERLAP = settings.CHUNK_OVERLAP


def create_chunks(text):

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
        separators=[
            "\n\n",
            "\n",
            ". ",
            " ",
            ""
        ]
    )

    return splitter.split_text(text)

def create_structure_chunks(page):

    text = page["text"]

    pattern = r"(PART\s+[A-Z])"

    matches = list(re.finditer(pattern, text, re.IGNORECASE))

    if not matches:
        return create_chunks(text)

    chunks = []

    for i, match in enumerate(matches):

        start = match.start()

        if i + 1 < len(matches):
            end = matches[i + 1].start()
        else:
            end = len(text)

        section_text = text[start:end]

        chunks.extend(create_chunks(section_text))

    return chunks

def adaptive_chunk(page):

    text = page["text"].upper()

    structure_keywords = [
        "PART ",
        "CHAPTER",
        "SECTION",
        "ARTICLE"
    ]

    has_structure = any(
        keyword in text
        for keyword in structure_keywords
    )

    if has_structure:
        return create_structure_chunks(page)

    return create_chunks(page["text"])

def chunk_document(json_file):

    with open(json_file, "r", encoding="utf-8") as f:
        document = json.load(f)

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
        separators=[
            "\n\n",
            "\n",
            ". ",
            " ",
            ""
        ]
    )

    all_chunks = []

    chunk_id = 0

    for page in document["pages"]:

        page_chunks = adaptive_chunk(page)

        for chunk in page_chunks:

            all_chunks.append(
    {
        "chunk_id": chunk_id,
        "document": document["document_name"],
        "page": page["page"],
        "total_pages": document["total_pages"],
        "page_ratio": round(page["page"] / document["total_pages"], 4),
        "section": page["section"],
        "chunk_size": len(chunk),
        "text": chunk
    }
)

            chunk_id += 1

    output_file = OUTPUT_FOLDER / f"{document['document_name']}_chunks.json"

    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(all_chunks, f, indent=4, ensure_ascii=False)

    print(f"Chunks Created : {len(all_chunks)}")
    print(f"Saved : {output_file}")


def main():

    json_files = [
        f for f in INPUT_FOLDER.glob("*.json")
        if not f.name.endswith("_chunks.json")
    ]

    if not json_files:
        print("No processed JSON found.")
        return

    for file in json_files:
        chunk_document(file)


if __name__ == "__main__":
    main()
