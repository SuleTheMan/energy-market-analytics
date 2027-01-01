import os
import psycopg2


def get_connection():
    return psycopg2.connect(
        host=os.getenv("DB_HOST", "energy-db"),
        port=int(os.getenv("DB_PORT", "5432")),
        database=os.getenv("DB_NAME", "energy_market"),
        user=os.getenv("DB_USER", "energy_user"),
        password=os.environ["DB_PASSWORD"],
        connect_timeout=5
    )