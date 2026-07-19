from dataclasses import dataclass
from typing import Any, Optional

from sentence_transformers import CrossEncoder

from src.config.settings import settings

print("Loading Reranker...")
reranker = CrossEncoder(settings.RERANKER_MODEL)

DENSE_WEIGHT = 0.40
CROSS_ENCODER_WEIGHT = 0.50
METADATA_WEIGHT = 0.10


@dataclass
class RerankedChunk:
    combined_score: float
    final_score: float
    dense_score: float
    cross_encoder_score: float
    metadata_bonus: float
    point: Any
    text: str
    page: int
    section: str
    document: str
    chunk_id: str


def _normalize(scores):
    if not scores:
        return []
    min_score = min(scores)
    max_score = max(scores)
    if max_score == min_score:
        return [1.0 for _ in scores]
    return [(s - min_score) / (max_score - min_score) for s in scores]


def _compute_metadata_bonus(result, analysis: Optional[dict]):
    bonus = 0.0
    if analysis is None:
        return bonus
    section = result.payload.get("section")
    boost_section = analysis.get("boost_section")
    section_filter = analysis.get("section_filter")
    if boost_section and section == boost_section:
        bonus += 1.0
    if section_filter and section == section_filter:
        bonus += 1.0
    return bonus


def rerank(query, results, analysis: Optional[dict] = None):
    if not results:
        return []

    pairs = [[query, result.payload["text"]] for result in results]
    cross_encoder_scores_raw = reranker.predict(pairs)

    dense_scores_raw = [result.score for result in results]
    metadata_bonus_raw = [_compute_metadata_bonus(r, analysis) for r in results]

    dense_scores_norm = _normalize(dense_scores_raw)
    cross_encoder_scores_norm = _normalize(list(cross_encoder_scores_raw))
    metadata_bonus_norm = _normalize(metadata_bonus_raw)

    reranked = []
    for i, result in enumerate(results):
        dense_score = dense_scores_norm[i]
        cross_encoder_score = cross_encoder_scores_norm[i]
        metadata_bonus = metadata_bonus_norm[i]

        combined_score = (
            DENSE_WEIGHT * dense_score
            + CROSS_ENCODER_WEIGHT * cross_encoder_score
            + METADATA_WEIGHT * metadata_bonus
        )

        chunk = RerankedChunk(
            combined_score=combined_score,
            final_score=combined_score,
            dense_score=dense_score,
            cross_encoder_score=float(cross_encoder_scores_raw[i]),
            metadata_bonus=metadata_bonus_raw[i],
            point=result,
            text=result.payload["text"],
            page=result.payload["page"],
            section=result.payload["section"],
            document=result.payload["document"],
            chunk_id=result.payload["chunk_id"],
        )
        reranked.append(chunk)

    reranked.sort(key=lambda x: x.combined_score, reverse=True)
    return reranked