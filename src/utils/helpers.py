"""
Funções auxiliares e utilitárias
"""
from typing import Tuple


def clamp(value: int, min_value: int, max_value: int) -> int:
    """
    Limita um valor entre um mínimo e máximo
    
    Args:
        value: Valor a ser limitado
        min_value: Valor mínimo
        max_value: Valor máximo
        
    Returns:
        Valor limitado
    """
    return max(min_value, min(value, max_value))


def is_valid_color(color: str) -> bool:
    """
    Verifica se uma cor é válida
    
    Args:
        color: Nome da cor
        
    Returns:
        True se a cor é válida
    """
    valid_colors = ["amarelo", "rosa", "azul", "verde", "roxo", "laranja"]
    return color in valid_colors


def calculate_center_position(screen_width: int, screen_height: int, 
                              widget_width: int, widget_height: int) -> Tuple[int, int]:
    """
    Calcula a posição central para um widget
    
    Args:
        screen_width: Largura da tela
        screen_height: Altura da tela
        widget_width: Largura do widget
        widget_height: Altura do widget
        
    Returns:
        Tupla (x, y) com a posição central
    """
    x = (screen_width - widget_width) // 2
    y = (screen_height - widget_height) // 2
    return (x, y)


def truncate_text(text: str, max_length: int = 50) -> str:
    """
    Trunca um texto adicionando reticências se necessário
    
    Args:
        text: Texto a ser truncado
        max_length: Comprimento máximo
        
    Returns:
        Texto truncado
    """
    if len(text) <= max_length:
        return text
    return text[:max_length - 3] + "..."

