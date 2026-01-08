import streamlit as st
import requests

# Configuración
API_URL = "http://localhost:8000"
st.set_page_config(page_title="RAG Knowledge Base", layout="wide")

st.title("🧠 RAG Knowledge Base con Gemini")
st.caption("Arquitectura Limpia: FastAPI + LanceDB + Gemini + Streamlit")

# --- SIDEBAR: Ingestión de Documentos ---
with st.sidebar:
    st.header("📂 Ingestión de Conocimiento")
    uploaded_file = st.file_uploader("Sube documentos (TXT, MD, PDF, DOCX)", type=["txt", "md", "pdf", "docx"])
    
    if uploaded_file is not None:
        if st.button("Procesar e Indexar"):
            with st.spinner("Chunking y generando Embeddings..."):
                try:
                    files = {"file": (uploaded_file.name, uploaded_file, "text/plain")}
                    response = requests.post(f"{API_URL}/ingest", files=files)
                    
                    if response.status_code == 200:
                        data = response.json()
                        st.success(f"✅ Indexado! Chunks: {data['chunks_processed']}")
                    else:
                        st.error(f"Error {response.status_code}: {response.text}")
                except Exception as e:
                    st.error(f"Error de conexión: {e}")
    
    st.divider()
    st.info("Nota: Asegúrate de que el backend (main.py) esté corriendo en el puerto 8000.")

# --- MAIN AREA: Chat Interface ---

# Inicializar historial de chat si no existe
if "messages" not in st.session_state:
    st.session_state.messages = []

# Mostrar historial
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        # Si el mensaje es del asistente y tiene fuentes, mostrarlas
        if "sources" in message and message["sources"]:
            with st.expander("📚 Fuentes consultadas"):
                for src in message["sources"]:
                    st.markdown(f"- `{src}`")

# Input del usuario
if prompt := st.chat_input("Haz una pregunta sobre tus documentos..."):
    # 1. Mostrar mensaje del usuario
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # 2. Llamar al Backend
    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        message_placeholder.markdown("Thinking...")
        
        try:
            # Payload exactamente como lo espera QueryRequest en api.py
            payload = {"text": prompt} 
            resp = requests.post(f"{API_URL}/query", json=payload)
            
            if resp.status_code == 200:
                data = resp.json()
                answer = data["answer"]
                sources = data["citations"]
                
                # Actualizar UI
                message_placeholder.markdown(answer)
                if sources:
                    with st.expander("📚 Fuentes consultadas"):
                        for src in sources:
                            st.markdown(f"- `{src}`")
                
                # Guardar en historial
                st.session_state.messages.append({
                    "role": "assistant", 
                    "content": answer,
                    "sources": sources
                })
            else:
                message_placeholder.error(f"Error del servidor: {resp.text}")
        
        except Exception as e:
            message_placeholder.error(f"No se pudo conectar con el Backend. {e}")