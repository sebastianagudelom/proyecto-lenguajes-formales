"""
Módulo de Utilidades para Archivos
===================================

Funciones de utilidad para procesar archivos de texto y PDF.

Autor: Sebastian Agudelo Y Nestor Castelblanco
"""

try:
    import fitz  # PyMuPDF
except ImportError:
    fitz = None


def extract_text_from_pdf(file_bytes: bytes) -> str:
    """
    Extrae texto de un archivo PDF usando PyMuPDF.
    
    Args:
        file_bytes (bytes): Contenido del archivo PDF en bytes
        
    Returns:
        str: Texto extraído del PDF
    """
    if fitz is None:
        return "Error: PyMuPDF no está instalado. Ejecuta 'pip install pymupdf'."
    
    text = ""
    try:
        with fitz.open(stream=file_bytes, filetype="pdf") as pdf:
            for page in pdf:
                text += page.get_text()
    except Exception as e:
        text = f"Error al leer PDF: {e}"
    
    return text
