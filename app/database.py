from contextlib import contextmanager

import pyodbc

from app.config import settings


@contextmanager
def transacao():
    """Abre uma conexão, confirma se tudo der certo e desfaz em caso de erro."""
    conn = pyodbc.connect(settings.db_connection_string, autocommit=False)
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


def get_db():
    """Dependência do FastAPI: uma transação por requisição."""
    with transacao() as conn:
        yield conn


def linha_para_dict(cursor, linha) -> dict:
    """Converte uma linha do pyodbc em dicionário, usando os aliases do SELECT."""
    return {coluna[0]: valor for coluna, valor in zip(cursor.description, linha)}