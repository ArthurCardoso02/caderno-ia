# Caderno de Estudos com IA

## O que é

Um caderno de anotações em Python que funciona no terminal. Você pode criar e listar notas, buscar por texto ou tag e apagar uma nota pelo ID. O programa salva tudo em um arquivo JSON no seu computador. A versão atual não usa IA nem exige chave de API.

## Como instalar

Com o Python 3 instalado, abra o terminal na pasta que contém `app.py`. Crie e ative o ambiente virtual conforme o seu sistema:

| Terminal | Criar | Ativar |
| --- | --- | --- |
| Windows (Git Bash ou UCRT64) | `py -m venv .venv` | `source .venv/Scripts/activate` |
| Linux ou macOS (Bash ou Zsh) | `python3 -m venv .venv` | `source .venv/bin/activate` |

Com o ambiente ativo, instale as dependências:

```bash
python -m pip install -r requirements.txt
```

## Como rodar

Na raiz do projeto, com a `.venv` ativa, execute:

```bash
python app.py
```

Escolha **1**, digite uma anotação e informe as tags `python, estudos`. Depois, escolha **3** e busque por `python`. A busca aceita uma parte do texto ou uma tag inteira.

## Como está organizado

```text
caderno-ia/               # Raiz do projeto
├── README.md             # Instruções de instalação e uso
├── .gitignore            # Arquivos que o Git deve ignorar
├── .env.example          # Modelo de configuração opcional
├── requirements.txt      # Dependências do projeto
├── ruff.toml             # Regras de verificação do código
├── app.py                # Ponto de entrada, menu e interação no terminal
├── notas.json            # Arquivo padrão, criado ao salvar a primeira nota
└── caderno/              # Pacote com as regras e o armazenamento das notas
    ├── __init__.py       # Identifica a pasta como pacote Python
    ├── armazenamento.py  # Lê e grava as notas em JSON
    └── notas.py          # Gera IDs, adiciona, busca e remove notas
```

Para mudar o nome do menu ou o arquivo de notas, copie `.env.example` para `.env` e ajuste `APP_NOME` ou `CADERNO_ARQUIVO`.

Licença: MIT.
