import io
from pypdf import PdfReader
from docx import Document as DocxDocument

class DocumentParser:
    @staticmethod
    def extract_text(filename: str, content: bytes) -> str:
        """
        Detecta la extensión y extrae el texto usando la librería adecuada.
        """
        ext = filename.split('.')[-1].lower()
        
        try:
            if ext == 'txt' or ext == 'md':
                return content.decode('utf-8')
            
            elif ext == 'pdf':
                reader = PdfReader(io.BytesIO(content))
                text = []
                for page in reader.pages:
                    extracted = page.extract_text()
                    if extracted:
                        text.append(extracted)
                return "\n".join(text)
            
            elif ext == 'docx':
                doc = DocxDocument(io.BytesIO(content))
                return "\n".join([para.text for para in doc.paragraphs])
            
            else:
                raise ValueError(f"Formato no soportado: .{ext}")
                
        except Exception as e:
            raise ValueError(f"Error parseando {filename}: {str(e)}")