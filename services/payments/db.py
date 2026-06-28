import psycopg2

DATABASE_URL = "postgresql://localhost/billing"


def get_connection():
    return psycopg2.connect(DATABASE_URL)


def health_check(conn):
    with conn.cursor() as cur:
        cur.execute("SELECT 1")
        return cur.fetchone() is not None
