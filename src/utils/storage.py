"""
Sistema de armazenamento e persistência de dados
"""
import json
import os
from typing import List, Optional
from pathlib import Path


class Storage:
    """Gerencia o salvamento e carregamento de tarefas"""
    
    def __init__(self, data_dir: str = "data", filename: str = "tasks.json"):
        """
        Inicializa o sistema de storage
        
        Args:
            data_dir: Diretório onde os dados serão salvos
            filename: Nome do arquivo JSON
        """
        self.data_dir = Path(data_dir)
        self.filepath = self.data_dir / filename
        
        # Cria o diretório se não existir
        self.data_dir.mkdir(parents=True, exist_ok=True)
        
        # Cria o arquivo se não existir
        if not self.filepath.exists():
            self._create_empty_file()
    
    def _create_empty_file(self):
        """Cria um arquivo JSON vazio"""
        with open(self.filepath, 'w', encoding='utf-8') as f:
            json.dump({"tasks": []}, f, indent=2, ensure_ascii=False)
    
    def save_tasks(self, tasks: List[dict]) -> bool:
        """
        Salva a lista de tarefas no arquivo JSON
        
        Args:
            tasks: Lista de tarefas em formato de dicionário
            
        Returns:
            True se salvou com sucesso, False caso contrário
        """
        try:
            data = {
                "tasks": tasks,
                "version": "1.0"
            }
            
            with open(self.filepath, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
            
            return True
        except Exception as e:
            print(f"Erro ao salvar tarefas: {e}")
            return False
    
    def load_tasks(self) -> List[dict]:
        """
        Carrega a lista de tarefas do arquivo JSON
        
        Returns:
            Lista de tarefas em formato de dicionário
        """
        try:
            if not self.filepath.exists():
                return []
            
            with open(self.filepath, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            return data.get("tasks", [])
        except Exception as e:
            print(f"Erro ao carregar tarefas: {e}")
            return []
    
    def backup_tasks(self) -> bool:
        """
        Cria um backup do arquivo de tarefas
        
        Returns:
            True se o backup foi criado com sucesso
        """
        try:
            if not self.filepath.exists():
                return False
            
            from datetime import datetime
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            backup_filename = f"tasks_backup_{timestamp}.json"
            backup_path = self.data_dir / backup_filename
            
            import shutil
            shutil.copy2(self.filepath, backup_path)
            
            return True
        except Exception as e:
            print(f"Erro ao criar backup: {e}")
            return False
    
    def clear_all_tasks(self) -> bool:
        """
        Remove todas as tarefas (cria arquivo vazio)
        
        Returns:
            True se limpou com sucesso
        """
        try:
            self._create_empty_file()
            return True
        except Exception as e:
            print(f"Erro ao limpar tarefas: {e}")
            return False
    
    def get_file_path(self) -> str:
        """Retorna o caminho completo do arquivo de dados"""
        return str(self.filepath.absolute())
    
    def file_exists(self) -> bool:
        """Verifica se o arquivo de dados existe"""
        return self.filepath.exists()

