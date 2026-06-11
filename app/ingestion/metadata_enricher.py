from datetime import datetime
from pathlib import Path
from uuid import uuid4

from langchain_core.documents import Document


class MetadataEnricher:

    def enrich(
        self,
        chunks: list[Document]
    ) -> list[Document]:

        document_mapping = {}

        enriched_chunks = []

        for index, chunk in enumerate(chunks):

            source = chunk.metadata.get(
                "source",
                "unknown"
            )

            if source not in document_mapping:
                document_mapping[source] = str(
                    uuid4()
                )

            document_id = document_mapping[source]

            document_name = (
                Path(source)
                .stem
            )

            chunk.metadata.update(
                {
                    "chunk_id": str(uuid4()),
                    "document_id": document_id,
                    "chunk_index": index,
                    "document_name": document_name,
                    "created_at": (
                        datetime.utcnow()
                        .isoformat()
                    ),
                    "version": "1.0",
                }
            )

            enriched_chunks.append(
                chunk
            )

        return enriched_chunks