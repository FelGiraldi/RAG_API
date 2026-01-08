from fastapi import APIRouter, UploadFile, File, HTTPException, Depends
from pydantic import BaseModel
from typing import List

from application.ingestion_service import IngestDocumentUseCase
from application.rag_service import QueryKnowledgeBaseUseCase
from infrastructure.parsers import DocumentParser

router = APIRouter()

class QueryRequest(BaseModel):
    text: str

class QueryResponse(BaseModel):
    answer: str
    citations: List[str]

# Stubs para inyección
async def get_ingest_use_case_stub(): raise NotImplementedError()
async def get_query_use_case_stub(): raise NotImplementedError()

@router.post("/ingest")
async def ingest_document(
    file: UploadFile = File(...),
    use_case: IngestDocumentUseCase = Depends(get_ingest_use_case_stub) 
):
    # Validar extensión
    allowed_exts = ["txt", "md", "pdf", "docx"]
    ext = file.filename.split('.')[-1].lower()
    
    if ext not in allowed_exts:
        raise HTTPException(status_code=400, detail=f"Extensión no soportada. Use: {allowed_exts}")

    content_bytes = await file.read()
    
    try:
        # Extraer texto según formato
        text_content = DocumentParser.extract_text(file.filename, content_bytes)
        
        # Pasar texto limpio al caso de uso
        count = await use_case.execute(file.filename, text_content)
        return {"status": "success", "chunks_processed": count}
        
    except ValueError as ve:
        raise HTTPException(status_code=400, detail=str(ve))
    except Exception as e:
        print(f"Server Error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/query", response_model=QueryResponse)
async def query_knowledge_base(
    request: QueryRequest,
    use_case: QueryKnowledgeBaseUseCase = Depends(get_query_use_case_stub)
):
    result = await use_case.execute(request.text)
    return QueryResponse(answer=result.answer, citations=result.sources)