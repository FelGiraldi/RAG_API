from dataclasses import dataclass, field
from typing import List, Optional
from uuid import uuid4

@dataclass
class DocumentChunk:
    """Representa un fragmento de conocimiento indexable."""
    content: str
    source_id: str
    chunk_index: int
    embedding: Optional[List[float]] = None
    id: str = field(default_factory=lambda: str(uuid4()))

@dataclass
class SearchResult:
    chunk: DocumentChunk
    score: float

@dataclass
class GeneratedAnswer:
    answer: str
    sources: List[str]  # Lista de nombres de archivos o IDs