import psycopg2
from psycopg2 import OperationalError
from config import DB_CONFIG


def get_connection():
    """
    Create and return a PostgreSQL database connection.
    """
    try:
        connection = psycopg2.connect(**DB_CONFIG)
        print("Successfully connected to PostgreSQL!")
        return connection

    except OperationalError as e:
        print(f"Database connection failed:\n{e}")
        return None