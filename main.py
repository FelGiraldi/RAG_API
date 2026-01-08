import os
from fastapi import FastAPI
from dotenv import load_dotenv

from infrastructure.lancedb_adapter import LanceDBAdapter
from infrastructure.gemini_adapter import GeminiService 
from application.ingestion_service import IngestDocumentUseCase
from application.rag_service import QueryKnowledgeBaseUseCase
from interface.api import router as api_router

# Importación de los stubs para sobrescribirlos
from interface.api import get_ingest_use_case_stub, get_query_use_case_stub

load_dotenv()
GOOGLE_KEY = os.getenv("GOOGLE_API_KEY")

if not GOOGLE_KEY:
    raise RuntimeError("GOOGLE_API_KEY is missing in environment")

# Inicialización de infraestructura
vector_db = LanceDBAdapter() 
llm_svc = GeminiService(api_key=GOOGLE_KEY)

# Proveedores
def get_ingest_use_case_impl() -> IngestDocumentUseCase:
    return IngestDocumentUseCase(vector_db, llm_svc)

def get_query_use_case_impl() -> QueryKnowledgeBaseUseCase:
    return QueryKnowledgeBaseUseCase(vector_db, llm_svc)

app = FastAPI(title="Clean RAG API (Gemini V1)", version="1.0.0")

app.include_router(api_router)

# --- WIRING (Inyección de Dependencias) ---
# Se reemplaza el Stub por la Implementación.
app.dependency_overrides[get_ingest_use_case_stub] = get_ingest_use_case_impl
app.dependency_overrides[get_query_use_case_stub] = get_query_use_case_impl

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)