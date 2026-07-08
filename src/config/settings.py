from pathlib import Path

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    PDF_FOLDER: Path = Path("data/pdfs")
    PROCESSED_FOLDER: Path = Path("data/processed")

    QDRANT_PATH: str = "qdrant_db"
    COLLECTION_NAME: str = "legal_documents"

    EMBEDDING_MODEL: str = "BAAI/bge-small-en-v1.5"
    EMBEDDING_VECTOR_SIZE: int = 384

    RERANKER_MODEL: str = "cross-encoder/ms-marco-MiniLM-L-6-v2"

    OPENROUTER_API_KEY: str | None = None
    OPENROUTER_MODEL: str = "openrouter/free"

    CHUNK_SIZE: int = 1000
    CHUNK_OVERLAP: int = 200

    class Config:
        env_file = ".env"


settings = Settings()
