# Projeto LGPD

## Descrição
Implementação das atividades práticas da Lei Geral de Proteção de Dados (LGPD) em Python, incluindo anonimização de dados pessoais, exportação em arquivos CSV e medição de tempo de execução.

## Instalação e Execução
1. Criar ambiente virtual: `python -m venv venv`
2. Ativar: `source venv/bin/activate`
3. Instalar dependências: `pip install -r requirements.txt`
4. Executar: `python LGPD.py`

## Funcionalidades
- **Atividade 1**: Anonimização de nome, CPF, e-mail e telefone.
- **Atividade 2**: Geração de arquivos CSV por ano de nascimento com dados anonimizados.
- **Atividade 3**: Arquivo `todos.csv` com nome e CPF não anonimizados.
- **Atividade 4**: Log de tempo de execução em `decorator_tempo.log` usando decorator.

## Arquivos Principais
- `LGPD.py`: Script principal com anonimização e exportação.
- `decorator_tempo.py`: Decorator para medir e logar tempo.
- `requirements.txt`: Dependências Python.
- `.gitignore`: Arquivos ignorados pelo Git.
- `atividade_LGPD.md`: Instruções detalhadas das atividades.