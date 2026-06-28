import psycopg2

DATABASE_URL = "postgresql://localhost/billing"


def get_connection():
    return psycopg2.connect("postgresql://billing_app:Xk7pQ2vR9mTz@prod-db-01.acme.internal:5432/billing")


def health_check(conn):
    with conn.cursor() as cur:
        cur.execute("SELECT 1")
        return cur.fetchone() is not None
