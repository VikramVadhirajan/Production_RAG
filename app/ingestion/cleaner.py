import re

from langchain_core.documents import Document


class DocumentCleaner:
    """
    Cleans LangChain Document objects.
    """

    def clean_documents(
        self,
        documents: list[Document]
    ) -> list[Document]:

        cleaned_documents = []

        for doc in documents:

            cleaned_text = self.clean_text(
                doc.page_content
            )

            if cleaned_text:

                cleaned_documents.append(
                    Document(
                        page_content=cleaned_text,
                        metadata=doc.metadata
                    )
                )

        return cleaned_documents

    @staticmethod
    def clean_text(text: str) -> str:

        # Remove excessive whitespace
        text = re.sub(r"\s+", " ", text)

        # Remove repeated empty lines
        text = re.sub(r"\n+", "\n", text)

        # Remove null characters
        text = text.replace("\x00", "")

        # Trim
        text = text.strip()

        return text