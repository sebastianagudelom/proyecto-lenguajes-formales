"""
Módulo de Análisis de Patrones
===============================

Contiene funciones para el escaneo y detección de patrones en textos.
Implementa el análisis léxico mediante expresiones regulares.

Autor: Proyecto Sebastian Agudelo Y Nestor Castelblanco
"""

from typing import List, Dict, Pattern
import re


def find_all_matches(text: str, pattern: Pattern) -> List[str]:
    """
    Encuentra todas las coincidencias de un patrón en el texto.
    
    Args:
        text (str): Texto a analizar
        pattern (Pattern): Patrón compilado de expresión regular
        
    Returns:
        List[str]: Lista de coincidencias encontradas
    """
    return [m.group(0) for m in pattern.finditer(text)]


def scan_text_for_patterns(text: str, patterns: List[Dict]) -> Dict[str, List[str]]:
    """
    Escanea un texto en busca de todos los patrones definidos.
    
    Implementa análisis léxico: procesa el texto de entrada y extrae
    todos los tokens (patrones) identificados por los AFD.
    
    Args:
        text (str): Texto a analizar
        patterns (List[Dict]): Lista de patrones compilados
        
    Returns:
        Dict[str, List[str]]: Diccionario con key del patrón y lista de coincidencias
    """
    results = {}
    for p in patterns:
        matches = find_all_matches(text, p["compiled"])
        results[p["key"]] = matches
    return results
