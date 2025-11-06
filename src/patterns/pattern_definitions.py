"""
Módulo de Definición de Patrones
=================================

Define las expresiones regulares y su teoría asociada para el análisis léxico.
Cada patrón representa un token en el lenguaje de entrada.

Autor: Sebastian Agudelo Y Nestor Castelblanco
"""

from typing import List, Dict
import re


def compile_patterns() -> List[Dict]:
    """
    Define y compila las expresiones regulares para análisis léxico de patrones.
    
    Análisis Léxico: Cada patrón actúa como un token que reconoce una estructura
    específica del lenguaje de entrada. Las expresiones regulares funcionan como
    autómatas finitos determinísticos (AFD) que procesan la cadena carácter por carácter.
    
    Returns:
        List[Dict]: Lista de patrones compilados con su metadata y teoría
    """
    patterns = [
        {
            "key": "email",
            "label": "Correo electronico",
            "regex": r"(?i)\b[a-z0-9._%+-]+@[a-z0-9.-]+\.[a-z]{2,}\b",
            "description": "Detecta correos validos segun RFC 5322 simplificado.",
            "teoria": """**Analisis Lexico: Token EMAIL**

• Alfabeto: {a-z, A-Z, 0-9, @, ., _, %, +, -}

• Estructura: usuario@dominio.extension

• AFD: Reconoce secuencias alfanumericas separadas por @ y punto

• Lenguaje: L = {w1@w2.w3 : w1,w2 ∈ Σ+, w3 ∈ {a-z}^2+}""",
        },
        {
            "key": "url",
            "label": "URL",
            "regex": r"\bhttps?://[\w\-._~:/?#[\]@!$&'()*+,;=%]+\b",
            "description": "Detecta URLs http:// o https://.",
            "teoria": """**Analisis Lexico: Token URL**

• Alfabeto: Caracteres ASCII validos en URLs (RFC 3986)

• Estructura: protocolo://ruta

• AFD: Reconoce http|https seguido de :// y caracteres validos

• Gramatica: URL → PROTOCOLO '://' RUTA""",
        },
        {
            "key": "phone_co",
            "label": "Telefono (Colombia)",
            "regex": r"\b(?:\+57)?[ -]?(3\d{2})[ -]?(\d{3})[ -]?(\d{4})\b",
            "description": "Detecta numeros celulares colombianos (10 digitos) con o sin prefijo +57.",
            "teoria": """**Analisis Lexico: Token TELEFONO**

• Alfabeto: {0-9, +, espacio, -}

• Estructura: [+57] 3XX XXX XXXX

• Gramatica:
\tTELEFONO → [+57] INDICATIVO NUMERO
\tINDICATIVO → 3[0-9][0-9]
\tNUMERO → [0-9]^7

• Validacion: Exactamente 10 digitos (sin prefijo internacional)""",
        },
        {
            "key": "date_dmy",
            "label": "Fecha (dd/mm/yyyy o dd-mm-yyyy)",
            "regex": r"\b(0[1-9]|[12]\d|3[01])[\/\-](0[1-9]|1[0-2])[\/\-](\d{4})\b",
            "description": "Detecta fechas dia/mes/anio. Validacion adicional se hace con datetime.",
            "teoria": """**Analisis Lexico y Sintactico: Token FECHA**

• Alfabeto: {0-9, /, -}

• Estructura: DD/MM/YYYY

• Gramatica:
\tFECHA → DIA SEP MES SEP ANIO
\tDIA → 01-31
\tMES → 01-12
\tANIO → [0-9]^4

• Validacion semantica: datetime verifica existencia real (29/02 solo bisiestos)

• Analisis en dos niveles: sintactico (patron) + semantico (validez)""",
        },
        {
            "key": "cedula_co",
            "label": "Cedula (Colombia)",
            "regex": r"\b(?!0{7,10})(?!1234567)\d{7,10}\b",
            "description": "Detecta cedulas colombianas (7-10 digitos) evitando secuencias triviales.",
            "teoria": """**Analisis Lexico: Token CEDULA**

• Alfabeto: {0-9}

• Estructura: 7-10 digitos consecutivos

• Lenguaje: L = {w ∈ {0-9}* : 7 ≤ |w| ≤ 10, w ∉ {0000000, 1234567}}

• Lookahead negativo: Restricciones semanticas implementadas en el AFD

• Rechaza secuencias triviales mediante condiciones de aceptacion""",
        },
        {
            "key": "postal",
            "label": "Codigo postal (6 digitos)",
            "regex": r"\b\d{6}\b",
            "description": "Detecta codigos postales numericos de 6 digitos.",
            "teoria": """**Analisis Lexico: Token POSTAL**

• Alfabeto: {0-9}

• Estructura: Exactamente 6 digitos

• Lenguaje Regular: L = {w ∈ {0-9}* : |w| = 6}

• AFD: Acepta solo cadenas de longitud exacta 6

• Expresion: [0-9]^6""",
        },
        {
            "key": "plate_co",
            "label": "Placa vehiculo (Colombia)",
            "regex": r"\b[A-Z]{3}[ -]?\d{3}\b",
            "description": "Detecta placas colombianas de carros (AAA123).",
            "teoria": """**Analisis Lexico: Token PLACA**

• Alfabeto: {A-Z, 0-9, espacio, -}

• Estructura: 3 letras seguidas de 3 digitos

• Gramatica:
\tPLACA → LETRA^3 [SEP] DIGITO^3
\tLETRA → [A-Z]
\tDIGITO → [0-9]
\tSEP → espacio | '-' | vacio

• Automata: AFD que reconoce secuencias de 3 letras + 3 digitos

• Lenguaje: L = {w ∈ {A-Z}^3 × {0-9}^3}""",
        },
        {
            "key": "password",
            "label": "Contrasena segura",
            "regex": r"^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*?&])[A-Za-z\d@$!%*?&]{8,}$",
            "description": "Valida contrasenas seguras: minimo 8 caracteres, mayuscula, minuscula, numero y caracter especial.",
            "teoria": """**Analisis Lexico: Token PASSWORD**

• Alfabeto: {a-z, A-Z, 0-9, @, $, !, %, *, ?, &}

• Estructura: Minimo 8 caracteres con requisitos de seguridad

• Gramatica (condiciones):
\tPASSWORD → MINUSCULA & MAYUSCULA & DIGITO & ESPECIAL & LONGITUD
\tMINUSCULA → contiene al menos un [a-z]
\tMAYUSCULA → contiene al menos un [A-Z]
\tDIGITO → contiene al menos un [0-9]
\tESPECIAL → contiene al menos un [@$!%*?&]
\tLONGITUD → |w| >= 8

• Lookahead positivo: Verifica presencia de cada tipo de caracter

• Lenguaje: L = {w : |w| >= 8, w contiene {a-z, A-Z, 0-9, especiales}}""",
        },
    ]
    
    # Compilar las expresiones regulares
    for p in patterns:
        p["compiled"] = re.compile(p["regex"])
    
    return patterns


# Cache de patrones para evitar recompilación
_PATTERNS_CACHE = None


def get_patterns() -> List[Dict]:
    """
    Obtiene los patrones compilados (usa caché para eficiencia).
    
    Returns:
        List[Dict]: Lista de patrones compilados
    """
    global _PATTERNS_CACHE
    if _PATTERNS_CACHE is None:
        _PATTERNS_CACHE = compile_patterns()
    return _PATTERNS_CACHE
