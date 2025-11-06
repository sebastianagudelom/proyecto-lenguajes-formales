"""
Paquete de patrones
"""
from .pattern_definitions import get_patterns, compile_patterns
from .pattern_scanner import scan_text_for_patterns, find_all_matches

__all__ = [
    'get_patterns',
    'compile_patterns',
    'scan_text_for_patterns',
    'find_all_matches'
]
