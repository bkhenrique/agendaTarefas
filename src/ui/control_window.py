"""
Janela de controle minimalista para gerenciar post-its
"""
from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QPushButton, 
                              QLabel, QMessageBox)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont
from typing import Callable, Optional
from .styles import Colors, Fonts


class ControlWindow(QWidget):
    """Janela de controle minimalista flutuante"""
    
    def __init__(
        self,
        on_new_postit: Optional[Callable] = None,
        on_clear_all: Optional[Callable] = None,
        on_exit: Optional[Callable] = None
    ):
        super().__init__()
        
        self.on_new_postit_callback = on_new_postit
        self.on_clear_all_callback = on_clear_all
        self.on_exit_callback = on_exit
        
        self.task_count = 0
        
        # Configurar janela
        self.setWindowTitle("Agenda Tarefas")
        # Janela normal que pode ficar em segundo plano
        
        # Tamanho fixo e compacto
        self.setFixedSize(280, 140)
        
        # Estilo moderno
        self.setStyleSheet(f"""
            QWidget {{
                background-color: {Colors.CONTROL_BG};
                border-radius: 12px;
            }}
        """)
        
        # Criar interface
        self._create_widgets()
        
        # Posicionar no canto superior direito
        from PyQt5.QtWidgets import QDesktopWidget
        screen = QDesktopWidget().screenGeometry()
        self.move(screen.width() - self.width() - 20, 20)
    
    def _create_widgets(self):
        """Cria os widgets da janela de controle"""
        layout = QVBoxLayout(self)
        layout.setContentsMargins(16, 16, 16, 16)
        layout.setSpacing(12)
        
        # Título
        title = QLabel("Agenda Tarefas")
        font = QFont("SF Pro Display", 16) if Fonts.FAMILY == "Segoe UI" else QFont(Fonts.FAMILY, 16)
        font.setBold(True)
        title.setFont(font)
        title.setStyleSheet(f"color: {Colors.POSTIT_TEXT};")
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)
        
        # Contador de tarefas
        self.count_label = QLabel("0 post-its")
        count_font = QFont("SF Pro Text", 12) if Fonts.FAMILY == "Segoe UI" else QFont(Fonts.FAMILY, 12)
        self.count_label.setFont(count_font)
        self.count_label.setStyleSheet(f"color: {Colors.POSTIT_TEXT}; opacity: 0.7;")
        self.count_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.count_label)
        
        # Botões
        buttons_layout = QHBoxLayout()
        buttons_layout.setSpacing(8)
        
        # Botão Novo
        new_btn = QPushButton("+ Novo")
        new_btn.setFixedHeight(36)
        new_btn.setStyleSheet(f"""
            QPushButton {{
                background-color: {Colors.BUTTON_PRIMARY};
                color: white;
                border: none;
                border-radius: 8px;
                padding: 8px 16px;
                font-weight: 600;
                font-size: 13px;
            }}
            QPushButton:hover {{
                background-color: {Colors.BUTTON_PRIMARY_HOVER};
            }}
        """)
        new_btn.clicked.connect(self._on_new_postit)
        new_btn.setCursor(Qt.PointingHandCursor)
        buttons_layout.addWidget(new_btn)
        
        # Botão Limpar
        clear_btn = QPushButton("Limpar")
        clear_btn.setFixedHeight(36)
        clear_btn.setStyleSheet(f"""
            QPushButton {{
                background-color: {Colors.BUTTON_SECONDARY};
                color: {Colors.POSTIT_TEXT};
                border: 1px solid {Colors.BORDER};
                border-radius: 8px;
                padding: 8px 16px;
                font-weight: 600;
                font-size: 13px;
            }}
            QPushButton:hover {{
                background-color: {Colors.BUTTON_SECONDARY_HOVER};
            }}
        """)
        clear_btn.clicked.connect(self._on_clear_all)
        clear_btn.setCursor(Qt.PointingHandCursor)
        buttons_layout.addWidget(clear_btn)
        
        layout.addLayout(buttons_layout)
        
        # Botão Sair
        exit_btn = QPushButton("Sair")
        exit_btn.setFixedHeight(32)
        exit_btn.setStyleSheet(f"""
            QPushButton {{
                background-color: transparent;
                color: {Colors.BUTTON_DELETE};
                border: none;
                border-radius: 6px;
                font-size: 12px;
            }}
            QPushButton:hover {{
                background-color: rgba(239, 83, 80, 0.1);
            }}
        """)
        exit_btn.clicked.connect(self._on_exit)
        exit_btn.setCursor(Qt.PointingHandCursor)
        layout.addWidget(exit_btn)

    def closeEvent(self, event):
        """Quando fechar a janela, apenas esconde ao invés de fechar"""
        event.ignore()
        self.hide()

    def _on_new_postit(self):
        """Callback para criar novo post-it"""
        if self.on_new_postit_callback:
            self.on_new_postit_callback()
    
    def _on_clear_all(self):
        """Callback para limpar todos os post-its"""
        if self.task_count == 0:
            QMessageBox.information(
                self,
                "Nenhuma tarefa",
                "Não há post-its para limpar."
            )
            return
        
        reply = QMessageBox.question(
            self,
            "Confirmar",
            f"Tem certeza que deseja deletar todos os {self.task_count} post-its?",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No
        )
        
        if reply == QMessageBox.Yes:
            if self.on_clear_all_callback:
                self.on_clear_all_callback()
    
    def _on_exit(self):
        """Callback para sair do aplicativo"""
        reply = QMessageBox.question(
            self,
            "Sair",
            "Deseja realmente sair do Agenda Tarefas?",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No
        )
        
        if reply == QMessageBox.Yes:
            if self.on_exit_callback:
                self.on_exit_callback()
    
    def update_count(self, count: int):
        """Atualiza o contador de tarefas"""
        self.task_count = count
        text = "1 post-it" if count == 1 else f"{count} post-its"
        self.count_label.setText(text)

