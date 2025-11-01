"""
Agenda Tarefas - Aplicativo de Post-its para Desktop

Ponto de entrada da aplicação
"""
import sys
import os

# Adiciona o diretório raiz ao path para imports funcionarem
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from PyQt5.QtWidgets import QApplication
from src.ui.main_window_qt import MainWindow


def main():
    """Função principal que inicia o aplicativo"""
    print("Iniciando Agenda Tarefas...")

    # Cria e executa a aplicação PyQt5
    app = QApplication(sys.argv)
    window = MainWindow()
    window.run()
    sys.exit(app.exec_())

    print("Aplicativo encerrado.")


if __name__ == "__main__":
    main()

