from app.ingestion.pipeline import (
    IngestionPipeline
)
from app import input_file_path
from app.embeddings.service import (
    EmbeddingService
)

pipeline = IngestionPipeline()

chunks = pipeline.process_directory(
    input_file_path
)

embedding_service = (
    EmbeddingService()
)

embedded_chunks = (
    embedding_service.embed_documents(
        chunks[:2]
    )
)

print(
    f"Embedded {len(embedded_chunks)} chunks"
)

print(
    len(
        embedded_chunks[0]["vector"]
    )
)

print(
    embedded_chunks[0]["metadata"]
)

print(
    embedded_chunks[0]["text"]
)