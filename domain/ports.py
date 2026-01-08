from abc import ABC, abstractmethod
from typing import List
from domain.models import DocumentChunk, SearchResult

class VectorStorePort(ABC):
    @abstractmethod
    async def upsert(self, chunks: List[DocumentChunk]) -> None:
        pass

    @abstractmethod
    async def search(self, query_embedding: List[float], limit: int = 5) -> List[SearchResult]:
        pass

class LLMServicePort(ABC):
    @abstractmethod
    async def get_embedding(self, text: str) -> List[float]:
        pass

    @abstractmethod
    async def generate_response(self, query: str, context: List[DocumentChunk]) -> str:
        pass