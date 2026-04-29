import logging
import time
from functools import wraps

logging.basicConfig(
    filename='decorator_tempo.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)
logger = logging.getLogger(__name__)

# Dicionário para acumular tempos por função
tempos_acumulados = {}

def medir_tempo(func):
    """Decorator que mede o tempo de execução de uma função e grava em log."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        inicio = time.perf_counter()
        resultado = func(*args, **kwargs)
        fim = time.perf_counter()
        duracao = fim - inicio

        # Acumular tempo
        if func.__name__ not in tempos_acumulados:
            tempos_acumulados[func.__name__] = {'total': 0.0, 'chamadas': 0}
        tempos_acumulados[func.__name__]['total'] += duracao
        tempos_acumulados[func.__name__]['chamadas'] += 1

        # Log apenas para funções principais (não para LGPD individual)
        if func.__name__ != 'LGPD':
            mensagem = f"Função '{func.__name__}' executada em {duracao:.6f} segundos."
            logger.info(mensagem)
            print(f"⏱ {mensagem}")
        else:
            # Para LGPD, log apenas o total acumulado ao final (simulado)
            pass

        return resultado
    return wrapper

def log_acumulado():
    """Função para logar o tempo acumulado das funções."""
    for func_name, dados in tempos_acumulados.items():
        total = dados['total']
        chamadas = dados['chamadas']
        media = total / chamadas if chamadas > 0 else 0
        mensagem = f"Função '{func_name}': {chamadas} chamadas, tempo total {total:.6f}s, média {media:.6f}s por chamada."
        logger.info(mensagem)
        print(f"⏱ {mensagem}")
    # Limpar acumulador após log
    tempos_acumulados.clear()
