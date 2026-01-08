from google import genai
from google.genai import types
from typing import List
from domain.ports import LLMServicePort
from domain.models import DocumentChunk
import asyncio

class GeminiService(LLMServicePort):
    def __init__(self, api_key: str, model_name: str = "gemini-2.0-flash"):
        self.client = genai.Client(api_key=api_key)
        
        self.model_candidates = [
            "gemini-2.0-flash",
            "gemini-2.5-flash",
            "gemini-2.0-flash-lite",
            "gemini-2.0-flash-exp"
        ]
        self.current_model = model_name
        self.embedding_model = "text-embedding-004"

    async def get_embedding(self, text: str) -> List[float]:
        try:
            response = await asyncio.to_thread(
                self.client.models.embed_content,
                model=self.embedding_model,
                contents=text,
                config=types.EmbedContentConfig(
                    task_type="RETRIEVAL_DOCUMENT"
                )
            )
            return response.embeddings[0].values
        except Exception as e:
            print(f"Error generando Embedding: {e}")
            raise e

    async def generate_response(self, query: str, context: List[DocumentChunk]) -> str:
        context_str = "\n\n".join([f"Source ({c.source_id}): {c.content}" for c in context])
        
        prompt = (
            "Eres un Asistente de Conocimiento experto. "
            "Tu tarea es responder a la consulta del usuario basándote ÚNICAMENTE en el contexto proporcionado abajo. "
            "Si la respuesta no se encuentra en el contexto, di honestamente que no tienes esa información. "
            "IMPORTANTE: "
            "1. Cita siempre el ID de la fuente (source_id) para respaldar tus afirmaciones. "
            "2. Responde SIEMPRE en el mismo idioma en que el usuario hizo la pregunta (si preguntan en español, responde en español). "
            "\n\n"
            f"Contexto:\n{context_str}\n\n"
            f"Consulta del usuario: {query}"
        )

        try:
            return await self._try_generate(self.current_model, prompt)
        except Exception:
            print(f"Modelo {self.current_model} falló. Buscando alternativas disponibles...")
            
            for candidate in self.model_candidates:
                if candidate == self.current_model: continue
                try:
                    print(f"Intentando con: {candidate}")
                    res = await self._try_generate(candidate, prompt)
                    print(f"¡Conectado exitosamente a {candidate}!")
                    self.current_model = candidate
                    return res
                except Exception as e:
                    print(f"Falló {candidate}: {e}")
                    continue
            
            raise RuntimeError("No se pudo conectar con ningún modelo de Gemini disponible.")

    async def _try_generate(self, model: str, prompt: str) -> str:
        response = await asyncio.to_thread(
            self.client.models.generate_content,
            model=model,
            contents=prompt
        )
        return response.text