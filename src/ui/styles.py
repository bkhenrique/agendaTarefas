"""
Estilos, cores e constantes visuais do aplicativo Agenda Tarefas
"""

class Colors:
    """Paleta de cores do aplicativo - Design moderno e elegante"""

    # Cores dos Post-its - Paleta suave e neutra
    POSTIT_YELLOW = "#FFFACD"      # Amarelo limão claro
    POSTIT_PINK = "#FFE4E1"        # Rosa misty
    POSTIT_BLUE = "#E0F2F7"        # Azul claro
    POSTIT_GREEN = "#E8F5E9"       # Verde menta claro
    POSTIT_PURPLE = "#F3E5F5"      # Lavanda claro
    POSTIT_ORANGE = "#FFF3E0"      # Pêssego claro

    # Cores de texto nos post-its
    POSTIT_TEXT = "#37474F"        # Cinza escuro suave

    # Cores da janela de controle
    CONTROL_BG = "#FFFFFF"
    CONTROL_BORDER = "#E0E0E0"

    # Cores de botões - Design moderno
    BUTTON_PRIMARY = "#5C6BC0"     # Indigo
    BUTTON_PRIMARY_HOVER = "#3F51B5"
    BUTTON_SECONDARY = "#F5F5F5"
    BUTTON_SECONDARY_HOVER = "#EEEEEE"
    BUTTON_DELETE = "#EF5350"      # Vermelho suave
    BUTTON_DELETE_HOVER = "#E53935"

    # Sombras e bordas - Mais suaves
    SHADOW = "rgba(0, 0, 0, 0.1)"
    BORDER = "#E0E0E0"
    POSTIT_SHADOW = "rgba(0, 0, 0, 0.15)"


class PostItColors:
    """Dicionário de cores disponíveis para post-its"""
    
    COLORS = {
        "amarelo": {
            "bg": Colors.POSTIT_YELLOW,
            "name": "Amarelo",
            "icon": "📝",
            "emoji": "📝"
        },
        "rosa": {
            "bg": Colors.POSTIT_PINK,
            "name": "Rosa",
            "icon": "💗",
            "emoji": "💗"
        },
        "azul": {
            "bg": Colors.POSTIT_BLUE,
            "name": "Azul",
            "icon": "💼",
            "emoji": "💼"
        },
        "verde": {
            "bg": Colors.POSTIT_GREEN,
            "name": "Verde",
            "icon": "🌿",
            "emoji": "🌿"
        },
        "roxo": {
            "bg": Colors.POSTIT_PURPLE,
            "name": "Roxo",
            "icon": "💡",
            "emoji": "💡"
        },
        "laranja": {
            "bg": Colors.POSTIT_ORANGE,
            "name": "Laranja",
            "icon": "⏰",
            "emoji": "⏰"
        }
    }
    
    @staticmethod
    def get_color(color_name):
        """Retorna a cor de fundo para um nome de cor"""
        return PostItColors.COLORS.get(color_name, PostItColors.COLORS["amarelo"])["bg"]
    
    @staticmethod
    def get_all_colors():
        """Retorna lista de todas as cores disponíveis"""
        return list(PostItColors.COLORS.keys())


class Fonts:
    """Configurações de fontes"""
    
    # Família de fontes
    FAMILY = "Segoe UI"
    FAMILY_FALLBACK = "Arial"
    
    # Tamanhos
    SIZE_SMALL = 10
    SIZE_NORMAL = 12
    SIZE_MEDIUM = 14
    SIZE_LARGE = 16
    SIZE_TITLE = 20
    
    # Pesos
    WEIGHT_NORMAL = "normal"
    WEIGHT_BOLD = "bold"


class Dimensions:
    """Dimensões e espaçamentos"""
    
    # Tamanho padrão do post-it
    POSTIT_WIDTH = 200
    POSTIT_HEIGHT = 200
    POSTIT_MIN_WIDTH = 150
    POSTIT_MIN_HEIGHT = 150
    POSTIT_MAX_WIDTH = 400
    POSTIT_MAX_HEIGHT = 400
    
    # Espaçamentos
    PADDING_SMALL = 5
    PADDING_MEDIUM = 10
    PADDING_LARGE = 20
    
    # Bordas
    BORDER_RADIUS = 8
    BORDER_WIDTH = 1
    
    # Janela principal
    WINDOW_MIN_WIDTH = 800
    WINDOW_MIN_HEIGHT = 600
    
    # Toolbar
    TOOLBAR_HEIGHT = 50
    BUTTON_SIZE = 40


class Animations:
    """Configurações de animações"""
    
    # Durações (em milissegundos)
    DURATION_FAST = 150
    DURATION_NORMAL = 300
    DURATION_SLOW = 500
    
    # Easing
    EASE_IN_OUT = "ease-in-out"
    EASE_IN = "ease-in"
    EASE_OUT = "ease-out"

