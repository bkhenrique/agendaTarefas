"""
Widget de Post-it individual flutuante usando PyQt5
"""
from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QPushButton,
                              QTextEdit, QLabel, QMenu, QAction)
from PyQt5.QtCore import Qt, QPoint
from PyQt5.QtGui import QFont, QPalette, QColor
from typing import Callable, Optional
from ..models.task import Task
from .styles import Colors, PostItColors, Dimensions, Fonts


class PostItWidget(QWidget):
    """Widget que representa um post-it flutuante individual"""

    def __init__(
        self,
        task: Task,
        on_delete: Optional[Callable] = None,
        on_update: Optional[Callable] = None,
        on_color_change: Optional[Callable] = None
    ):
        super().__init__()

        self.task = task
        self.on_delete_callback = on_delete
        self.on_update_callback = on_update
        self.on_color_change_callback = on_color_change

        # Variáveis para drag & drop
        self._drag_start_pos = None

        # Configurar janela flutuante
        self.setWindowFlags(
            Qt.FramelessWindowHint |  # Sem borda
            Qt.WindowStaysOnBottomHint  # Fica em segundo plano, mas visível
        )
        self.setAttribute(Qt.WA_TranslucentBackground)  # Fundo transparente

        # Tamanho e posição
        self.setFixedSize(task.width, task.height)
        self.move(task.x, task.y)

        # Criar interface
        self._create_widgets()

        # Mostrar o post-it
        self.show()
    
    def _create_widgets(self):
        """Cria os widgets internos do post-it"""
        # Container principal com fundo colorido e sombra
        container = QWidget(self)
        container.setGeometry(0, 0, self.width(), self.height())

        # Cor de fundo do post-it
        bg_color = PostItColors.get_color(self.task.color)
        container.setStyleSheet(f"""
            QWidget {{
                background-color: {bg_color};
                border-radius: 12px;
                border: none;
            }}
        """)

        # Efeito de sombra
        from PyQt5.QtWidgets import QGraphicsDropShadowEffect
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(20)
        shadow.setXOffset(0)
        shadow.setYOffset(4)
        shadow.setColor(QColor(0, 0, 0, 40))
        container.setGraphicsEffect(shadow)

        # Layout principal
        layout = QVBoxLayout(container)
        layout.setContentsMargins(12, 12, 12, 12)
        layout.setSpacing(8)

        # Frame do cabeçalho (apenas com botão de menu)
        header = QWidget()
        header.setStyleSheet("background: transparent;")
        header_layout = QHBoxLayout(header)
        header_layout.setContentsMargins(0, 0, 0, 0)
        header_layout.setSpacing(4)

        # Espaçador à esquerda
        header_layout.addStretch()

        # Botão de menu (3 pontos)
        self.menu_btn = QPushButton("⋮")
        self.menu_btn.setFixedSize(24, 24)
        self.menu_btn.setStyleSheet("""
            QPushButton {
                background: transparent;
                border: none;
                font-size: 18px;
                font-weight: bold;
                color: rgba(0, 0, 0, 0.4);
                border-radius: 12px;
            }
            QPushButton:hover {
                background: rgba(0, 0, 0, 0.08);
                color: rgba(0, 0, 0, 0.7);
            }
        """)
        self.menu_btn.clicked.connect(self._show_menu)
        self.menu_btn.setCursor(Qt.PointingHandCursor)
        header_layout.addWidget(self.menu_btn)

        layout.addWidget(header)

        # Área de texto
        self.text_area = QTextEdit()
        self.text_area.setPlainText(self.task.text)
        font = QFont("SF Pro Text", 13) if Fonts.FAMILY == "Segoe UI" else QFont(Fonts.FAMILY, 13)
        self.text_area.setFont(font)
        self.text_area.setStyleSheet(f"""
            QTextEdit {{
                background: transparent;
                border: none;
                color: {Colors.POSTIT_TEXT};
                padding: 4px;
            }}
        """)
        self.text_area.textChanged.connect(self._on_text_change)
        layout.addWidget(self.text_area)
    
    def mousePressEvent(self, event):
        """Inicia o arrasto"""
        if event.button() == Qt.LeftButton:
            self._drag_start_pos = event.globalPos() - self.pos()
            self.raise_()
    
    def mouseMoveEvent(self, event):
        """Processa o movimento de arrasto"""
        if event.buttons() == Qt.LeftButton and self._drag_start_pos:
            new_pos = event.globalPos() - self._drag_start_pos
            self.move(new_pos)
    
    def mouseReleaseEvent(self, event):
        """Finaliza o arrasto"""
        if event.button() == Qt.LeftButton and self._drag_start_pos:
            self._drag_start_pos = None
            self.task.update_position(self.x(), self.y())
            if self.on_update_callback:
                self.on_update_callback(self.task)
    
    def _show_menu(self):
        """Mostra o menu de opções"""
        menu = QMenu(self)
        menu.setStyleSheet("""
            QMenu {
                background-color: white;
                border: 2px solid #333;
                border-radius: 8px;
                padding: 8px;
                color: #000000;
            }
            QMenu::item {
                padding: 10px 30px;
                border-radius: 4px;
                color: #000000;
                font-size: 14px;
            }
            QMenu::item:selected {
                background-color: #e3f2fd;
                color: #000000;
            }
            QMenu::separator {
                height: 1px;
                background: #bdbdbd;
                margin: 6px 10px;
            }
        """)

        # Submenu de cores
        color_menu = QMenu("🎨 Mudar Cor", self)
        color_menu.setStyleSheet("""
            QMenu {
                background-color: white;
                border: 2px solid #333;
                border-radius: 8px;
                padding: 8px;
                color: #000000;
            }
            QMenu::item {
                padding: 10px 30px;
                border-radius: 4px;
                color: #000000;
                font-size: 14px;
            }
            QMenu::item:selected {
                background-color: #e3f2fd;
                color: #000000;
            }
        """)

        for color_name in PostItColors.get_all_colors():
            color_data = PostItColors.COLORS[color_name]
            action = QAction(f"  {color_data['name']}", self)
            if color_name == self.task.color:
                action.setText(f"✓ {color_data['name']}")
            action.triggered.connect(lambda checked, c=color_name: self._change_color(c))
            color_menu.addAction(action)

        menu.addMenu(color_menu)
        menu.addSeparator()

        # Favorito
        fav_action = QAction("⭐ Favorito" if self.task.is_favorite else "☆ Favorito", self)
        fav_action.triggered.connect(self._toggle_favorite)
        menu.addAction(fav_action)

        # Fixar
        pin_action = QAction("📌 Fixar" if self.task.is_pinned else "📍 Fixar", self)
        pin_action.triggered.connect(self._toggle_pin)
        menu.addAction(pin_action)

        menu.addSeparator()

        # Deletar
        delete_action = QAction("🗑️ Deletar", self)
        delete_action.triggered.connect(self._on_delete)
        menu.addAction(delete_action)

        # Mostrar menu na posição do botão
        menu.exec_(self.menu_btn.mapToGlobal(self.menu_btn.rect().bottomLeft()))

    def _on_text_change(self):
        """Callback quando o texto é alterado"""
        new_text = self.text_area.toPlainText()
        self.task.update_text(new_text)
        if self.on_update_callback:
            self.on_update_callback(self.task)

    def _on_delete(self):
        """Callback quando o botão de deletar é clicado"""
        if self.on_delete_callback:
            self.on_delete_callback(self.task.id)

    def _toggle_favorite(self):
        """Alterna o estado de favorito"""
        self.task.is_favorite = not self.task.is_favorite
        if self.on_update_callback:
            self.on_update_callback(self.task)

    def _toggle_pin(self):
        """Alterna o estado de fixação"""
        self.task.is_pinned = not self.task.is_pinned
        if self.on_update_callback:
            self.on_update_callback(self.task)
    
    def _change_color(self, color_name: str):
        """Altera a cor do post-it"""
        self.task.color = color_name
        new_color = PostItColors.get_color(color_name)

        # Atualiza a cor de fundo do container
        container = self.findChild(QWidget)
        if container:
            container.setStyleSheet(f"""
                QWidget {{
                    background-color: {new_color};
                    border-radius: 12px;
                    border: none;
                }}
            """)

        if self.on_update_callback:
            self.on_update_callback(self.task)
        if self.on_color_change_callback:
            self.on_color_change_callback(self.task)

