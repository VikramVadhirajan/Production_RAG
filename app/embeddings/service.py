from sentence_transformers import (
    SentenceTransformer
)

from langchain_core.documents import (
    Document
)

from app.embeddings.models import (
    EMBEDDING_MODEL
)


class EmbeddingService:

    def __init__(self):

        self.model = SentenceTransformer(
            EMBEDDING_MODEL
        )

    def embed_text(
        self,
        text: str
    ) -> list[float]:

        return self.model.encode(
            text,
            normalize_embeddings=True
        ).tolist()

    def embed_documents(
        self,
        chunks: list[Document]
    ) -> list[dict]:

        embedded_chunks = []

        for chunk in chunks:

            vector = self.embed_text(
                chunk.page_content
            )

            embedded_chunks.append(
                {
                    "text":
                        chunk.page_content,
                    "vector":
                        vector,
                    "metadata":
                        chunk.metadata,
                }
            )

        return embedded_chunks