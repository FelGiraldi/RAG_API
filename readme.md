# 🧠 RAG Knowledge Base API - Clean Architecture

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=flat-square&logo=python)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.109-green?style=flat-square&logo=fastapi)](https://fastapi.tiangolo.com)
[![Gemini](https://img.shields.io/badge/AI-Gemini%202.0-orange?style=flat-square&logo=google)](https://ai.google.dev)
[![LanceDB](https://img.shields.io/badge/VectorDB-LanceDB-red?style=flat-square)](https://lancedb.com)
[![Streamlit](https://img.shields.io/badge/Frontend-Streamlit-critical?style=flat-square&logo=streamlit)](https://streamlit.io)
[![Tests](https://img.shields.io/badge/Tests-pytest-critical?style=flat-square)](https://pytest.org)
[![License](https://img.shields.io/badge/License-MIT-black?style=flat-square)](LICENSE)

Un **sistema RAG (Retrieval-Augmented Generation)** completo construido bajo los principios de **Clean Architecture** y **SOLID**. Permite "chatear" inteligentemente con tus documentos (PDF, DOCX, TXT, MD) usando Gemini 2.0 de Google y LanceDB como base vectorial local, orquestado con FastAPI y Streamlit.

---

## 📋 Contenido

- [Características](#características)
- [Arquitectura del Sistema](#arquitectura-del-sistema)
- [Tech Stack](#tech-stack)
- [Inicio Rápido](#inicio-rápido)
- [Estructura del Proyecto](#estructura-del-proyecto)
- [Uso de la API](#uso-de-la-api)
- [Flujo de Procesamiento](#flujo-de-procesamiento)
- [Testing](#testing)
- [Solución de Problemas](#solución-de-problemas)
- [Roadmap](#roadmap)
- [Contribuir](#contribuir)

---

## ✨ Características

### 🏗️ Arquitectura Hexagonal/Clean
- Lógica de negocio totalmente desacoplada de frameworks
- Principios SOLID aplicados en cada capa
- Fácil de testear, mantener y extender
- Inversión de dependencias con contenedor DI

### 📄 Multi-Formato de Documentos
- Soporte nativo para: `.pdf`, `.docx`, `.txt`, `.md`
- Parsing inteligente con preservación de estructura
- Metadata automática (autor, fecha, título)
- Chunking optimizado para embeddings

### 🗄️ Vector Database Local
- **LanceDB** (serverless): Sin Docker pesado, sin configuración compleja
- Búsqueda semántica ultra-rápida (<100ms)
- Persistencia local en carpeta `data/`
- Escalable a millones de documentos

### 🤖 Powered by Google Gemini
- Integración con **Gemini 2.0 Flash** (última generación)
- Fallback automático a versiones anteriores
- API Key gratuita (100 req/min en free tier)
- Comprensión profunda de contexto

### 🔍 Citas de Fuentes
- Las respuestas incluyen referencias exactas
- Indica qué documento se usó
- Links a secciones específicas
- Trazabilidad completa

### 💻 Frontend Incluido
- **Streamlit**: Interfaz moderna lista para usar
- Chat interactivo con historial
- Carga de documentos drag-and-drop
- Visualización de embeddings

### ⚡ Resiliencia
- Sistema de reintentos automático
- Fallback entre modelos Gemini
- Manejo robusto de errores
- Connection pooling

---

## 🏗️ Arquitectura del Sistema

### Diagrama de Capas

```
┌─────────────────────────────────────────────────────────────┐
│              STREAMLIT UI (Frontend)                         │
│         Chat interactivo + Document Upload                  │
└────────────────────┬────────────────────────────────────────┘
                     │ HTTP Calls
                     ▼
┌─────────────────────────────────────────────────────────────┐
│             FASTAPI (Interface/Ports)                        │
│    /documents/upload, /chat, /search                        │
└────────┬──────────────────────┬──────────────────────┬──────┘
         │                      │                      │
         ▼                      ▼                      ▼
    ┌─────────┐         ┌──────────────┐      ┌──────────────┐
    │ Domain  │         │ Application  │      │Dependency    │
    │ (Rules) │         │ (Use Cases)  │      │Container (DI)│
    └─────────┘         └──────────────┘      └──────────────┘
         │
    ┌────┴──────────────────────────────────────────────┐
    │         Infrastructure (Adapters)                 │
    │                                                   │
    │  ┌─────────────┐  ┌──────────────┐  ┌─────────┐ │
    │  │ Gemini Adap │  │ LanceDB Adap │  │ Parsers │ │
    │  │  (LLM)      │  │(Vector DB)   │  │(PDFs...)│ │
    │  └─────────────┘  └──────────────┘  └─────────┘ │
    │                                                   │
    └───────────────────────────────────────────────────┘
```

### Principios de Diseño

**1. Clean Architecture (Capas Concéntricas)**
```
Domain → Application → Infrastructure → Interface
```
✅ Cada capa independiente  
✅ Fácil reemplazar componentes  
✅ Testing sin frameworks

**2. SOLID Principles**
- **S**ingle Responsibility: Cada clase hace una cosa
- **O**pen/Closed: Abierto a extensión, cerrado a modificación
- **L**iskov Substitution: Interfaces consistentes
- **I**nterface Segregation: Interfaces pequeñas y específicas
- **D**ependency Inversion: Depender de abstracciones

**3. Inversión de Dependencias**
```python
# ❌ Acoplado
class ChatUseCase:
    def __init__(self):
        self.llm = GeminiAdapter()  # Dependencia dura

# ✅ Desacoplado
class ChatUseCase:
    def __init__(self, llm: LLMPort):
        self.llm = llm  # Inyectada
```

---

## 🛠️ Tech Stack

| Componente | Tecnología | Versión | Propósito |
|-----------|-----------|---------|----------|
| **Framework Web** | FastAPI | 0.109+ | API REST asíncrona |
| **Frontend** | Streamlit | 1.28+ | UI interactiva |
| **LLM Provider** | Google Gemini | 2.0 | Generación de texto |
| **Vector DB** | LanceDB | 0.3+ | Búsqueda semántica |
| **Embeddings** | Google Embeddings | API | Vectorización de texto |
| **Document Parsing** | PyPDF2, python-docx | Latest | Extracción de contenido |
| **Testing** | pytest | 7.4+ | Tests automatizados |
| **Async** | asyncio | Built-in | Operaciones no bloqueantes |
| **Env Vars** | python-dotenv | 1.0+ | Configuración segura |
| **Type Hints** | Python | 3.10+ | Type safety |

---

## 🚀 Inicio Rápido

### Requisitos Previos

- **Python 3.10+** instalado ([Descargar](https://python.org))
- **Google API Key** (gratis en [aistudio.google.com](https://aistudio.google.com))
- **Git** para clonar el repositorio

### Pasos de Instalación

#### 1. Clonar el Repositorio

```bash
git clone https://github.com/felipegiraldi/rag-knowledge-base.git
cd rag-knowledge-base
```

#### 2. Crear Entorno Virtual

```bash
# Windows
python -m venv venv
.\venv\Scripts\activate

# Mac/Linux
python -m venv venv
source venv/bin/activate
```

#### 3. Instalar Dependencias

```bash
pip install -r requirements.txt
```

#### 4. Configurar Variables de Entorno

Crea un archivo `.env` en la raíz del proyecto:

```env
# Google AI Configuration
GOOGLE_API_KEY=tu_clave_api_aqui

# LanceDB Configuration
LANCEDB_PATH=./data

# Gemini Model Configuration
GEMINI_MODEL=gemini-2.0-flash
GEMINI_FALLBACK_MODELS=gemini-1.5-flash,gemini-1.5-pro

# API Configuration
API_PORT=8000
API_HOST=127.0.0.1
```

**Obtener tu Google API Key:**
1. Ve a [aistudio.google.com](https://aistudio.google.com)
2. Click en "Get API Key"
3. Crea una nueva API key (es gratis)
4. Cópiala en `.env`

#### 5. Ejecutar la Aplicación

**Terminal 1 - Backend:**
```bash
python main.py
```

Esperado:
```
INFO:     Uvicorn running on http://127.0.0.1:8000
INFO:     API docs available at http://127.0.0.1:8000/docs
```

**Terminal 2 - Frontend:**
```bash
streamlit run frontend/ui.py
```

Se abrirá automáticamente en tu navegador.

#### 6. Acceder a la Aplicación

| Servicio | URL | Descripción |
|----------|-----|-------------|
| **Frontend (Chat UI)** | [http://localhost:8501](http://localhost:8501) | Interfaz Streamlit |
| **API Docs (Swagger)** | [http://localhost:8000/docs](http://localhost:8000/docs) | Documentación interactiva |
| **API ReDoc** | [http://localhost:8000/redoc](http://localhost:8000/redoc) | Docs alternativo |

---

## 📂 Estructura del Proyecto

```
rag-knowledge-base/
│
├── domain/                          # 🟢 Capa de Dominio (Lógica Pura)
│   ├── entities/
│   │   ├── document.py              # Entity Document
│   │   ├── chunk.py                 # Entity Chunk
│   │   └── conversation.py          # Entity Conversation
│   ├── ports/                       # Abstracciones (Interfaces)
│   │   ├── llm_port.py              # Interfaz para LLM
│   │   ├── vector_db_port.py        # Interfaz para VectorDB
│   │   └── parser_port.py           # Interfaz para Parser
│   └── value_objects/
│       └── embedding.py             # Vector embedding
│
├── application/                     # 🟡 Capa de Aplicación (Casos de Uso)
│   ├── dtos/
│   │   ├── document_dto.py
│   │   ├── chat_dto.py
│   │   └── search_dto.py
│   └── services/
│       ├── document_service.py      # Ingesta y indexación
│       ├── chat_service.py          # RAG chat logic
│       └── search_service.py        # Búsqueda semántica
│
├── infrastructure/                  # 🔴 Capa de Infraestructura (Adapters)
│   ├── adapters/
│   │   ├── gemini_adapter.py        # Implementación: Google Gemini
│   │   ├── lancedb_adapter.py       # Implementación: LanceDB
│   │   └── google_embeddings.py     # Google Embeddings API
│   ├── parsers/
│   │   ├── pdf_parser.py            # Parser PDF
│   │   ├── docx_parser.py           # Parser DOCX
│   │   └── text_parser.py           # Parser TXT/MD
│   └── storage/
│       └── file_storage.py          # Almacenamiento local
│
├── interface/                       # 🟣 Capa de Interfaz (Controllers)
│   ├── api/
│   │   ├── v1/
│   │   │   └── endpoints/
│   │   │       ├── documents.py     # POST /documents/upload, GET /documents
│   │   │       └── chat.py          # POST /chat, GET /chat/history
│   │   └── schemas/
│   │       └── request_schemas.py   # Pydantic validators
│   └── dependencies.py              # Inyección de dependencias
│
├── frontend/                        # 🖥️ Frontend (Streamlit)
│   ├── ui.py                        # Aplicación principal
│   ├── pages/
│   │   ├── chat.py                  # Página de chat
│   │   └── documents.py             # Página de documentos
│   └── config.py                    # Configuración UI
│
├── container.py                     # ⚙️ Contenedor de DI
├── main.py                          # 🚀 Entry Point
├── requirements.txt                 # Dependencias Python
├── .env.example                     # Template de variables
├── README.md                        # Este archivo
└── LICENSE
```

---

## 🔄 Flujo de Procesamiento

### 1. Ingesta de Documento

```
Usuario sube archivo (PDF, DOCX, TXT)
    ↓
API valida extensión y tamaño
    ↓
Parser específico (PDFParser, DocxParser, etc)
    ↓
Extrae texto limpio + metadata
    ↓
Divide en chunks (500 tokens con overlap)
```

### 2. Vectorización

```
Cada chunk se envía a Google Embeddings API
    ↓
Se genera embedding (dimensión 768)
    ↓
Se almacena en LanceDB con metadata
    ↓
Índice listo para búsqueda semántica
```

### 3. Chat RAG

```
Usuario escribe pregunta
    ↓
Se vectoriza la pregunta (igual embedding)
    ↓
LanceDB busca chunks similares (top-5)
    ↓
Se construye prompt con contexto relevante
    ↓
Se envía a Gemini 2.0 para generación
    ↓
Se incluyen citas de fuentes en respuesta
    ↓
Se guarda en historial de conversación
```

### 4. Flujo Detallado de Búsqueda

```
┌─────────────────────┐
│ User Query          │
│ "¿Quién fue autor?"  │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│ Embeddings API      │
│ Vector Query        │
│ dim = 768           │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│ LanceDB Search      │
│ Similarity Score    │
│ Top-5 chunks       │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│ Context Assembly    │
│ Build System Prompt │
│ Add Retrieved Docs  │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│ Gemini 2.0 API      │
│ Generate Response   │
│ + Source Citations  │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│ User sees answer    │
│ with source refs    │
└─────────────────────┘
```

---

## 📡 Uso de la API

### Subir Documento

```bash
curl -X POST "http://localhost:8000/api/v1/documents/upload" \
  -H "Content-Type: multipart/form-data" \
  -F "file=@documento.pdf"
```

**Respuesta:**
```json
{
  "document_id": "doc_550e8400e29b41d4",
  "filename": "documento.pdf",
  "status": "INDEXED",
  "chunks_created": 45,
  "tokens_total": 22500,
  "message": "Documento indexado exitosamente"
}
```

### Listar Documentos

```bash
curl -X GET "http://localhost:8000/api/v1/documents"
```

**Respuesta:**
```json
{
  "documents": [
    {
      "id": "doc_550e8400e29b41d4",
      "filename": "documento.pdf",
      "uploaded_at": "2026-01-08T01:31:00Z",
      "chunks": 45,
      "size_mb": 2.5
    }
  ],
  "total": 1
}
```

### Chat RAG

```bash
curl -X POST "http://localhost:8000/api/v1/chat" \
  -H "Content-Type: application/json" \
  -d '{
    "message": "¿Cuáles son los puntos principales?",
    "document_id": "doc_550e8400e29b41d4",
    "conversation_id": "conv_123"
  }'
```

**Respuesta:**
```json
{
  "response": "Los puntos principales son...",
  "sources": [
    {
      "document": "documento.pdf",
      "chunk": 3,
      "relevance": 0.92,
      "text": "Fragmento citado..."
    }
  ],
  "tokens_used": 450,
  "latency_ms": 1200
}
```

### Búsqueda Semántica

```bash
curl -X POST "http://localhost:8000/api/v1/search" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "información sobre X",
    "top_k": 5
  }'
```

---

## 🧪 Testing

### Ejecutar Tests

```bash
# Todos los tests
pytest tests/ -v

# Con cobertura
pytest tests/ --cov=domain --cov=application --cov-report=html

# Solo tests de dominio
pytest tests/unit/domain/ -v
```

### Estructura de Tests

```bash
tests/
├── unit/                    # Tests de lógica pura
│   ├── domain/
│   │   └── test_entities.py
│   └── application/
│       └── test_services.py
├── integration/             # Tests de adapters
│   ├── test_gemini_adapter.py
│   └── test_lancedb_adapter.py
└── fixtures/
    └── sample_documents/    # Documentos de prueba
```

### Ejemplo de Test

```python
def test_document_chunking():
    """Verifica que el documento se divide correctamente"""
    parser = PDFParser()
    chunks = parser.parse("tests/fixtures/sample.pdf")
    
    assert len(chunks) > 0
    assert all(len(c.text) > 0 for c in chunks)
    assert all(hasattr(c, "page") for c in chunks)
```

---

## 🐛 Solución de Problemas

### Error: "Dataset not found" en LanceDB

**Causa:** Base de datos vectorial corrupta o incompatible

**Solución:**
```bash
# Borra la carpeta de datos y reinicia
rm -rf data/
python main.py
```

### Error: "Invalid API Key" de Gemini

**Causa:** API Key incorrecta o expirada

**Solución:**
1. Verifica tu `.env` tiene la key correcta
2. Genera una nueva en [aistudio.google.com](https://aistudio.google.com)
3. El sistema intentará rotar automáticamente entre modelos fallback

### Error: "Rate limit exceeded"

**Causa:** Superaste límite de free tier (100 req/min)

**Solución:**
- Espera unos minutos
- Implementa rate limiting local
- Considera modelo Pro de Google

### Embeddings lentos

**Causa:** Red lenta o Google Embeddings API congestionada

**Solución:**
- Los embeddings se cachean automáticamente
- Intenta de nuevo en otro momento
- Considera descargar modelos locales (gte-small)

---

### MVP (Actual) ✅
- ✅ Clean Architecture implementada
- ✅ Soporte PDF, DOCX, TXT, MD
- ✅ RAG con Gemini 2.0
- ✅ Streamlit UI
- ✅ Búsqueda semántica con LanceDB

---


### Guía de Estilo
- Code: PEP8 (verifica con `black` y `flake8`)
- Tests: >80% coverage obligatorio
- Commits: Prefix con `Add:`, `Fix:`, `Refactor:`, `Docs:`
- Docstrings: Google style

---

## 📊 Métricas de Performance

### Esperadas

| Métrica | Valor | Nota |
|---------|-------|------|
| **Latencia Embedding** | <500ms | Por chunk |
| **Latencia Búsqueda (LanceDB)** | <100ms | Top-5 chunks |
| **Latencia Gemini** | 1-3s | Generación texto |
| **Total E2E** | 2-4s | Embedding + Search + LLM |
| **Throughput** | 100+ queries/min | Local |
| **Test Coverage** | >80% | Del código domain+app |

---

## 📜 Licencia

MIT © 2025 Felipe Giraldi

---

## 🔗 Links Útiles

- **Google AI Studio:** https://aistudio.google.com
- **Google Gemini API:** https://ai.google.dev
- **LanceDB Docs:** https://docs.lancedb.com
- **FastAPI Docs:** https://fastapi.tiangolo.com
- **Streamlit Docs:** https://docs.streamlit.io
- **Clean Architecture:** https://blog.cleancoder.com/uncle-bob/2012/08/13/the-clean-architecture.html
- **SOLID Principles:** https://en.wikipedia.org/wiki/SOLID

---


- 📧 Email: felipegiraldiv@gmail.com
- 🔗 LinkedIn: https://linkedin.com/in/felipe-giraldi-1a8264314

---

**Built  by Felipe Giraldi** | Santiago, Chile 🇨🇱

Para demostración educativa de principios de **Clean Architecture** y **Sistemas RAG**.

