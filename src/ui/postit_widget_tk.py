"""
Widget de Post-it individual usando Tkinter puro
"""
import tkinter as tk
from tkinter import font as tkfont
from typing import Callable, Optional
from ..models.task import Task
from .styles import Colors, PostItColors, Dimensions, Fonts


class PostItWidget(tk.Frame):
    """Widget que representa um post-it individual"""
    
    def __init__(
        self,
        parent,
        task: Task,
        on_delete: Optional[Callable] = None,
        on_update: Optional[Callable] = None,
        on_color_change: Optional[Callable] = None,
        **kwargs
    ):
        """
        Inicializa o widget de post-it
        
        Args:
            parent: Widget pai
            task: Objeto Task associado
            on_delete: Callback quando o post-it é deletado
            on_update: Callback quando o post-it é atualizado
            on_color_change: Callback quando a cor é alterada
        """
        super().__init__(
            parent,
            width=task.width,
            height=task.height,
            bg=PostItColors.get_color(task.color),
            highlightbackground=Colors.BORDER,
            highlightthickness=1,
            **kwargs
        )
        
        self.task = task
        self.on_delete_callback = on_delete
        self.on_update_callback = on_update
        self.on_color_change_callback = on_color_change
        
        # Variáveis para drag & drop
        self._drag_start_x = 0
        self._drag_start_y = 0
        self._is_dragging = False
        
        # Configurar o widget
        self.place(x=task.x, y=task.y)
        
        # Criar interface
        self._create_widgets()
        self._setup_bindings()
    
    def _create_widgets(self):
        """Cria os widgets internos do post-it"""
        # Frame do cabeçalho
        self.header_frame = tk.Frame(
            self,
            height=30,
            bg=self.cget("bg")
        )
        self.header_frame.pack(fill="x", padx=5, pady=(5, 0))
        self.header_frame.pack_propagate(False)
        
        # Botão de favorito
        self.favorite_btn = tk.Button(
            self.header_frame,
            text="⭐" if self.task.is_favorite else "☆",
            width=2,
            height=1,
            bg=self.cget("bg"),
            relief=tk.FLAT,
            command=self._toggle_favorite,
            cursor="hand2"
        )
        self.favorite_btn.pack(side="left", padx=2)
        
        # Botão de pin
        self.pin_btn = tk.Button(
            self.header_frame,
            text="📌" if self.task.is_pinned else "📍",
            width=2,
            height=1,
            bg=self.cget("bg"),
            relief=tk.FLAT,
            command=self._toggle_pin,
            cursor="hand2"
        )
        self.pin_btn.pack(side="left", padx=2)
        
        # Espaçador
        spacer = tk.Frame(self.header_frame, bg=self.cget("bg"))
        spacer.pack(side="left", fill="x", expand=True)
        
        # Botão de deletar
        self.delete_btn = tk.Button(
            self.header_frame,
            text="✕",
            width=2,
            height=1,
            bg=Colors.BUTTON_DELETE,
            fg="white",
            relief=tk.FLAT,
            command=self._on_delete,
            cursor="hand2",
            font=(Fonts.FAMILY, 10, "bold")
        )
        self.delete_btn.pack(side="right", padx=2)
        
        # Área de texto
        text_font = tkfont.Font(family=Fonts.FAMILY, size=Fonts.SIZE_NORMAL)
        self.text_area = tk.Text(
            self,
            bg=self.cget("bg"),
            fg=Colors.POSTIT_TEXT_DARK,
            font=text_font,
            wrap="word",
            relief=tk.FLAT,
            padx=5,
            pady=5
        )
        self.text_area.pack(fill="both", expand=True, padx=10, pady=(0, 10))
        self.text_area.insert("1.0", self.task.text)
        
        # Bind para atualizar texto
        self.text_area.bind("<KeyRelease>", self._on_text_change)
        
        # Frame do rodapé (para seletor de cor)
        self.footer_frame = tk.Frame(
            self,
            height=25,
            bg=self.cget("bg")
        )
        self.footer_frame.pack(fill="x", padx=5, pady=(0, 5))
        self.footer_frame.pack_propagate(False)
        
        # Botões de cores
        self._create_color_buttons()
    
    def _create_color_buttons(self):
        """Cria os botões de seleção de cor"""
        colors = PostItColors.get_all_colors()
        
        for color_name in colors:
            color_data = PostItColors.COLORS[color_name]
            btn = tk.Button(
                self.footer_frame,
                bg=color_data["bg"],
                width=2,
                height=1,
                relief=tk.RAISED if color_name == self.task.color else tk.FLAT,
                command=lambda c=color_name: self._change_color(c),
                cursor="hand2"
            )
            btn.pack(side="left", padx=2)
    
    def _setup_bindings(self):
        """Configura os eventos de mouse para drag & drop"""
        # Bind no header para arrastar
        self.header_frame.bind("<Button-1>", self._start_drag)
        self.header_frame.bind("<B1-Motion>", self._on_drag)
        self.header_frame.bind("<ButtonRelease-1>", self._stop_drag)
    
    def _start_drag(self, event):
        """Inicia o arrasto do post-it"""
        self._is_dragging = True
        self._drag_start_x = event.x
        self._drag_start_y = event.y
        self.lift()
    
    def _on_drag(self, event):
        """Processa o movimento de arrasto"""
        if self._is_dragging:
            # Calcula nova posição
            x = self.winfo_x() + event.x - self._drag_start_x
            y = self.winfo_y() + event.y - self._drag_start_y
            
            # Move o widget
            self.place(x=x, y=y)
    
    def _stop_drag(self, event):
        """Finaliza o arrasto e atualiza a posição"""
        if self._is_dragging:
            self._is_dragging = False
            
            # Atualiza a posição no modelo
            new_x = self.winfo_x()
            new_y = self.winfo_y()
            self.task.update_position(new_x, new_y)
            
            # Chama callback de atualização
            if self.on_update_callback:
                self.on_update_callback(self.task)
    
    def _on_text_change(self, event=None):
        """Callback quando o texto é alterado"""
        new_text = self.text_area.get("1.0", "end-1c")
        self.task.update_text(new_text)
        
        if self.on_update_callback:
            self.on_update_callback(self.task)
    
    def _on_delete(self):
        """Callback quando o botão de deletar é clicado"""
        if self.on_delete_callback:
            self.on_delete_callback(self.task)
        self.destroy()
    
    def _toggle_favorite(self):
        """Alterna o estado de favorito"""
        self.task.toggle_favorite()
        self.favorite_btn.configure(text="⭐" if self.task.is_favorite else "☆")
        
        if self.on_update_callback:
            self.on_update_callback(self.task)
    
    def _toggle_pin(self):
        """Alterna o estado de fixação"""
        self.task.toggle_pin()
        self.pin_btn.configure(text="📌" if self.task.is_pinned else "📍")
        
        if self.on_update_callback:
            self.on_update_callback(self.task)
    
    def _change_color(self, color_name: str):
        """Altera a cor do post-it"""
        self.task.update_color(color_name)
        new_color = PostItColors.get_color(color_name)
        
        # Atualiza a cor de fundo
        self.configure(bg=new_color)
        self.header_frame.configure(bg=new_color)
        self.text_area.configure(bg=new_color)
        self.footer_frame.configure(bg=new_color)
        
        # Atualiza botões do header
        self.favorite_btn.configure(bg=new_color)
        self.pin_btn.configure(bg=new_color)
        
        # Recria os botões de cor para atualizar o relevo
        for widget in self.footer_frame.winfo_children():
            widget.destroy()
        self._create_color_buttons()
        
        if self.on_update_callback:
            self.on_update_callback(self.task)
        
        if self.on_color_change_callback:
            self.on_color_change_callback(self.task)
    
    def update_from_task(self):
        """Atualiza o widget baseado no objeto Task"""
        new_color = PostItColors.get_color(self.task.color)
        self.configure(bg=new_color)
        self.header_frame.configure(bg=new_color)
        self.text_area.configure(bg=new_color)
        self.footer_frame.configure(bg=new_color)
        self.text_area.delete("1.0", "end")
        self.text_area.insert("1.0", self.task.text)
        self.place(x=self.task.x, y=self.task.y)

