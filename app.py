"""
Proyecto: Búsqueda y Validación de Patrones en Textos y Formularios Interactivos
==================================================================================

Asignatura: Teoria de Lenguajes Formales

Objetivo: Detectar y validar patrones mediante expresiones regulares y autómatas,
aplicando análisis léxico y sintáctico para verificar la estructura de datos.

Resultados de Aprendizaje:
- R.A.1: Aplicación práctica de análisis léxicos y sintácticos
- R.A.2: Identificación de componentes de teoría de lenguajes formales
- R.A.3: Integración de elementos conceptuales en soluciones de software

Arquitectura:
- Código organizado en módulos con separación de responsabilidades
- src/patterns: Definición y escaneo de patrones
- src/validators: Validación de campos
- src/utils: Utilidades generales
- src/ui: Componentes de interfaz de usuario

Autor: Sebastian Agudelo y Nestor Castelblanco
Requisitos: pip install streamlit pandas pymupdf
Ejecutar: streamlit run app.py
"""

import streamlit as st

# Importar módulos del proyecto
from src.patterns import get_patterns
from src.ui import (
    render_sidebar,
    render_scanner_mode,
    render_validator_mode,
    render_documentation_mode
)


def main():
    """
    Función principal de la aplicación.
    
    Configura la página, obtiene los patrones y renderiza la interfaz
    según el modo seleccionado por el usuario.
    """
    # Configuración de la página
    st.set_page_config(
        page_title="Búsqueda y Validación de Patrones",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    # Obtener patrones compilados
    patterns = get_patterns()
    
    # Título y descripción principal
    st.title("🔍 Búsqueda y Validación de Patrones")
    st.subheader("Aplicación de Teoria de Lenguajes Formales y Autómatas")
    st.write("""
    **Aplicación web interactiva** para detección de patrones mediante **análisis léxico** 
    y validación de formularios usando **expresiones regulares** como autómatas finitos determinísticos (AFD).

    Este proyecto integra conceptos fundamentales de **Lenguajes Formales**: alfabetos, gramáticas regulares, 
    autómatas finitos y análisis léxico-sintáctico aplicados a problemas reales de validación de datos.
    """)
    
    # Expander con información de patrones
    with st.expander("📚 Patrones configurados y marco teórico", expanded=False):
        st.write("**Cada patrón actúa como un analizador léxico (scanner) que reconoce tokens específicos:**")
        for p in patterns:
            st.markdown(f"**{p['label']}**")
            st.code(p['regex'], language='regex')
            st.caption(p['description'])
            with st.container():
                st.markdown(p['teoria'])
            st.divider()
    
    # Renderizar sidebar y obtener modo seleccionado
    mode = render_sidebar(patterns)
    
    # Renderizar la interfaz según el modo
    if mode == "Escáner de texto":
        render_scanner_mode(patterns)
    elif mode == "Validador de formulario":
        render_validator_mode(patterns)
    else:  # Documentación
        render_documentation_mode(patterns)


if __name__ == "__main__":
    main()
