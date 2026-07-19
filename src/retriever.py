import time

from sentence_transformers import SentenceTransformer
from qdrant_client import QdrantClient

from src.config.settings import settings
from src.reranker import rerank
from src.query_analyzer import analyze_query

model = SentenceTransformer(settings.EMBEDDING_MODEL)
client = QdrantClient(path=settings.QDRANT_PATH)


def retrieve(query):
    start_time = time.time()

    print("\n" + "=" * 80)
    print("RETRIEVAL DEBUG REPORT")
    print("=" * 80)
    print(f"\nQuestion:\n{query}")

    # -------------------------------
    # Query Analysis
    # -------------------------------
    analysis = analyze_query(query)
    print("\nQuery Analysis")
    print("-" * 80)
    print(analysis)

    # -------------------------------
    # Dense Retrieval
    # -------------------------------
    query_vector = model.encode(query).tolist()
    results = client.query_points(
        collection_name=settings.COLLECTION_NAME,
        query=query_vector,
        limit=100
    ).points

    print("\nDense Retrieval (Top 20)")
    print("-" * 80)
    for i, r in enumerate(results[:20], start=1):
        print(
            f"{i:2}. "
            f"Page: {r.payload['page']:>4} | "
            f"Score: {r.score:.4f} | "
            f"Section: {r.payload['section']}"
        )

    # -------------------------------
    # Metadata Filtering
    # -------------------------------
    if analysis["section_filter"]:
        filtered = [
            r for r in results
            if r.payload["section"] == analysis["section_filter"]
        ]
        print(f"\nApplied Section Filter: {analysis['section_filter']}")
        print(f"Remaining Results: {len(filtered)}")
        if filtered:
            results = filtered
        else:
            print("Filter produced zero results, falling back to unfiltered set")

    # -------------------------------
    # Section Boosting (informational sort only, real boost happens in reranker)
    # -------------------------------
    if analysis["boost_section"]:
        results.sort(
            key=lambda x: x.payload["section"] == analysis["boost_section"],
            reverse=True
        )
        print(f"\nApplied Section Boost (pre-sort): {analysis['boost_section']}")

    # -------------------------------
    # Reranking
    # -------------------------------
    reranked_results = rerank(query, results, analysis)

    print("\nAfter Reranking (Top 20)")
    print("-" * 80)
    for i, chunk in enumerate(reranked_results[:20], start=1):
        print(
            f"{i:2}. "
            f"Page: {chunk.page:>4} | "
            f"Combined: {chunk.combined_score:.4f} | "
            f"Dense: {chunk.dense_score:.4f} | "
            f"CE: {chunk.cross_encoder_score:.4f} | "
            f"MetaBonus: {chunk.metadata_bonus:.2f} | "
            f"Section: {chunk.section}"
        )

    elapsed = time.time() - start_time
    print("\n" + "-" * 80)
    print(f"Retrieved Chunks : {len(reranked_results)}")
    print(f"Retrieval Time   : {elapsed:.2f} sec")
    print("=" * 80)

    return reranked_results