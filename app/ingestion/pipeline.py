from app.ingestion.loader import DocumentLoader
from app.ingestion.cleaner import DocumentCleaner
from app.ingestion.chunker import DocumentChunker
from app.ingestion.metadata_enricher import MetadataEnricher


class IngestionPipeline:

    def __init__(self):

        self.loader = DocumentLoader()
        self.cleaner = DocumentCleaner()
        self.chunker = DocumentChunker()
        self.enricher = MetadataEnricher()

    def process_directory(
        self,
        directory_path: str
    ):

        documents = self.loader.load_directory(
            directory_path
        )

        documents = self.cleaner.clean_documents(
            documents
        )

        chunks = self.chunker.chunk_documents(
            documents
        )

        chunks = self.enricher.enrich(
            chunks
        )

        return chunks