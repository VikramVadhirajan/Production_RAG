from langchain_core.documents import Document

doc = Document(
    page_content="Hello RAG",
    metadata={"source": "test"}
)

print(doc)