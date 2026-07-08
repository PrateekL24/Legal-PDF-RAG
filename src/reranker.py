from sentence_transformers import CrossEncoder
from src.config.settings import settings

print("Loading Reranker...")

reranker = CrossEncoder(settings.RERANKER_MODEL)


def rerank(query, results):

    pairs = []

    for result in results:
        pairs.append([query, result.payload["text"]])

    scores = reranker.predict(pairs)

    reranked = []

    for score, result in zip(scores, results):
        reranked.append((score, result))

    reranked.sort(key=lambda x: x[0], reverse=True)

    return reranked