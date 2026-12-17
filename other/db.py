import os

from dotenv import load_dotenv
import psycopg
from psycopg.rows import dict_row

from config import DB_CONFIG


def connect(config):
    try:
        conn = psycopg.connect(**config)
        return conn
    except psycopg.OperationalError as err:
        print(f"DB connection error: {err}")


def run_query(conn, query):
    with conn.cursor(row_factory=dict_row) as cursor:
        cursor.execute(query)
        return cursor.findall()


if __name__ == "__main__":
    conn = connect(DB_CONFIG)

    if conn:
        with conn:
            result = run_query(conn, "SELECT * FROM employees")
            print(result)
