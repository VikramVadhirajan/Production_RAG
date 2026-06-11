from pathlib import Path

from langchain_core.documents import Document
from langchain_community.document_loaders import (
    PyPDFLoader,
    TextLoader,
    Docx2txtLoader,
)


class DocumentLoader:
    """
    Loads documents and converts them into LangChain Document objects.
    """

    SUPPORTED_EXTENSIONS = {
        ".pdf": PyPDFLoader,
        ".txt": TextLoader,
        ".docx": Docx2txtLoader,
    }

    def load_document(self, file_path: str) -> list[Document]:
        """
        Load a single document.
        """

        path = Path(file_path)

        if not path.exists():
            raise FileNotFoundError(f"{file_path} not found")

        extension = path.suffix.lower()

        if extension not in self.SUPPORTED_EXTENSIONS:
            raise ValueError(
                f"Unsupported file type: {extension}"
            )

        loader_class = self.SUPPORTED_EXTENSIONS[extension]
        loader = loader_class(str(path))

        documents = loader.load()

        return documents

    def load_directory(
        self,
        directory_path: str,
    ) -> list[Document]:
        """
        Load all supported files in a directory.
        """

        all_documents = []

        for file_path in Path(directory_path).iterdir():

            if file_path.suffix.lower() in self.SUPPORTED_EXTENSIONS:

                documents = self.load_document(
                    str(file_path)
                )

                all_documents.extend(documents)
        
        return all_documents