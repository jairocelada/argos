import psycopg2
from psycopg2 import DatabaseError
from decouple import config
from contextlib import contextmanager

def get_connection():
    """Establece la conexión base con PostgreSQL."""
    try:
        return psycopg2.connect(
            host=config('DB_HOST'),
            user=config('USER_NAME'),
            password=config('PASSWORD'),
            database=config('NAME_DB'),
            client_encoding='utf8'
        )
    except DatabaseError as e:
        print(f"Error crítico de conexión: {e}")
        return None

@contextmanager
def db_session():
    """Manejador de contexto con yield para gestión automática."""
    conn = get_connection()
    if conn is None:
        raise Exception("Error: No se pudo establecer conexión con la base de datos")
    try:
        yield conn
    except Exception as e:
        if conn:
            conn.rollback()
        raise e
    finally:
        if conn:
            conn.close()
