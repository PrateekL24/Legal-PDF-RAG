from sentence_transformers import SentenceTransformer
from qdrant_client import QdrantClient
from src.config.settings import settings
from src.reranker import rerank
from src.query_analyzer import analyze_query


model = SentenceTransformer(settings.EMBEDDING_MODEL)
client = QdrantClient(path=settings.QDRANT_PATH)


def retrieve(query):

    analysis = analyze_query(query)

    print(f"Analysis : {analysis}")

    query_vector = model.encode(query).tolist()

    results = client.query_points(
        collection_name=settings.COLLECTION_NAME,
        query=query_vector,
        limit=20
    ).points

    results = rerank(query, results)

    return results