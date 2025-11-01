"""
Barra de ferramentas do aplicativo usando Tkinter puro
"""
import tkinter as tk
from tkinter import simpledialog, messagebox
from typing import Callable, Optional
from .styles import Colors, Dimensions, Fonts


class Toolbar(tk.Frame):
    """Barra de ferramentas com botões de ação"""
    
    def __init__(
        self,
        parent,
        on_new_task: Optional[Callable] = None,
        on_clear_all: Optional[Callable] = None,
        on_toggle_theme: Optional[Callable] = None,
        **kwargs
    ):
        """
        Inicializa a toolbar
        
        Args:
            parent: Widget pai
            on_new_task: Callback para criar nova tarefa
            on_clear_all: Callback para limpar todas as tarefas
            on_toggle_theme: Callback para alternar tema
        """
        super().__init__(
            parent,
            height=Dimensions.TOOLBAR_HEIGHT,
            bg="#FFFFFF",
            relief=tk.FLAT,
            **kwargs
        )
        
        self.on_new_task_callback = on_new_task
        self.on_clear_all_callback = on_clear_all
        self.on_toggle_theme_callback = on_toggle_theme
        
        self._create_widgets()
    
    def _create_widgets(self):
        """Cria os widgets da toolbar"""
        # Frame esquerdo (botões principais)
        left_frame = tk.Frame(self, bg=self.cget("bg"))
        left_frame.pack(side="left", padx=10, pady=5)
        
        # Botão Novo Post-it
        self.new_btn = tk.Button(
            left_frame,
            text="+ Novo Post-it",
            width=15,
            height=1,
            font=(Fonts.FAMILY, Fonts.SIZE_NORMAL, Fonts.WEIGHT_BOLD),
            bg=Colors.ACCENT_LIGHT,
            fg="white",
            relief=tk.FLAT,
            cursor="hand2",
            command=self._on_new_task
        )
        self.new_btn.pack(side="left", padx=5)
        
        # Separador
        separator1 = tk.Frame(left_frame, width=2, height=30, bg=Colors.BORDER)
        separator1.pack(side="left", padx=10)
        
        # Botão de cores (menu dropdown simulado)
        self.colors_btn = tk.Button(
            left_frame,
            text="Cores",
            width=8,
            height=1,
            font=(Fonts.FAMILY, Fonts.SIZE_NORMAL),
            bg=self.cget("bg"),
            relief=tk.RAISED,
            cursor="hand2",
            command=self._show_color_info
        )
        self.colors_btn.pack(side="left", padx=5)
        
        # Botão Limpar Tudo
        self.clear_btn = tk.Button(
            left_frame,
            text="Limpar Tudo",
            width=12,
            height=1,
            font=(Fonts.FAMILY, Fonts.SIZE_NORMAL),
            bg=Colors.BUTTON_DELETE,
            fg="white",
            relief=tk.FLAT,
            cursor="hand2",
            command=self._on_clear_all
        )
        self.clear_btn.pack(side="left", padx=5)
        
        # Frame central (título)
        center_frame = tk.Frame(self, bg=self.cget("bg"))
        center_frame.pack(side="left", expand=True, fill="x")
        
        self.title_label = tk.Label(
            center_frame,
            text="Agenda Tarefas",
            font=(Fonts.FAMILY, Fonts.SIZE_TITLE, Fonts.WEIGHT_BOLD),
            fg=Colors.ACCENT_LIGHT,
            bg=self.cget("bg")
        )
        self.title_label.pack(expand=True)
        
        # Frame direito (configurações)
        right_frame = tk.Frame(self, bg=self.cget("bg"))
        right_frame.pack(side="right", padx=10, pady=5)
        
        # Label de contador de tarefas
        self.task_count_label = tk.Label(
            right_frame,
            text="0 tarefas",
            font=(Fonts.FAMILY, Fonts.SIZE_NORMAL),
            fg=Colors.TEXT_LIGHT,
            bg=self.cget("bg")
        )
        self.task_count_label.pack(side="left", padx=10)
        
        # Separador
        separator2 = tk.Frame(right_frame, width=2, height=30, bg=Colors.BORDER)
        separator2.pack(side="left", padx=10)
        
        # Botão de tema
        self.theme_btn = tk.Button(
            right_frame,
            text="Tema",
            width=8,
            height=1,
            font=(Fonts.FAMILY, Fonts.SIZE_NORMAL),
            bg=self.cget("bg"),
            relief=tk.RAISED,
            cursor="hand2",
            command=self._on_toggle_theme
        )
        self.theme_btn.pack(side="left", padx=5)
    
    def _on_new_task(self):
        """Callback para criar nova tarefa"""
        if self.on_new_task_callback:
            self.on_new_task_callback()
    
    def _on_clear_all(self):
        """Callback para limpar todas as tarefas"""
        if self.on_clear_all_callback:
            # Confirmação antes de limpar
            response = messagebox.askyesno(
                "Confirmar Limpeza",
                "Tem certeza que deseja deletar todas as tarefas?\n\nEsta ação não pode ser desfeita.",
                icon="warning"
            )
            
            if response:
                self.on_clear_all_callback()
    
    def _on_toggle_theme(self):
        """Callback para alternar tema"""
        if self.on_toggle_theme_callback:
            self.on_toggle_theme_callback()
    
    def _show_color_info(self):
        """Mostra informações sobre as cores"""
        info_text = """Cores dos Post-its:

Amarelo - Tarefas gerais
Rosa - Urgente
Azul - Trabalho
Verde - Pessoal
Roxo - Ideias
Laranja - Lembretes

Você pode alterar a cor de cada post-it
clicando nos círculos coloridos na parte
inferior do post-it."""
        
        messagebox.showinfo("Cores dos Post-its", info_text)
    
    def update_task_count(self, count: int):
        """
        Atualiza o contador de tarefas
        
        Args:
            count: Número de tarefas
        """
        text = f"{count} tarefa" if count == 1 else f"{count} tarefas"
        self.task_count_label.configure(text=text)

