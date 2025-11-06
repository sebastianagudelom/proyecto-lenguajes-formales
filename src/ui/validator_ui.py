"""
Módulo de Interfaz - Validador de Formulario
=============================================

Interfaz Streamlit para el modo de validación de formularios.
Implementa validación en tres niveles: léxica, sintáctica y semántica.

Autor: Sebastian Agudelo Y Nestor Castelblanco
"""

import streamlit as st
import pandas as pd

from src.validators.field_validator import validate_field


def render_validator_mode(patterns):
    """
    Renderiza la interfaz del validador de formulario.
    
    Args:
        patterns: Lista de patrones compilados
    """
    st.header("🧩 Validador de Formulario - Análisis Sintáctico y Semántico")
    st.write("""
    **Función:** Valida que cada campo cumpla con la estructura sintáctica y semántica requerida.
    
    **Niveles de validación:**
    - **Nivel 1 (Léxico):** Verifica que los caracteres pertenezcan al alfabeto permitido
    - **Nivel 2 (Sintáctico):** Comprueba que la estructura coincida con el patrón (gramática)
    - **Nivel 3 (Semántico):** Valida la coherencia lógica (ej: fechas reales, longitud de teléfonos)
    
    **Validación en tiempo real:** Cada campo se valida automáticamente al ser completado.
    """)
    
    # Campos con validación en tiempo real
    email = st.text_input("Correo electrónico", placeholder="ejemplo@correo.com", key="email_input")
    if email:
        ok, msg = validate_field(email, 'email', patterns)
        if ok:
            st.success(f"✅ {msg}")
        else:
            st.error(f"❌ {msg}")
    
    password = st.text_input("Contraseña segura", placeholder="Ejemplo123!", type="password", key="password_input")
    if password:
        ok, msg = validate_field(password, 'password', patterns)
        if ok:
            st.success(f"✅ {msg}")
        else:
            st.error(f"❌ {msg}")
    
    phone = st.text_input("Teléfono (Colombia)", placeholder="3001234567", key="phone_input")
    if phone:
        ok, msg = validate_field(phone, 'phone_co', patterns)
        if ok:
            st.success(f"✅ {msg}")
        else:
            st.error(f"❌ {msg}")
    
    date = st.text_input("Fecha (dd/mm/yyyy)", placeholder="15/04/2025", key="date_input")
    if date:
        ok, msg = validate_field(date, 'date_dmy', patterns)
        if ok:
            st.success(f"✅ {msg}")
        else:
            st.error(f"❌ {msg}")
    
    cedula = st.text_input("Cédula", placeholder="7506869", key="cedula_input")
    if cedula:
        ok, msg = validate_field(cedula, 'cedula_co', patterns)
        if ok:
            st.success(f"✅ {msg}")
        else:
            st.error(f"❌ {msg}")
    
    postal = st.text_input("Código postal", placeholder="630000", key="postal_input")
    if postal:
        ok, msg = validate_field(postal, 'postal', patterns)
        if ok:
            st.success(f"✅ {msg}")
        else:
            st.error(f"❌ {msg}")
    
    plate = st.text_input("Placa", placeholder="ABC123", key="plate_input")
    if plate:
        ok, msg = validate_field(plate, 'plate_co', patterns)
        if ok:
            st.success(f"✅ {msg}")
        else:
            st.error(f"❌ {msg}")
    
    # Botón para generar reporte final
    if st.button("Generar reporte completo", type="primary"):
        if email or password or phone or date or cedula or postal or plate:
            campos = {
                'Correo': (email, 'email'),
                'Contraseña': (password, 'password'),
                'Teléfono': (phone, 'phone_co'),
                'Fecha': (date, 'date_dmy'),
                'Cédula': (cedula, 'cedula_co'),
                'Postal': (postal, 'postal'),
                'Placa': (plate, 'plate_co'),
            }
            
            resultados = []
            for nombre, (valor, clave) in campos.items():
                if valor:  # Solo validar campos que tienen valor
                    ok, msg = validate_field(valor, clave, patterns)
                    resultados.append({
                        'Campo': nombre, 
                        'Valor': valor, 
                        'Válido': '✅' if ok else '❌', 
                        'Mensaje': msg
                    })

            if resultados:
                df_res = pd.DataFrame(resultados)
                st.subheader("📊 Resumen de validación")
                st.table(df_res)
                st.download_button(
                    "Descargar resultados", 
                    df_res.to_csv(index=False).encode('utf-8'), 
                    "validacion.csv",
                    "text/csv"
                )
            else:
                st.warning("Ingresa al menos un campo para generar el reporte.")
        else:
            st.warning("Ingresa al menos un campo para generar el reporte.")
