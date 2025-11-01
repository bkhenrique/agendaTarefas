#!/bin/bash

echo "========================================="
echo "  Criando Aplicativo Agenda Tarefas"
echo "========================================="
echo ""

# Verificar se py2app está instalado
if ! python3 -c "import py2app" 2>/dev/null; then
    echo "Instalando py2app..."
    pip3 install py2app
fi

echo "Limpando builds anteriores..."
rm -rf build dist

echo "Criando aplicativo .app..."
python3 setup.py py2app

if [ -d "dist/Agenda Tarefas.app" ]; then
    echo ""
    echo "========================================="
    echo "  Sucesso!"
    echo "========================================="
    echo ""
    echo "O aplicativo foi criado em: dist/Agenda Tarefas.app"
    echo ""
    echo "Você pode:"
    echo "1. Arrastar 'Agenda Tarefas.app' para a pasta Aplicativos"
    echo "2. Ou executar diretamente de dist/"
    echo ""
else
    echo ""
    echo "Erro ao criar o aplicativo."
    echo "Verifique as mensagens de erro acima."
fi

