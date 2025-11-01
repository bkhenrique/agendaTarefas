"""
Janela principal do aplicativo usando Tkinter puro
"""
import tkinter as tk
from typing import List
import random
from ..models.task import Task
from ..utils.storage import Storage
from .toolbar_tk import Toolbar
from .postit_widget_tk import PostItWidget
from .styles import Colors, Dimensions, PostItColors


class MainWindow(tk.Tk):
    """Janela principal do aplicativo Agenda Tarefas"""
    
    def __init__(self):
        """Inicializa a janela principal"""
        super().__init__()
        
        # Configurações da janela
        self.title("Agenda Tarefas")
        self.geometry("1200x800")
        self.minsize(Dimensions.WINDOW_MIN_WIDTH, Dimensions.WINDOW_MIN_HEIGHT)
        
        # Sistema de storage
        self.storage = Storage()
        
        # Lista de tarefas e widgets
        self.tasks: List[Task] = []
        self.postit_widgets: List[PostItWidget] = []
        
        # Tema atual
        self.current_theme = "light"
        
        # Criar interface
        self._create_widgets()
        
        # Carregar tarefas salvas
        self._load_tasks()
        
        # Auto-save a cada 30 segundos
        self._setup_autosave()
        
        # Bind para salvar ao fechar
        self.protocol("WM_DELETE_WINDOW", self._on_closing)
    
    def _create_widgets(self):
        """Cria os widgets da janela principal"""
        # Toolbar
        self.toolbar = Toolbar(
            self,
            on_new_task=self._create_new_task,
            on_clear_all=self._clear_all_tasks,
            on_toggle_theme=self._toggle_theme
        )
        self.toolbar.pack(side="top", fill="x")
        
        # Área de trabalho (canvas para os post-its)
        self.workspace = tk.Frame(
            self,
            bg=Colors.BG_LIGHT
        )
        self.workspace.pack(side="top", fill="both", expand=True)
    
    def _create_new_task(self, color: str = None):
        """
        Cria uma nova tarefa
        
        Args:
            color: Cor do post-it (aleatória se não especificada)
        """
        # Escolhe cor aleatória se não especificada
        if color is None:
            color = random.choice(PostItColors.get_all_colors())
        
        # Calcula posição aleatória (evitando sobreposição total)
        workspace_width = self.workspace.winfo_width()
        workspace_height = self.workspace.winfo_height()
        
        # Garante que a janela já foi renderizada
        if workspace_width <= 1:
            workspace_width = 1000
        if workspace_height <= 1:
            workspace_height = 600
        
        # Posição aleatória com margem
        margin = 50
        max_x = workspace_width - Dimensions.POSTIT_WIDTH - margin
        max_y = workspace_height - Dimensions.POSTIT_HEIGHT - margin
        
        x = random.randint(margin, max(margin, max_x))
        y = random.randint(margin, max(margin, max_y))
        
        # Cria a tarefa
        task = Task(
            text="Nova tarefa...",
            color=color,
            x=x,
            y=y,
            width=Dimensions.POSTIT_WIDTH,
            height=Dimensions.POSTIT_HEIGHT
        )
        
        # Adiciona à lista
        self.tasks.append(task)
        
        # Cria o widget
        self._create_postit_widget(task)
        
        # Atualiza contador
        self._update_task_count()
        
        # Salva
        self._save_tasks()
    
    def _create_postit_widget(self, task: Task):
        """
        Cria um widget de post-it para uma tarefa
        
        Args:
            task: Objeto Task
        """
        widget = PostItWidget(
            self.workspace,
            task=task,
            on_delete=self._delete_task,
            on_update=self._on_task_update,
            on_color_change=self._on_color_change
        )
        
        self.postit_widgets.append(widget)
    
    def _delete_task(self, task: Task):
        """
        Deleta uma tarefa
        
        Args:
            task: Tarefa a ser deletada
        """
        # Remove da lista
        if task in self.tasks:
            self.tasks.remove(task)
        
        # Remove o widget
        for widget in self.postit_widgets:
            if widget.task.id == task.id:
                self.postit_widgets.remove(widget)
                break
        
        # Atualiza contador
        self._update_task_count()
        
        # Salva
        self._save_tasks()
    
    def _on_task_update(self, task: Task):
        """
        Callback quando uma tarefa é atualizada
        
        Args:
            task: Tarefa atualizada
        """
        # Salva automaticamente
        self._save_tasks()
    
    def _on_color_change(self, task: Task):
        """
        Callback quando a cor de uma tarefa é alterada
        
        Args:
            task: Tarefa com cor alterada
        """
        # Salva automaticamente
        self._save_tasks()
    
    def _clear_all_tasks(self):
        """Limpa todas as tarefas"""
        # Destroi todos os widgets
        for widget in self.postit_widgets:
            widget.destroy()
        
        # Limpa as listas
        self.tasks.clear()
        self.postit_widgets.clear()
        
        # Atualiza contador
        self._update_task_count()
        
        # Salva
        self._save_tasks()
    
    def _toggle_theme(self):
        """Alterna entre tema claro e escuro"""
        if self.current_theme == "light":
            self.current_theme = "dark"
            self.workspace.configure(bg=Colors.BG_DARK)
            self.toolbar.configure(bg="#2C2C2C")
            self.toolbar.title_label.configure(bg="#2C2C2C", fg=Colors.ACCENT_DARK)
            self.toolbar.task_count_label.configure(bg="#2C2C2C", fg=Colors.TEXT_DARK)
        else:
            self.current_theme = "light"
            self.workspace.configure(bg=Colors.BG_LIGHT)
            self.toolbar.configure(bg="#FFFFFF")
            self.toolbar.title_label.configure(bg="#FFFFFF", fg=Colors.ACCENT_LIGHT)
            self.toolbar.task_count_label.configure(bg="#FFFFFF", fg=Colors.TEXT_LIGHT)
    
    def _update_task_count(self):
        """Atualiza o contador de tarefas na toolbar"""
        self.toolbar.update_task_count(len(self.tasks))
    
    def _save_tasks(self):
        """Salva todas as tarefas no arquivo JSON"""
        tasks_data = [task.to_dict() for task in self.tasks]
        self.storage.save_tasks(tasks_data)
    
    def _load_tasks(self):
        """Carrega as tarefas do arquivo JSON"""
        tasks_data = self.storage.load_tasks()
        
        for task_dict in tasks_data:
            task = Task.from_dict(task_dict)
            self.tasks.append(task)
            self._create_postit_widget(task)
        
        # Atualiza contador
        self._update_task_count()
    
    def _setup_autosave(self):
        """Configura o auto-save periódico"""
        def autosave():
            self._save_tasks()
            self.after(30000, autosave)
        
        self.after(30000, autosave)
    
    def _on_closing(self):
        """Callback ao fechar a janela"""
        # Salva antes de fechar
        self._save_tasks()
        
        # Fecha a janela
        self.destroy()
    
    def run(self):
        """Inicia o loop principal da aplicação"""
        self.mainloop()

