"""
Gerenciador principal do aplicativo usando PyQt5
"""
from PyQt5.QtWidgets import QApplication, QSystemTrayIcon, QMenu, QAction
from PyQt5.QtCore import QTimer
from PyQt5.QtGui import QIcon, QPixmap, QPainter, QColor, QFont
from typing import List, Dict
import random
import sys

from ..models.task import Task
from ..utils.storage import Storage
from .postit_widget_qt import PostItWidget
from .control_window import ControlWindow
from .styles import PostItColors, Dimensions


class MainWindow:
    """Gerenciador principal da aplicação"""

    def __init__(self):
        # Storage
        self.storage = Storage()

        # Lista de tarefas e widgets
        self.tasks: List[Task] = []
        self.postit_widgets: Dict[str, PostItWidget] = {}

        # Criar janela de controle
        self.control_window = ControlWindow(
            on_new_postit=self._create_new_postit,
            on_clear_all=self._clear_all_tasks,
            on_exit=self._exit_app
        )

        # Criar ícone na bandeja do sistema
        self._create_tray_icon()

        # Carregar tarefas salvas
        self._load_tasks()

        # Auto-save a cada 30 segundos
        self.auto_save_timer = QTimer()
        self.auto_save_timer.timeout.connect(self._auto_save)
        self.auto_save_timer.start(30000)

        print("Agenda Tarefas iniciado com sucesso!")

    def _create_tray_icon(self):
        """Cria o ícone na bandeja do sistema"""
        # Criar um ícone simples com texto
        pixmap = QPixmap(64, 64)
        pixmap.fill(QColor(0, 0, 0, 0))  # Transparente

        painter = QPainter(pixmap)
        painter.setRenderHint(QPainter.Antialiasing)

        # Desenhar um círculo amarelo
        painter.setBrush(QColor("#FFF9C4"))
        painter.setPen(QColor("#37474F"))
        painter.drawEllipse(4, 4, 56, 56)

        # Desenhar texto
        painter.setFont(QFont("Arial", 32, QFont.Bold))
        painter.drawText(pixmap.rect(), 0x84, "📝")  # AlignCenter
        painter.end()

        icon = QIcon(pixmap)

        # Criar o tray icon
        self.tray_icon = QSystemTrayIcon(icon)
        self.tray_icon.setToolTip("Agenda Tarefas")

        # Criar menu
        tray_menu = QMenu()

        # Ação: Mostrar/Esconder Controle
        show_action = QAction("Mostrar Controle", tray_menu)
        show_action.triggered.connect(self._toggle_control_window)
        tray_menu.addAction(show_action)

        tray_menu.addSeparator()

        # Ação: Novo Post-it
        new_action = QAction("+ Novo Post-it", tray_menu)
        new_action.triggered.connect(self._create_new_postit)
        tray_menu.addAction(new_action)

        tray_menu.addSeparator()

        # Ação: Sair
        quit_action = QAction("Sair", tray_menu)
        quit_action.triggered.connect(self._exit_app)
        tray_menu.addAction(quit_action)

        self.tray_icon.setContextMenu(tray_menu)

        # Ao clicar no ícone, mostra/esconde a janela de controle
        self.tray_icon.activated.connect(self._on_tray_icon_clicked)

        # Mostrar o ícone
        self.tray_icon.show()

        print("Ícone na bandeja do sistema criado!")

    def _toggle_control_window(self):
        """Mostra ou esconde a janela de controle"""
        if self.control_window.isVisible():
            self.control_window.hide()
        else:
            self.control_window.show()
            self.control_window.raise_()
            self.control_window.activateWindow()

    def _on_tray_icon_clicked(self, reason):
        """Callback quando o ícone da bandeja é clicado"""
        if reason == QSystemTrayIcon.Trigger:  # Clique simples
            self._toggle_control_window()

    def _create_new_postit(self, color: str = None):
        """Cria um novo post-it"""
        # Posição aleatória
        x = random.randint(50, 800)
        y = random.randint(100, 500)
        
        # Cor aleatória se não especificada
        if color is None:
            color = random.choice(PostItColors.get_all_colors())
        
        # Criar tarefa
        task = Task(
            text="Nova tarefa...",
            color=color,
            x=x,
            y=y,
            width=Dimensions.POSTIT_WIDTH,
            height=Dimensions.POSTIT_HEIGHT
        )
        
        # Adicionar à lista
        self.tasks.append(task)
        
        # Criar widget
        self._create_postit_widget(task)
        
        # Atualizar contador
        self._update_task_count()
        
        # Salvar
        self._save_tasks()
    
    def _create_postit_widget(self, task: Task):
        """Cria o widget visual para uma tarefa"""
        widget = PostItWidget(
            task,
            on_delete=self._delete_task,
            on_update=self._on_task_update,
            on_color_change=self._on_color_change
        )
        self.postit_widgets[task.id] = widget
    
    def _delete_task(self, task_id: str):
        """Deleta uma tarefa"""
        # Remover da lista
        self.tasks = [t for t in self.tasks if t.id != task_id]

        # Remover e fechar widget
        if task_id in self.postit_widgets:
            widget = self.postit_widgets[task_id]
            widget.close()
            del self.postit_widgets[task_id]

        # Atualizar contador
        self._update_task_count()

        # Salvar
        self._save_tasks()

        print(f"Tarefa {task_id} deletada. Total de tarefas: {len(self.tasks)}")
    
    def _clear_all_tasks(self):
        """Remove todas as tarefas"""
        # Limpar widgets
        for widget in self.postit_widgets.values():
            widget.deleteLater()
        
        # Limpar listas
        self.tasks.clear()
        self.postit_widgets.clear()
        
        # Atualizar contador
        self._update_task_count()
        
        # Salvar
        self._save_tasks()
    
    def _on_task_update(self, task: Task):
        """Callback quando uma tarefa é atualizada"""
        self._save_tasks()
    
    def _on_color_change(self, task: Task):
        """Callback quando a cor de uma tarefa muda"""
        pass
    
    def _toggle_theme(self):
        """Alterna entre tema claro e escuro"""
        pass
    
    def _update_task_count(self):
        """Atualiza o contador de tarefas na janela de controle"""
        self.control_window.update_count(len(self.tasks))
    
    def _save_tasks(self):
        """Salva as tarefas no storage"""
        tasks_dict = [task.to_dict() for task in self.tasks]
        self.storage.save_tasks(tasks_dict)
    
    def _load_tasks(self):
        """Carrega as tarefas do storage"""
        loaded_tasks_dict = self.storage.load_tasks()

        for task_dict in loaded_tasks_dict:
            task = Task.from_dict(task_dict)
            self.tasks.append(task)
            self._create_postit_widget(task)

        self._update_task_count()

        if len(loaded_tasks_dict) > 0:
            print(f"Carregadas {len(loaded_tasks_dict)} tarefas salvas")
    
    def _auto_save(self):
        """Auto-save periódico"""
        self._save_tasks()
        print("Auto-save realizado")

    def _exit_app(self):
        """Sai do aplicativo"""
        self._save_tasks()
        print("Tarefas salvas. Fechando aplicação...")
        QApplication.quit()

    def run(self):
        """Inicia a aplicação"""
        self.control_window.show()

