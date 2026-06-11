# Production RAG Architecture

## Components

- FastAPI
- LangGraph
- OpenAI
- Qdrant
- PostgreSQL
- Redis
- LangFuse
- RAGAS

## Retrieval Flow

User Query
→ Guardrails
→ Embedding
→ Hybrid Search
→ Reranking
→ Context Builder
→ LLM
→ Validation
→ Response