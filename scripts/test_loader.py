from app import DocumentLoader, IngestionPipeline, DocumentCleaner, input_file_path

loader = DocumentLoader()

documents = loader.load_directory(
    input_file_path
)

print(f"Loaded {len(documents)} documents")

print("\nSample Document:\n")

print(documents[0])

print("\nMetadata:\n")

print(documents[0].metadata)