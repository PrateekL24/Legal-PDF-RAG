from typing import List

from src.reranker import RerankedChunk

TOP_N = 10
MAX_CONTEXT_CHARS = 12000


def _merge_consecutive_pages(chunks: List[RerankedChunk]):
    if not chunks:
        return []

    sorted_chunks = sorted(chunks, key=lambda c: c.page)

    merged_groups = []
    current_group = [sorted_chunks[0]]

    for chunk in sorted_chunks[1:]:
        last_page = current_group[-1].page
        if chunk.page == last_page or chunk.page == last_page + 1:
            current_group.append(chunk)
        else:
            merged_groups.append(current_group)
            current_group = [chunk]

    merged_groups.append(current_group)
    return merged_groups


def build_context(reranked_chunks: List[RerankedChunk]) -> str:
    if not reranked_chunks:
        return ""

    top_chunks = reranked_chunks[:TOP_N]

    seen_chunk_ids = set()
    deduped_chunks = []
    for chunk in top_chunks:
        if chunk.chunk_id in seen_chunk_ids:
            continue
        seen_chunk_ids.add(chunk.chunk_id)
        deduped_chunks.append(chunk)

    seen_pages = set()
    page_deduped_chunks = []
    for chunk in deduped_chunks:
        if chunk.page in seen_pages:
            continue
        seen_pages.add(chunk.page)
        page_deduped_chunks.append(chunk)

    merged_groups = _merge_consecutive_pages(page_deduped_chunks)

    context_parts = []
    total_chars = 0

    for group in merged_groups:
        pages = [c.page for c in group]
        page_range = f"{pages[0]}-{pages[-1]}" if len(pages) > 1 else f"{pages[0]}"
        document = group[0].document
        sections = sorted(set(c.section for c in group))
        section_str = ", ".join(sections)

        combined_text = "\n\n".join(c.text for c in group)

        block = (
            f"Document : {document}\n"
            f"Pages : {page_range}\n"
            f"Section : {section_str}\n\n"
            f"{combined_text}\n"
            f"\n{'=' * 80}\n\n"
        )

        if total_chars + len(block) > MAX_CONTEXT_CHARS:
            remaining = MAX_CONTEXT_CHARS - total_chars
            if remaining > 0:
                context_parts.append(block[:remaining])
                total_chars += remaining
            break

        context_parts.append(block)
        total_chars += len(block)

    return "".join(context_parts)