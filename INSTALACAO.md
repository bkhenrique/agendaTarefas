# Guia de Instalação - Agenda Tarefas

## Requisitos do Sistema

- **Sistema Operacional**: macOS, Windows ou Linux
- **Python**: 3.8 ou superior
- **PyQt5**: 5.15.0 ou superior

## Instalação

### 1. Verificar Python

Certifique-se de que você tem Python 3.8 ou superior instalado:

```bash
python3 --version
```

### 2. Instalar PyQt5

Instale o PyQt5 usando pip:

```bash
pip3 install PyQt5
```

Ou instale todas as dependências do arquivo requirements.txt:

```bash
pip3 install -r requirements.txt
```

### 3. Executar o Aplicativo

```bash
python3 src/main.py
```

## Solução de Problemas

### Erro: "No module named 'PyQt5'"

Se você receber este erro, instale o PyQt5:

```bash
pip3 install PyQt5
```

### Erro: "Permission denied"

Se você receber erro de permissão ao instalar pacotes, use:

```bash
pip3 install --user PyQt5
```

### macOS: Aviso sobre fonte "Segoe UI"

Este é apenas um aviso e não afeta o funcionamento do aplicativo. A fonte padrão do sistema será usada automaticamente.

## Dicas

- Todos os dados são salvos em `data/tasks.json`
- O auto-save funciona a cada 30 segundos
- Você pode fazer backup do arquivo `data/tasks.json` para não perder suas tarefas

## Verificar Instalação

Para verificar se o PyQt5 está instalado corretamente:

```bash
python3 -c "import PyQt5; print('PyQt5 OK')"
```

## Próximos Passos

Após instalar com sucesso:

1. Execute o aplicativo
2. Clique em "+ Novo Post-it" para criar sua primeira tarefa
3. Arraste os post-its pela tela
4. Experimente as diferentes cores
5. Suas tarefas serão salvas automaticamente!

Aproveite o Agenda Tarefas!

