"""
Barra de ferramentas do aplicativo
"""
import customtkinter as ctk
from typing import Callable, Optional
from .styles import Colors, Dimensions, Fonts


class Toolbar(ctk.CTkFrame):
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
            corner_radius=0,
            **kwargs
        )
        
        self.on_new_task_callback = on_new_task
        self.on_clear_all_callback = on_clear_all
        self.on_toggle_theme_callback = on_toggle_theme
        
        self._create_widgets()
    
    def _create_widgets(self):
        """Cria os widgets da toolbar"""
        # Frame esquerdo (botões principais)
        left_frame = ctk.CTkFrame(self, fg_color="transparent")
        left_frame.pack(side="left", padx=10, pady=5)
        
        # Botão Novo Post-it
        self.new_btn = ctk.CTkButton(
            left_frame,
            text="+ Novo Post-it",
            width=120,
            height=35,
            font=(Fonts.FAMILY, Fonts.SIZE_NORMAL, Fonts.WEIGHT_BOLD),
            fg_color=Colors.ACCENT_LIGHT,
            hover_color=Colors.BUTTON_HOVER,
            command=self._on_new_task
        )
        self.new_btn.pack(side="left", padx=5)
        
        # Separador
        separator1 = ctk.CTkFrame(left_frame, width=2, height=30, fg_color=Colors.BORDER)
        separator1.pack(side="left", padx=10)
        
        # Botão de cores (menu dropdown simulado)
        self.colors_btn = ctk.CTkButton(
            left_frame,
            text="Cores",
            width=80,
            height=35,
            font=(Fonts.FAMILY, Fonts.SIZE_NORMAL),
            fg_color="transparent",
            border_width=1,
            border_color=Colors.BORDER,
            hover_color=Colors.BUTTON_HOVER,
            command=self._show_color_info
        )
        self.colors_btn.pack(side="left", padx=5)
        
        # Botão Limpar Tudo
        self.clear_btn = ctk.CTkButton(
            left_frame,
            text="Limpar Tudo",
            width=100,
            height=35,
            font=(Fonts.FAMILY, Fonts.SIZE_NORMAL),
            fg_color=Colors.BUTTON_DELETE,
            hover_color=Colors.BUTTON_DELETE_HOVER,
            command=self._on_clear_all
        )
        self.clear_btn.pack(side="left", padx=5)
        
        # Frame central (título)
        center_frame = ctk.CTkFrame(self, fg_color="transparent")
        center_frame.pack(side="left", expand=True, fill="x")
        
        self.title_label = ctk.CTkLabel(
            center_frame,
            text="Agenda Tarefas",
            font=(Fonts.FAMILY, Fonts.SIZE_TITLE, Fonts.WEIGHT_BOLD),
            text_color=Colors.ACCENT_LIGHT
        )
        self.title_label.pack(expand=True)
        
        # Frame direito (configurações)
        right_frame = ctk.CTkFrame(self, fg_color="transparent")
        right_frame.pack(side="right", padx=10, pady=5)
        
        # Label de contador de tarefas
        self.task_count_label = ctk.CTkLabel(
            right_frame,
            text="0 tarefas",
            font=(Fonts.FAMILY, Fonts.SIZE_NORMAL),
            text_color=Colors.TEXT_LIGHT
        )
        self.task_count_label.pack(side="left", padx=10)
        
        # Separador
        separator2 = ctk.CTkFrame(right_frame, width=2, height=30, fg_color=Colors.BORDER)
        separator2.pack(side="left", padx=10)
        
        # Botão de tema
        self.theme_btn = ctk.CTkButton(
            right_frame,
            text="Tema",
            width=70,
            height=35,
            font=(Fonts.FAMILY, Fonts.SIZE_NORMAL),
            fg_color="transparent",
            border_width=1,
            border_color=Colors.BORDER,
            hover_color=Colors.BUTTON_HOVER,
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
            dialog = ctk.CTkInputDialog(
                text="Digite 'CONFIRMAR' para deletar todas as tarefas:",
                title="Confirmar Limpeza"
            )
            response = dialog.get_input()
            
            if response == "CONFIRMAR":
                self.on_clear_all_callback()
    
    def _on_toggle_theme(self):
        """Callback para alternar tema"""
        if self.on_toggle_theme_callback:
            self.on_toggle_theme_callback()
    
    def _show_color_info(self):
        """Mostra informações sobre as cores"""
        info_text = """
Cores dos Post-its:

Amarelo - Tarefas gerais
Rosa - Urgente
Azul - Trabalho
Verde - Pessoal
Roxo - Ideias
Laranja - Lembretes

Você pode alterar a cor de cada post-it
clicando nos círculos coloridos na parte
inferior do post-it.
        """
        
        dialog = ctk.CTkToplevel()
        dialog.title("Cores dos Post-its")
        dialog.geometry("350x300")
        dialog.resizable(False, False)
        
        label = ctk.CTkLabel(
            dialog,
            text=info_text,
            font=(Fonts.FAMILY, Fonts.SIZE_NORMAL),
            justify="left"
        )
        label.pack(padx=20, pady=20)
        
        close_btn = ctk.CTkButton(
            dialog,
            text="Fechar",
            command=dialog.destroy,
            width=100
        )
        close_btn.pack(pady=10)
        
        dialog.transient(self.master)
        dialog.grab_set()
    
    def update_task_count(self, count: int):
        """
        Atualiza o contador de tarefas
        
        Args:
            count: Número de tarefas
        """
        text = f"{count} tarefa" if count == 1 else f"{count} tarefas"
        self.task_count_label.configure(text=text)

