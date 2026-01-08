from domain.ports import VectorStorePort, LLMServicePort
from domain.models import GeneratedAnswer

class QueryKnowledgeBaseUseCase:
    """
    Responsabilidad: Pipeline RAG (Retrieve -> Augment -> Generate).
    """
    def __init__(self, vector_store: VectorStorePort, llm_service: LLMServicePort):
        self.vector_store = vector_store
        self.llm_service = llm_service

    async def execute(self, query: str) -> GeneratedAnswer:
        # 1. Embed query
        query_vec = await self.llm_service.get_embedding(query)
        
        # 2. Retrieve relevant chunks
        results = await self.vector_store.search(query_vec, limit=5)
        
        # Filtrar por score threshold.
        relevant_chunks = [r.chunk for r in results if r.score > 0.35] # Threshold

        if not relevant_chunks:
            return GeneratedAnswer(answer="No encontré información relevante en la base de conocimientos.", sources=[])

        # 3. Generate Answer
        answer_text = await self.llm_service.generate_response(query, relevant_chunks)
        
        # 4. Extract unique sources
        sources = list(set(c.source_id for c in relevant_chunks))
        
        return GeneratedAnswer(answer=answer_text, sources=sources)