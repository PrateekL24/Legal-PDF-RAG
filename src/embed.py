import json
from sentence_transformers import SentenceTransformer
from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams, PointStruct
from src.config.settings import settings


CHUNK_FOLDER = settings.PROCESSED_FOLDER
COLLECTION_NAME = settings.COLLECTION_NAME

print("Loading embedding model...")
model = SentenceTransformer(settings.EMBEDDING_MODEL)

client = QdrantClient(path=settings.QDRANT_PATH)

collections = [c.name for c in client.get_collections().collections]

if COLLECTION_NAME not in collections:
    client.delete_collection(COLLECTION_NAME)
    client.create_collection(
        collection_name=COLLECTION_NAME,
        vectors_config=VectorParams(
            size=settings.EMBEDDING_VECTOR_SIZE,
            distance=Distance.COSINE
        )
    )

point_id = 0

chunk_files = list(CHUNK_FOLDER.glob("*_chunks.json"))

for chunk_file in chunk_files:

    print(f"\nProcessing {chunk_file.name}")

    with open(chunk_file, "r", encoding="utf-8") as f:
        chunks = json.load(f)

    points = []

    for chunk in chunks:

        vector = model.encode(chunk["text"]).tolist()

        points.append(
            PointStruct(
                id=point_id,
                vector=vector,
                payload={
                    "document": chunk["document"],
                    "page": chunk["page"],
                    "total_pages": chunk["total_pages"],
                    "page_ratio": chunk["page_ratio"],
                    "section": chunk["section"],
                    "chunk_id": chunk["chunk_id"],
                    "chunk_size": chunk["chunk_size"],
                    "text": chunk["text"]
                }
            )
        )

        point_id += 1

    client.upsert(
        collection_name=COLLECTION_NAME,
        points=points
    )

print("\nEmbedding Complete!")
print(f"Total Stored : {point_id}")
print("\nCreating BM25 Index...")

client.close()
