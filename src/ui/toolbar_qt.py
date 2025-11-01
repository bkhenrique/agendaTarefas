"""
Barra de ferramentas usando PyQt5
"""
from PyQt5.QtWidgets import (QWidget, QHBoxLayout, QPushButton, QLabel, 
                              QMessageBox, QMenu)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont
from typing import Callable, Optional
from .styles import Colors, PostItColors, Fonts


class Toolbar(QWidget):
    """Barra de ferramentas com botões de ação"""
    
    def __init__(
        self,
        parent,
        on_new_postit: Optional[Callable] = None,
        on_clear_all: Optional[Callable] = None,
        on_toggle_theme: Optional[Callable] = None
    ):
        super().__init__(parent)
        
        self.on_new_postit_callback = on_new_postit
        self.on_clear_all_callback = on_clear_all
        self.on_toggle_theme_callback = on_toggle_theme
        
        self.task_count = 0
        
        # Configurar o widget
        self.setFixedHeight(50)
        self.setStyleSheet(f"""
            QWidget {{
                background-color: {Colors.TOOLBAR_BG};
                border-bottom: 1px solid {Colors.BORDER};
            }}
        """)
        
        # Criar interface
        self._create_widgets()
    
    def _create_widgets(self):
        """Cria os widgets da toolbar"""
        layout = QHBoxLayout(self)
        layout.setContentsMargins(10, 5, 10, 5)
        layout.setSpacing(10)
        
        # Botão Novo Post-it
        new_btn = QPushButton("+ Novo Post-it")
        new_btn.setFixedHeight(35)
        new_btn.setStyleSheet(f"""
            QPushButton {{
                background-color: {Colors.BUTTON_PRIMARY};
                color: white;
                border: none;
                border-radius: 5px;
                padding: 5px 15px;
                font-weight: bold;
                font-size: {Fonts.SIZE_NORMAL}px;
            }}
            QPushButton:hover {{
                background-color: {Colors.BUTTON_PRIMARY_HOVER};
            }}
        """)
        new_btn.clicked.connect(self._on_new_postit)
        new_btn.setCursor(Qt.PointingHandCursor)
        layout.addWidget(new_btn)
        
        # Botão Cores (com menu dropdown)
        colors_btn = QPushButton("Cores")
        colors_btn.setFixedHeight(35)
        colors_btn.setStyleSheet(f"""
            QPushButton {{
                background-color: {Colors.BUTTON_SECONDARY};
                color: {Colors.TEXT_DARK};
                border: 1px solid {Colors.BORDER};
                border-radius: 5px;
                padding: 5px 15px;
                font-size: {Fonts.SIZE_NORMAL}px;
            }}
            QPushButton:hover {{
                background-color: {Colors.BUTTON_SECONDARY_HOVER};
            }}
        """)
        colors_btn.setCursor(Qt.PointingHandCursor)
        
        # Menu de cores
        colors_menu = QMenu(self)
        for color_name in PostItColors.get_all_colors():
            color_data = PostItColors.COLORS[color_name]
            action = colors_menu.addAction(f"{color_data['emoji']} {color_data['name']}")
            action.triggered.connect(lambda checked, c=color_name: self._on_new_postit_with_color(c))
        
        colors_btn.setMenu(colors_menu)
        layout.addWidget(colors_btn)
        
        # Botão Limpar Tudo
        clear_btn = QPushButton("Limpar Tudo")
        clear_btn.setFixedHeight(35)
        clear_btn.setStyleSheet(f"""
            QPushButton {{
                background-color: {Colors.BUTTON_DELETE};
                color: white;
                border: none;
                border-radius: 5px;
                padding: 5px 15px;
                font-size: {Fonts.SIZE_NORMAL}px;
            }}
            QPushButton:hover {{
                background-color: {Colors.BUTTON_DELETE_HOVER};
            }}
        """)
        clear_btn.clicked.connect(self._on_clear_all)
        clear_btn.setCursor(Qt.PointingHandCursor)
        layout.addWidget(clear_btn)
        
        # Espaçador
        layout.addStretch()
        
        # Contador de tarefas
        self.count_label = QLabel("0 tarefas")
        font = QFont(Fonts.FAMILY, Fonts.SIZE_NORMAL)
        font.setBold(True)
        self.count_label.setFont(font)
        self.count_label.setStyleSheet(f"""
            QLabel {{
                color: {Colors.TEXT_DARK};
                padding: 5px 10px;
            }}
        """)
        layout.addWidget(self.count_label)
        
        # Botão Tema
        theme_btn = QPushButton("Tema")
        theme_btn.setFixedHeight(35)
        theme_btn.setStyleSheet(f"""
            QPushButton {{
                background-color: {Colors.BUTTON_SECONDARY};
                color: {Colors.TEXT_DARK};
                border: 1px solid {Colors.BORDER};
                border-radius: 5px;
                padding: 5px 15px;
                font-size: {Fonts.SIZE_NORMAL}px;
            }}
            QPushButton:hover {{
                background-color: {Colors.BUTTON_SECONDARY_HOVER};
            }}
        """)
        theme_btn.clicked.connect(self._on_toggle_theme)
        theme_btn.setCursor(Qt.PointingHandCursor)
        layout.addWidget(theme_btn)
    
    def _on_new_postit(self):
        """Callback para criar novo post-it"""
        if self.on_new_postit_callback:
            self.on_new_postit_callback()
    
    def _on_new_postit_with_color(self, color: str):
        """Callback para criar novo post-it com cor específica"""
        if self.on_new_postit_callback:
            self.on_new_postit_callback(color)
    
    def _on_clear_all(self):
        """Callback para limpar todos os post-its"""
        if self.task_count == 0:
            QMessageBox.information(
                self,
                "Nenhuma tarefa",
                "Não há tarefas para limpar."
            )
            return
        
        reply = QMessageBox.question(
            self,
            "Confirmar",
            f"Tem certeza que deseja deletar todas as {self.task_count} tarefas?",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No
        )
        
        if reply == QMessageBox.Yes:
            if self.on_clear_all_callback:
                self.on_clear_all_callback()
    
    def _on_toggle_theme(self):
        """Callback para alternar tema"""
        QMessageBox.information(
            self,
            "Tema",
            "Funcionalidade de tema será implementada em breve!"
        )
        if self.on_toggle_theme_callback:
            self.on_toggle_theme_callback()
    
    def update_count(self, count: int):
        """Atualiza o contador de tarefas"""
        self.task_count = count
        text = "1 tarefa" if count == 1 else f"{count} tarefas"
        self.count_label.setText(text)

