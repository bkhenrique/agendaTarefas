"""
Modelo de dados para uma tarefa (Post-it)
"""
import uuid
from datetime import datetime
from typing import Optional


class Task:
    """Representa uma tarefa/post-it no aplicativo"""
    
    def __init__(
        self,
        text: str = "",
        color: str = "amarelo",
        x: int = 100,
        y: int = 100,
        width: int = 200,
        height: int = 200,
        task_id: Optional[str] = None,
        created_at: Optional[str] = None,
        updated_at: Optional[str] = None,
        is_pinned: bool = False,
        is_favorite: bool = False
    ):
        """
        Inicializa uma nova tarefa
        
        Args:
            text: Texto da tarefa
            color: Cor do post-it (amarelo, rosa, azul, verde, roxo, laranja)
            x: Posição X na tela
            y: Posição Y na tela
            width: Largura do post-it
            height: Altura do post-it
            task_id: ID único da tarefa (gerado automaticamente se não fornecido)
            created_at: Data de criação (gerada automaticamente se não fornecida)
            updated_at: Data de última atualização
            is_pinned: Se o post-it está fixado
            is_favorite: Se o post-it está marcado como favorito
        """
        self.id = task_id or str(uuid.uuid4())
        self.text = text
        self.color = color
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.created_at = created_at or datetime.now().isoformat()
        self.updated_at = updated_at or datetime.now().isoformat()
        self.is_pinned = is_pinned
        self.is_favorite = is_favorite
    
    def update_text(self, text: str):
        """Atualiza o texto da tarefa"""
        self.text = text
        self.updated_at = datetime.now().isoformat()
    
    def update_position(self, x: int, y: int):
        """Atualiza a posição da tarefa"""
        self.x = x
        self.y = y
        self.updated_at = datetime.now().isoformat()
    
    def update_size(self, width: int, height: int):
        """Atualiza o tamanho da tarefa"""
        self.width = width
        self.height = height
        self.updated_at = datetime.now().isoformat()
    
    def update_color(self, color: str):
        """Atualiza a cor da tarefa"""
        self.color = color
        self.updated_at = datetime.now().isoformat()
    
    def toggle_pin(self):
        """Alterna o estado de fixação"""
        self.is_pinned = not self.is_pinned
        self.updated_at = datetime.now().isoformat()
    
    def toggle_favorite(self):
        """Alterna o estado de favorito"""
        self.is_favorite = not self.is_favorite
        self.updated_at = datetime.now().isoformat()
    
    def to_dict(self) -> dict:
        """Converte a tarefa para dicionário (para salvar em JSON)"""
        return {
            "id": self.id,
            "text": self.text,
            "color": self.color,
            "x": self.x,
            "y": self.y,
            "width": self.width,
            "height": self.height,
            "created_at": self.created_at,
            "updated_at": self.updated_at,
            "is_pinned": self.is_pinned,
            "is_favorite": self.is_favorite
        }
    
    @staticmethod
    def from_dict(data: dict) -> 'Task':
        """Cria uma tarefa a partir de um dicionário (carregar do JSON)"""
        return Task(
            text=data.get("text", ""),
            color=data.get("color", "amarelo"),
            x=data.get("x", 100),
            y=data.get("y", 100),
            width=data.get("width", 200),
            height=data.get("height", 200),
            task_id=data.get("id"),
            created_at=data.get("created_at"),
            updated_at=data.get("updated_at"),
            is_pinned=data.get("is_pinned", False),
            is_favorite=data.get("is_favorite", False)
        )
    
    def __repr__(self) -> str:
        """Representação em string da tarefa"""
        preview = self.text[:20] + "..." if len(self.text) > 20 else self.text
        return f"Task(id={self.id[:8]}, color={self.color}, text='{preview}')"

