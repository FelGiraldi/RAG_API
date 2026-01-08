from domain.ports import VectorStorePort, LLMServicePort
from domain.models import DocumentChunk

class IngestDocumentUseCase:
    """
    Responsabilidad: Transformar texto crudo en vectores almacenables.
    Estrategia: Sliding Window chunking para preservar contexto en bordes.
    """
    def __init__(self, vector_store: VectorStorePort, llm_service: LLMServicePort):
        self.vector_store = vector_store
        self.llm_service = llm_service

    def _chunk_text(self, text: str, chunk_size: int = 500, overlap: int = 50) -> List[str]:
        # Implementación simple. En prod tiktoken o langchain splitters
        return [text[i:i+chunk_size] for i in range(0, len(text), chunk_size - overlap)]

    async def execute(self, filename: str, content: str) -> int:
        text_chunks = self._chunk_text(content)
        domain_chunks = []

        for idx, text in enumerate(text_chunks):
            embedding = await self.llm_service.get_embedding(text)
            domain_chunks.append(
                DocumentChunk(
                    content=text,
                    source_id=filename,
                    chunk_index=idx,
                    embedding=embedding
                )
            )
        
        await self.vector_store.upsert(domain_chunks)
        return len(domain_chunks)