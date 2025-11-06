"""
Módulo de Validación de Campos
================================

Implementa validación sintáctica y semántica de campos de formulario.
Aplica análisis léxico, sintáctico y semántico en tres niveles.

Autor: Sebastian Agudelo Y Nestor Castelblanco
"""

from typing import Tuple, List, Dict
from datetime import datetime
import re


def validate_date_real(value: str) -> bool:
    """
    Valida que una fecha sea real (validacion semantica).
    
    Verifica que el dia, mes y anio formen una fecha existente,
    incluyendo anios bisiestos.
    
    Args:
        value (str): Fecha en formato dd/mm/yyyy o dd-mm-yyyy
        
    Returns:
        bool: True si la fecha es valida, False si no
    """
    value = value.strip().replace('-', '/').replace('.', '/')
    try:
        datetime.strptime(value, "%d/%m/%Y")
        return True
    except ValueError:
        return False


def validate_field(value: str, key: str, patterns: List[Dict]) -> Tuple[bool, str]:
    """
    Valida un campo aplicando analisis en tres niveles.
    
    Niveles de validacion:
    1. Lexico: Verifica que los caracteres sean del alfabeto permitido
    2. Sintactico: Comprueba que la estructura coincida con la gramatica
    3. Semantico: Valida coherencia logica (fechas reales, longitudes)
    
    Args:
        value (str): Valor a validar
        key (str): Clave del patron a usar
        patterns (List[Dict]): Lista de patrones disponibles
        
    Returns:
        Tuple[bool, str]: (es_valido, mensaje_resultado)
    """
    if value is None or value.strip() == "":
        return False, "Campo vacio"
    
    # Buscar el patron correspondiente
    pat = next((p for p in patterns if p["key"] == key), None)
    if not pat:
        return False, "Patron no encontrado"
    
    # La contrasena NO se debe convertir a mayusculas (necesita mayusculas Y minusculas)
    if key == "password":
        value = value.strip()
    else:
        value = value.strip().upper()
    
    match = pat["compiled"].fullmatch(value)
    
    if not match:
        return False, "No cumple el patron base (analisis sintactico)"

    # Validaciones semanticas adicionales
    if key == "date_dmy" and not validate_date_real(value):
        return False, "Fecha invalida - dia o mes incorrecto (analisis semantico)"
    
    if key == "phone_co" and len(re.sub(r'\D', '', value)) != 10:
        return False, "Telefono colombiano debe tener 10 digitos (analisis semantico)"

    return True, "Valido - Pasa analisis lexico, sintactico y semantico"
