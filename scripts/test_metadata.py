from app import IngestionPipeline, input_file_path

pipeline = IngestionPipeline()

chunks = pipeline.process_directory(
    input_file_path
)

print(f"Total Chunks: {len(chunks)}")

print("\nMetadata:\n")

for key, value in chunks[0].metadata.items():
    print(f"{key}: {value}")