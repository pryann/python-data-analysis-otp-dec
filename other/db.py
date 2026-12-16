import os

from dotenv import load_dotenv
import psycopg


def connect(host, port, user, password, dbname):
    try:
        conn = psycopg.connect(
            host=host,
            dbname=dbname,
            user=user,
            password=password,
            port=port,
        )
        return conn
    except psycopg.OperationalError as err:
        print(f"DB connection error: {err}")


def run_query():
    pass


if __name__ == "__main__":
    load_dotenv()
    db_config = {
        "host": os.getenv("DB_HOST", "localhost"),
        "port": int(os.getenv("DB_PORT", "5432")),
        "dbname": os.environ["DB_NAME"],
        "user": os.environ["DB_USER"],
        "password": os.environ["DB_PASSWORD"],
    }
    conn = connect(**db_config)

    if conn:
        print("yeah")
