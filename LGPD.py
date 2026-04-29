from sqlalchemy import create_engine, MetaData, Table, Column, Integer, String, Date, DateTime, insert, text
from datetime import datetime

import pandas as pd
import time
from functools import wraps

def medir_tempo(func):
    """Decorator que mede o tempo de execução de uma função."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        inicio = time.perf_counter()  # tempo inicial (mais preciso que time.time)
        resultado = func(*args, **kwargs)
        fim = time.perf_counter()     # tempo final
        duracao = fim - inicio
        print(f"⏱ Função '{func.__name__}' executada em {duracao:.6f} segundos.")
        return resultado
    return wrapper

def anonimizar_nome(nome):
    palavras = nome.split()
    if len(palavras) > 1:
        primeiro = palavras[0][0] + '*' * (len(palavras[0]) - 1)
        resto = ' '.join(palavras[1:])
        return primeiro + ' ' + resto
    else:
        return palavras[0][0] + '*' * (len(palavras[0]) - 1) if len(palavras[0]) > 1 else palavras[0]

def anonimizar_cpf(cpf):
    return cpf[:3] + '.***.***-**'

def anonimizar_email(email):
    usuario, dominio = email.split('@')
    if len(usuario) > 1:
        return usuario[0] + '*' * (len(usuario) - 1) + '@' + dominio
    else:
        return usuario + '@' + dominio

def anonimizar_telefone(telefone):
    return telefone[-4:]

engine = create_engine("postgresql+psycopg2://alunos:AlunoFatec@200.19.224.150:5432/atividade2", echo=False)
metadata = MetaData()

usuarios = Table(
    'usuarios', metadata,
    Column('id', Integer, primary_key=True),
    Column('nome', String(50), nullable=False, index=True),
    Column('cpf', String(14), nullable=False),
    Column('email', String(100), nullable=False, unique=True),
    Column('telefone', String(20), nullable=False),
    Column('data_nascimento', Date, nullable=False),
    Column('created_on', DateTime(), default=datetime.now),
    Column('updated_on', DateTime(), default=datetime.now, onupdate=datetime.now)
)

metadata.create_all(engine)

def anonimizar_linha(row):
    return {
        'id': row[0],
        'nome': anonimizar_nome(row[1]),
        'cpf': anonimizar_cpf(row[2]),
        'email': anonimizar_email(row[3]),
        'telefone': anonimizar_telefone(row[4]),
        'data_nascimento': row[5],
        'created_on': row[6],
        'updated_on': row[7]
    }

@medir_tempo
def LGPD(row):
    return anonimizar_linha(row)

def extrair_original(row):
    return {
        'nome': row[1],
        'cpf': row[2]
    }

@medir_tempo
def gerar_arquivos_por_ano(registros, formato='csv'):
    if not registros:
        print('Nenhum registro para exportar.')
        return

    df = pd.DataFrame(registros)
    df['data_nascimento'] = pd.to_datetime(df['data_nascimento'])
    df['ano_nascimento'] = df['data_nascimento'].dt.year

    for ano, grupo in df.groupby('ano_nascimento'):
        arquivo = f"{ano}.{formato}"
        colunas = ['id', 'nome', 'cpf', 'email', 'telefone', 'data_nascimento', 'created_on', 'updated_on']
        if formato == 'csv':
            grupo[colunas].to_csv(arquivo, index=False)
        else:
            grupo[colunas].to_excel(arquivo, index=False, engine='openpyxl')
        print(f"Arquivo gerado: {arquivo} ({len(grupo)} registros)")

    return df

@medir_tempo
def gerar_arquivo_todos(registros, formato='csv'):
    if not registros:
        print('Nenhum registro para exportar.')
        return

    df = pd.DataFrame(registros)
    arquivo = f"todos.{formato}"
    if formato == 'csv':
        df.to_csv(arquivo, index=False)
    else:
        df.to_excel(arquivo, index=False, engine='openpyxl')

    print(f"Arquivo gerado: {arquivo} ({len(df)} registros)")
    return df

if __name__ == '__main__':
    users_anonimizados = []
    users_originais = []
    with engine.connect() as conn:
        result = conn.execute(text("SELECT * FROM usuarios;"))
        for row in result:
            users_anonimizados.append(LGPD(row))
            users_originais.append(extrair_original(row))

    gerar_arquivos_por_ano(users_anonimizados)
    gerar_arquivo_todos(users_originais)

    for user in users_anonimizados[:5]:
        print(user)
