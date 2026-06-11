from app.ingestion.pipeline import IngestionPipeline

pipeline = IngestionPipeline()

chunks = pipeline.process_directory(
    "data/raw"
)

print(f"Total Chunks: {len(chunks)}")

print("\nFirst Chunk:\n")

print(chunks[0].page_content)

print("\nMetadata:\n")

print(chunks[0].metadata)