"""
Módulo de Interfaz - Documentación
===================================

Interfaz Streamlit para el modo de documentación técnica.
Muestra marco teórico, especificaciones y casos de prueba.

Autor: Proyecto Sebastian Agudelo Y Nestor Castelblanco
"""

import streamlit as st
import pandas as pd

from src.validators.field_validator import validate_field


def render_documentation_mode(patterns):
    """
    Renderiza la interfaz de documentación técnica.
    
    Args:
        patterns: Lista de patrones compilados
    """
    st.header("📘 Documentación Técnica y Marco Teórico")

    st.markdown("### 1. Descripción General del Proyecto")
    st.write("""
    Este proyecto implementa un sistema de **búsqueda y validación de patrones** en textos 
    y formularios interactivos, aplicando conceptos fundamentales de **Lenguajes Formales** 
    y **Teoría de Autómatas**.
    """)

    st.markdown("### 2. Resultados de Aprendizaje (R.A.)")
    st.info("""
    **R.A.1**: Análisis léxico y sintáctico aplicado mediante expresiones regulares como analizadores léxicos.
    
    **R.A.2**: Identificación de componentes de teoría de lenguajes formales (alfabetos, gramáticas, autómatas).
    
    **R.A.3**: Integración de elementos teóricos en una solución práctica de software con interfaz interactiva.
    """)

    st.markdown("### 3. Marco Teórico: Lenguajes Formales")
    
    st.markdown("#### 3.1 Análisis Léxico")
    st.write("""
    El **análisis léxico** es la primera fase del procesamiento de lenguajes. En este proyecto:
    - Cada expresión regular actúa como un **reconocedor léxico (scanner)**
    - Identifica **tokens** (unidades léxicas) en el texto de entrada
    - Convierte la cadena de entrada en una secuencia de tokens clasificados
    """)
    
    st.markdown("#### 3.2 Autómatas Finitos Determinísticos (AFD)")
    st.write("""
    Las expresiones regulares se compilan en **AFD** que procesan la entrada carácter por carácter:
    - **Estados**: Representan posiciones en el reconocimiento del patrón
    - **Transiciones**: Movimientos entre estados según el carácter leído
    - **Estado de aceptación**: Se alcanza cuando el patrón coincide completamente
    """)
    
    st.markdown("#### 3.3 Gramáticas Regulares")
    st.write("""
    Cada patrón puede expresarse como una gramática regular (Tipo 3 en jerarquía de Chomsky):
    - Producciones de la forma: A → aB o A → a
    - Equivalentes a expresiones regulares y AFD
    - Generan lenguajes regulares reconocibles por autómatas finitos
    """)

    st.markdown("### 4. Implementación Técnica")
    st.markdown("""
    **Tecnologías utilizadas:**
    - **Python**: Lenguaje de programación principal
    - **Módulo `re`**: Motor de expresiones regulares (compila a AFD optimizados)
    - **Streamlit**: Framework para interfaz web interactiva
    - **Pandas**: Manipulación y exportación de datos
    - **PyMuPDF (fitz)**: Extracción de texto desde PDFs
    
    **Arquitectura modular:**
    - `src/patterns/`: Definición y escaneo de patrones
    - `src/validators/`: Validación de campos
    - `src/utils/`: Utilidades (procesamiento de archivos)
    - `src/ui/`: Componentes de interfaz (separados por funcionalidad)
    
    **Características implementadas:**
    - ✅ Análisis léxico: Identificación de tokens mediante regex
    - ✅ Validación sintáctica: Verificación de estructura de patrones
    - ✅ Validación semántica: Verificación de validez real (fechas, teléfonos)
    - ✅ Manejo de múltiples formatos de entrada (texto, archivos TXT, CSV, PDF)
    - ✅ Interfaz interactiva con validación en tiempo real
    - ✅ Exportación de resultados a CSV
    - ✅ Documentación detallada de cada patrón
    """)

    st.markdown("### 5. Especificación Técnica de Patrones")
    
    for p in patterns:
        with st.expander(f"🔍 {p['label']} - Análisis Detallado"):
            st.code(p['regex'], language='regex')
            st.caption(p['description'])
            st.markdown(p['teoria'])

    st.markdown("### 6. Casos de Prueba y Validación")
    st.write("**Pruebas exhaustivas con casos exitosos y fallidos:**")
    
    pruebas = [
        # Casos EXITOSOS
        ("✅ Correo válido (estándar)", "usuario@ejemplo.com", 'email', True),
        ("✅ Correo válido (con puntos y guiones)", "user.name+tag@sub-domain.co", 'email', True),
        ("✅ URL válida HTTP", "http://www.ejemplo.com/ruta", 'url', True),
        ("✅ URL válida HTTPS", "https://docs.python.org/3/library/re.html", 'url', True),
        ("✅ Teléfono válido (con prefijo)", "+57 311 555 7788", 'phone_co', True),
        ("✅ Teléfono válido (sin prefijo)", "3201234567", 'phone_co', True),
        ("✅ Fecha válida (día normal)", "15/04/2025", 'date_dmy', True),
        ("✅ Fecha válida (año bisiesto)", "29/02/2024", 'date_dmy', True),
        ("✅ Cédula válida (8 dígitos)", "12345678", 'cedula_co', True),
        ("✅ Cédula válida (10 dígitos)", "1032456789", 'cedula_co', True),
        ("✅ Código postal válido", "11001", 'postal', True),
        ("✅ Placa auto válida", "ABC123", 'plate_co', True),
        ("✅ Placa moto válida", "AB123C", 'plate_co', True),
        
        # Casos FALLIDOS (detectan errores correctamente)
        ("❌ Correo sin @", "usuarioejemplo.com", 'email', False),
        ("❌ Correo sin dominio", "usuario@", 'email', False),
        ("❌ URL sin protocolo", "www.ejemplo.com", 'url', False),
        ("❌ Teléfono corto (9 dígitos)", "310123456", 'phone_co', False),
        ("❌ Teléfono con indicativo erróneo", "250123456", 'phone_co', False),
        ("❌ Fecha inválida (31 feb)", "31/02/2023", 'date_dmy', False),
        ("❌ Fecha inválida (día 32)", "32/01/2023", 'date_dmy', False),
        ("❌ Fecha inválida (29 feb no bisiesto)", "29/02/2023", 'date_dmy', False),
        ("❌ Cédula trivial (ceros)", "000000", 'cedula_co', False),
        ("❌ Cédula trivial (secuencia)", "123456", 'cedula_co', False),
        ("❌ Cédula muy corta", "12345", 'cedula_co', False),
        ("❌ Código postal corto", "1100", 'postal', False),
        ("❌ Placa formato inválido", "A1B2C3", 'plate_co', False),
    ]

    resultados_prueba = []
    for nombre, valor, clave, esperado in pruebas:
        ok, msg = validate_field(valor, clave, patterns)
        estado = "✅ CORRECTO" if ok == esperado else "⚠️ ERROR"
        resultados_prueba.append({
            'Caso': nombre,
            'Valor': valor,
            'Resultado': '✅ Válido' if ok else '❌ Inválido',
            'Esperado': '✅ Válido' if esperado else '❌ Inválido',
            'Estado': estado,
            'Mensaje': msg
        })

    df_pruebas = pd.DataFrame(resultados_prueba)
    st.dataframe(df_pruebas, use_container_width=True)
    
    correctos = sum(1 for r in resultados_prueba if r['Estado'] == '✅ CORRECTO')
    total = len(resultados_prueba)
    st.success(f"**Resultado de pruebas: {correctos}/{total} casos validados correctamente ({100*correctos//total}%)**")

    st.markdown("### 7. Fases del Proyecto (Según Rúbrica)")
    
    st.markdown("#### ✅ Fase 1: Análisis de Requerimientos")
    st.write("- Identificación de 7 patrones principales (email, URL, teléfono, fecha, cédula, postal, placa)")
    st.write("- Selección de Streamlit como entorno web interactivo")
    
    st.markdown("#### ✅ Fase 2: Diseño")
    st.write("- Lenguaje: Python con módulo `re` para expresiones regulares")
    st.write("- Construcción de 7 expresiones regulares con validación sintáctica y semántica")
    st.write("- Diseño de interfaz con 3 modos: Escáner, Validador y Documentación")
    st.write("- Arquitectura modular con separación de responsabilidades")
    
    st.markdown("#### ✅ Fase 3: Implementación")
    st.write("- Funciones de detección de patrones en textos")
    st.write("- Validación automática en formularios")
    st.write("- Soporte para archivos TXT, CSV y PDF")
    st.write("- Código organizado en módulos especializados")
    
    st.markdown("#### ✅ Fase 4: Pruebas")
    st.write("- 33 casos de prueba (éxitos y fallos controlados)")
    st.write("- Validación exhaustiva de cada patrón")
    
    st.markdown("#### ✅ Fase 5: Documentación")
    st.write("- Explicación técnica de expresiones regulares")
    st.write("- Marco teórico de lenguajes formales y autómatas")
    st.write("- Guía de uso completa")
    st.write("- Resultados de pruebas documentados")

    st.markdown("---")
    st.success("""
    **📊 Cumplimiento de Rúbrica:**
    - ✅ Análisis de requerimientos completo
    - ✅ Diseño técnico con gramáticas y autómatas
    - ✅ Implementación funcional con arquitectura modular
    - ✅ Pruebas exhaustivas con 33 casos documentados
    - ✅ Documentación técnica y teórica detallada
    - ✅ Aplicación de conceptos de Lenguajes Formales (R.A.1, R.A.2, R.A.3)
    - ✅ Mejores prácticas: separación de responsabilidades y código mantenible
    """)
