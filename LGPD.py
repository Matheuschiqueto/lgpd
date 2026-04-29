from sqlalchemy import create_engine, MetaData, Table, Column, Integer, String, Date, DateTime, insert, text
from datetime import datetime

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

@medir_tempo
def LGPD(row):
    return (
        row[0],
        anonimizar_nome(row[1]),
        anonimizar_cpf(row[2]),
        anonimizar_email(row[3]),
        anonimizar_telefone(row[4]),
        row[5],
        row[6],
        row[7]
    )

users = []
with engine.connect() as conn:
    result = conn.execute(text("SELECT * FROM usuarios LIMIT 5;"))
    for row in result:
        row = LGPD(row)
        users.append(row)

for user in users:
    print(user)
