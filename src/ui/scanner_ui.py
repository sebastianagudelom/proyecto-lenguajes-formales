"""
Módulo de Interfaz - Escáner de Texto
======================================

Interfaz Streamlit para el modo de escaneo de texto.
Implementa análisis léxico de documentos.

Autor: Sebastian Agudelo Y Nestor Castelblanco
"""

import streamlit as st
import pandas as pd

from src.patterns.pattern_scanner import scan_text_for_patterns
from src.utils.file_utils import extract_text_from_pdf


def render_scanner_mode(patterns):
    """
    Renderiza la interfaz del escáner de texto.
    
    Args:
        patterns: Lista de patrones compilados
    """
    st.header("📄 Escáner de Texto - Análisis Léxico")
    st.write("""
    **Función:** Identifica y extrae todos los tokens (patrones) presentes en un texto.
    
    **Proceso de análisis léxico:**
    1. El texto de entrada se procesa carácter por carácter
    2. Cada expresión regular (compilada como AFD) busca coincidencias
    3. Se extraen todos los tokens identificados por categoría
    4. Los resultados se organizan y pueden exportarse a CSV
    
    Sube un archivo o pega texto para iniciar el análisis.
    """)

    col1, col2 = st.columns([2, 1])
    
    with col1:
        text_input = st.text_area("Pega o escribe texto aquí", height=300)
        if st.button("Analizar texto"):
            if not text_input.strip():
                st.warning("Debes ingresar texto para analizar.")
            else:
                results = scan_text_for_patterns(text_input, patterns)
                for p in patterns:
                    matches = results[p['key']]
                    st.subheader(f"{p['label']} — {len(matches)} encontrados")
                    if matches:
                        df = pd.DataFrame({p['label']: matches})
                        st.dataframe(df)
                        csv = df.to_csv(index=False).encode('utf-8')
                        st.download_button(
                            f"Descargar {p['label']} ({len(matches)})", 
                            csv, 
                            f"{p['key']}.csv", 
                            "text/csv"
                        )
                    else:
                        st.info("No se encontraron coincidencias.")

    with col2:
        uploaded_file = st.file_uploader(
            "Subir archivo (.txt, .csv, .pdf)", 
            type=["txt", "csv", "pdf"]
        )
        if uploaded_file is not None:
            if uploaded_file.type == "application/pdf":
                content = extract_text_from_pdf(uploaded_file.read())
            else:
                content = uploaded_file.read().decode('utf-8', errors='ignore')
            st.success(f"Archivo cargado: {uploaded_file.name}")
            st.text_area(
                "Vista previa", 
                content[:1000] + ("..." if len(content) > 1000 else ""), 
                height=300
            )
            
            # Analizar automaticamente el contenido del archivo
            if st.button("Analizar archivo"):
                results = scan_text_for_patterns(content, patterns)
                st.subheader("Resultados del análisis:")
                for p in patterns:
                    matches = results[p['key']]
                    st.subheader(f"{p['label']} — {len(matches)} encontrados")
                    if matches:
                        df = pd.DataFrame({p['label']: matches})
                        st.dataframe(df)
                        csv = df.to_csv(index=False).encode('utf-8')
                        st.download_button(
                            f"Descargar {p['label']} ({len(matches)})", 
                            csv, 
                            f"{p['key']}.csv", 
                            "text/csv",
                            key=f"download_{p['key']}_file"
                        )
                    else:
                        st.info("No se encontraron coincidencias.")
