"""
Módulo de Interfaz - Sidebar
=============================

Componentes del sidebar (barra lateral) de la aplicación.

Autor: Sebastian Agudelo Y Nestor Castelblanco
"""

import streamlit as st


def render_sidebar(patterns):
    """
    Renderiza el sidebar con configuración e información.
    
    Args:
        patterns: Lista de patrones compilados
        
    Returns:
        str: Modo seleccionado por el usuario
    """
    sidebar = st.sidebar
    sidebar.header("⚙️ Configuración")
    
    mode = sidebar.selectbox(
        "Selecciona el modo de operación:", 
        ["Escáner de texto", "Validador de formulario", "Documentación"], 
        index=0
    )

    sidebar.markdown("---")
    sidebar.markdown("### 📖 Sobre este proyecto")
    sidebar.info("""
    **Asignatura:** Teoría de Lenguajes Formales

    **Conceptos aplicados:**
    - Expresiones regulares
    - Autómatas finitos (AFD)
    - Análisis léxico
    - Gramáticas regulares
    - Validación sintáctica y semántica
    """)

    sidebar.markdown("### 🎯 Patrones implementados")
    sidebar.markdown(f"✅ **{len(patterns)} patrones** configurados")
    for p in patterns:
        sidebar.markdown(f"• {p['label']}")
    
    return mode
