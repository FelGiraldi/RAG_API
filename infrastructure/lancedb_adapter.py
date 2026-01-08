import lancedb
from typing import List
from domain.ports import VectorStorePort
from domain.models import DocumentChunk, SearchResult
import pandas as pd

class LanceDBAdapter(VectorStorePort):
    """
    Implementación local de Vector DB usando LanceDB.
    Decisión de diseño: Se utilizaLanceDB por su arquitectura serverless
    y almacenamiento en disco, ideal para evitar latencia de red en dev.
    """
    def __init__(self, uri: str = "data/lancedb", table_name: str = "knowledge_base"):
        self.db = lancedb.connect(uri)
        self.table_name = table_name
        self._init_table()

    def _init_table(self):
        # Esquema implícito al insertar la primera vez, 
        if self.table_name not in self.db.table_names():
            pass 

    async def upsert(self, chunks: List[DocumentChunk]) -> None:
        data = [
            {
                "id": c.id, 
                "vector": c.embedding, 
                "content": c.content, 
                "source_id": c.source_id,
                "chunk_index": c.chunk_index
            } 
            for c in chunks
        ]
        
        if self.table_name in self.db.table_names():
            tbl = self.db.open_table(self.table_name)
            tbl.add(data)
        else:
            self.db.create_table(self.table_name, data=data)

    async def search(self, query_embedding: List[float], limit: int = 5) -> List[SearchResult]:
        if self.table_name not in self.db.table_names():
            return []

        tbl = self.db.open_table(self.table_name)
        # LanceDB API de búsqueda métrica
        results = tbl.search(query_embedding).limit(limit).to_pandas()
        
        return [
            SearchResult(
                chunk=DocumentChunk(
                    id=row["id"],
                    content=row["content"],
                    source_id=row["source_id"],
                    chunk_index=row["chunk_index"]
                ),
                score=1.0 - row["_distance"]
            )
            for _, row in results.iterrows()
        ]