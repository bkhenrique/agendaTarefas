# 📝 Agenda Tarefas

> Aplicativo desktop minimalista para gerenciar tarefas com post-its virtuais flutuantes na área de trabalho.

Post-its que vivem na sua área de trabalho, não presos dentro de janelas. Interface limpa, cores suaves e totalmente arrastável. Perfeito para quem gosta de organização visual sem poluição.

## 📸 Screenshots

<div align="center">
  <img src="imagens/imagem1.jpeg" alt="Post-its na área de trabalho" width="45%">
  <img src="imagens/imagem2.jpeg" alt="Menu de opções" width="45%">
</div>

<div align="center">
  <img src="imagens/imagem3.jpeg" alt="Janela de controle" width="45%">
  <img src="imagens/imagem4.jpeg" alt="Múltiplos post-its" width="45%">
</div>

<div align="center">
  <img src="imagens/imagem5.jpeg" alt="Cores disponíveis" width="45%">
</div>

## ✨ Características

### 🎯 Interface Minimalista
- **Post-its Flutuantes** - Aparecem diretamente na área de trabalho, não presos em janelas
- **Menu Discreto** - Apenas 3 pontos (⋮) no canto do post-it com todas as opções
- **Janela de Controle Compacta** - Interface pequena e não intrusiva
- **Ícone na Bandeja** - Fica na barra do sistema, sempre acessível

### 🎨 Design Moderno
- **6 Cores Suaves** - Paleta neutra e agradável aos olhos (amarelo limão, rosa misty, azul claro, verde menta, lavanda, pêssego)
- **Sombras Suaves** - Efeito de profundidade elegante
- **Bordas Arredondadas** - Visual moderno e clean
- **Transparência** - Post-its com fundo translúcido

### 🖱️ Funcionalidades
- **Drag & Drop Total** - Arraste os post-its livremente pela tela
- **Menu Contextual** - Mudar cor, favoritar, fixar e deletar
- **Auto-save** - Salva automaticamente a cada 30 segundos
- **Persistência** - Seus post-its voltam exatamente onde você deixou
- **Contador de Tarefas** - Veja quantas tarefas você tem

### 💻 Multiplataforma
- ✅ macOS (testado em macOS 15.7.1)
- ✅ Windows
- ✅ Linux

## Cores dos Post-its

- **Amarelo** - Tarefas gerais
- **Rosa** - Urgente
- **Azul** - Trabalho
- **Verde** - Pessoal
- **Roxo** - Ideias
- **Laranja** - Lembretes

## Estrutura do Projeto

```
agendaTarefas/
├── src/
│   ├── main.py                 # Ponto de entrada
│   ├── ui/
│   │   ├── main_window_qt.py   # Gerenciador principal (PyQt5)
│   │   ├── control_window.py   # Janela de controle minimalista (PyQt5)
│   │   ├── postit_widget_qt.py # Post-it flutuante (PyQt5)
│   │   └── styles.py           # Estilos e cores
│   ├── models/
│   │   └── task.py             # Modelo de dados
│   └── utils/
│       ├── storage.py          # Persistência JSON
│       └── helpers.py          # Funções auxiliares
├── data/
│   └── tasks.json              # Dados salvos
├── requirements.txt            # Dependências
└── README.md
```

## Requisitos

- Python 3.8 ou superior
- PyQt5 5.15.0 ou superior

## Instalação

1. Clone ou baixe o repositório:
```bash
cd agendaTarefas
```

2. Instale as dependências:
```bash
pip3 install -r requirements.txt
```

Ou instale manualmente:
```bash
pip3 install PyQt5
```

## Como Usar

### Executar o Aplicativo

#### Opção 1: Duplo Clique (Mais Fácil)
Duplo clique no arquivo `Agenda_Tarefas.command` na pasta do projeto.

#### Opção 2: Terminal
```bash
python3 src/main.py
```

#### Opção 3: Criar Aplicativo .app (macOS)
```bash
./criar_app.sh
```
Isso criará um aplicativo `Agenda Tarefas.app` na pasta `dist/` que você pode arrastar para a pasta Aplicativos.

### Funcionalidades

#### Janela de Controle
- Uma pequena janela flutuante aparece no canto superior direito
- Mostra o contador de post-its ativos
- Botões: **+ Novo**, **Limpar** e **Sair**

#### Criar um Novo Post-it
- Clique no botão **"+ Novo"** na janela de controle
- Um post-it flutuante com cor aleatória aparecerá na tela

#### Editar um Post-it
- Clique na área de texto do post-it e comece a digitar
- As alterações são salvas automaticamente

#### Mover um Post-it
- Clique e arraste qualquer parte do post-it
- Solte para fixar na nova posição
- **Funciona em toda a área de trabalho!**

#### Alterar a Cor
- Clique em um dos círculos coloridos na parte inferior do post-it
- 6 cores disponíveis: Amarelo, Rosa, Azul, Verde, Roxo e Laranja

#### Marcar como Favorito
- Clique no botão ☆ no cabeçalho
- Ficará ⭐ quando marcado

#### Fixar Post-it
- Clique no botão 📍 no cabeçalho
- Ficará 📌 quando fixado

#### Deletar um Post-it
- Clique no botão × (vermelho) no canto superior direito

#### Limpar Todas as Tarefas
- Clique em **"Limpar"** na janela de controle
- Confirme a ação

## Armazenamento de Dados

As tarefas são salvas automaticamente em `data/tasks.json`:
- Auto-save a cada 30 segundos
- Salva ao fechar o aplicativo
- Salva após cada alteração

## Solução de Problemas

### PyQt5 não instalado

Se você receber um erro de que PyQt5 não está instalado:

```bash
pip3 install PyQt5
```

### Post-its não aparecem

Se os post-its não aparecerem na tela:
1. Verifique se a janela de controle está visível
2. Clique em "+ Novo" para criar um post-it
3. Verifique se não há bloqueadores de janelas flutuantes ativos

## Desenvolvimento

### Adicionar Novas Funcionalidades

O código está bem organizado e modular:

- **Modelos**: Adicione novos campos em `src/models/task.py`
- **Interface**: Modifique os widgets em `src/ui/`
- **Estilos**: Ajuste cores e dimensões em `src/ui/styles.py`
- **Storage**: Modifique a persistência em `src/utils/storage.py`

### Estrutura de Dados

Cada tarefa é salva com os seguintes campos:

```json
{
  "id": "uuid-único",
  "text": "Texto da tarefa",
  "color": "amarelo",
  "x": 100,
  "y": 100,
  "width": 200,
  "height": 200,
  "created_at": "2024-01-01T12:00:00",
  "updated_at": "2024-01-01T12:00:00",
  "is_pinned": false,
  "is_favorite": false
}
```

## 🚀 Funcionalidades Futuras

- [ ] Busca em todas as tarefas
- [ ] Filtrar por cor
- [ ] Exportar para PDF
- [ ] Atalhos de teclado
- [ ] Redimensionar post-its
- [ ] Categorias customizadas
- [ ] Sincronização na nuvem
- [ ] Notificações e lembretes
- [ ] Animações suaves ao criar/deletar
- [ ] Temas personalizados

## Licença

Este projeto é de código aberto e está disponível para uso pessoal e educacional.

## 👨‍💻 Autor
Henrique Guimarães
Desenvolvido com Python e PyQt5.

---

**Aproveite o Agenda Tarefas para organizar suas tarefas de forma visual e intuitiva com post-its flutuantes!** 📝✨

