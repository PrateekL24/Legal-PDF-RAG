from sentence_transformers import SentenceTransformer
from qdrant_client import QdrantClient
from src.config.settings import settings
from src.reranker import rerank
from src.query_expander import expand_query

COLLECTION_NAME = settings.COLLECTION_NAME

print("Loading embedding model...")
model = SentenceTransformer(settings.EMBEDDING_MODEL)

client = QdrantClient(path=settings.QDRANT_PATH)

while True:

    query = input("\nAsk Question (exit to quit): ")

    if query.lower() == "exit":
        break

    expanded_query = expand_query(query)

    print(f"\nExpanded Query : {expanded_query}")

    query_vector = model.encode(expanded_query).tolist()

    results = client.query_points(
        collection_name=COLLECTION_NAME,
        query=query_vector,
        limit=20
    ).points

    results = rerank(query, results)

    print("\nTop 5 After Reranking\n")

    for i, (rerank_score, result) in enumerate(results[:5], start=1):

        print("=" * 100)
        print(f"Rank       : {i}")
        print(f"Score      : {result.score:.4f}")
        print(f"Document   : {result.payload['document']}")
        print(f"Page       : {result.payload['page']}")
        print(f"Section    : {result.payload['section']}")
        print(f"Chunk ID   : {result.payload['chunk_id']}")
        print(f"Chunk Size : {result.payload['chunk_size']}")
        print("-" * 100)
        print(result.payload["text"][:700])
        print(f"Rerank Score : {rerank_score:.4f}")
        print(f"Qdrant Score : {result.score:.4f}")
        print()
