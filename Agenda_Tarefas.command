#!/bin/bash

# Script para executar o Agenda Tarefas
# Duplo clique neste arquivo para abrir o aplicativo

# Obter o diretório onde o script está localizado
DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"

# Ir para o diretório do projeto
cd "$DIR"

# Executar o aplicativo
python3 src/main.py

