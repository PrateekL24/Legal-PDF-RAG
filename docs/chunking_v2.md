# Adaptive Chunking V2

Input PDF
|
+--> Detect Structure
|
+--> Headings Found?
|
+---------+---------+
| |
Yes No
| |
Structure Chunker Fixed Chunker
| |
+---------+---------+
|
Final Chunks
|
Embeddings
|
Qdrant

## Structure Detection Rules

The chunker should automatically detect whether the PDF has structure.

A document is considered structured if it contains:

- PART
- CHAPTER
- SECTION
- ARTICLE
- APPENDIX
- ANNEXURE

If any of these headings are detected:
→ Use Structure Chunking

Otherwise:
→ Use Fixed Chunking (500 chars + overlap)

## V2 Goals

- One chunk should never contain two different sections.
- Preserve section boundaries.
- Work with both structured and plain PDFs.
- Keep metadata (page, section, page_ratio).
- No hardcoded logic for a specific PDF.

## Adaptive Chunking Algorithm

Step 1
Read one page.

↓

Step 2
Check for structural keywords:

- PART
- CHAPTER
- SECTION
- ARTICLE
- ANNEXURE
- APPENDIX

↓

Step 3

If structure exists:
Use Structure Chunker

Else:
Use Fixed Chunker

↓

Step 4

Generate chunks.

↓

Step 5

Attach metadata:

- document
- page
- section
- page_ratio
- chunk_id
- chunk_size

↓

Step 6

Save \*\_chunks.json
