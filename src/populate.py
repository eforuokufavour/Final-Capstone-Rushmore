import os
import time

import psycopg2
from psycopg2.extras import execute_values

from database import get_connection
from truncate import truncate_tables
from utils.logger import logger

from faker_generator import (
    generate_customers,
    generate_ingredients,
    generate_menu_items,
    generate_order_items,
    generate_orders,
    generate_stores,
)

from queries import (
    CUSTOMER_QUERY,
    INGREDIENT_QUERY,
    MENU_ITEM_QUERY,
    ORDER_ITEM_QUERY,
    ORDER_QUERY,
    STORE_QUERY,
)


class DatabaseConnectionError(Exception):
    """Raised when a database connection cannot be established."""
    pass


def insert_data(cursor, query, data):
    """
    Insert data into PostgreSQL using execute_values
    for faster bulk inserts.
    """

    execute_values(
        cursor,
        query,
        data,
        page_size=1000
    )


def load_table(cursor, query, data, table_name):
    """
    Load data into a database table and log the execution time.
    """

    start = time.perf_counter()

    insert_data(cursor, query, data)

    elapsed = time.perf_counter() - start

    logger.info(
        "%s inserted successfully in %.2f seconds.",
        table_name,
        elapsed,
    )


def diagnose_connection_failure():
    """
    Temporary diagnostic: attempt a raw psycopg2 connection outside
    get_connection() so the real underlying error is visible, instead
    of get_connection()'s swallowed None.
    """

    try:
        psycopg2.connect(
            host=os.environ["DB_HOST"],
            port=os.environ.get("DB_PORT", "5432"),
            dbname=os.environ["DB_NAME"],
            user=os.environ["DB_USER"],
            password=os.environ["DB_PASSWORD"],
            sslmode="require",
        )
    except KeyError as e:
        logger.critical("Missing environment variable: %s", e)
    except Exception as e:
        logger.critical("Raw connection error: %s", e)


def populate_database():
    """
    Generate fake data and populate all database tables.
    """

    logger.info("Starting database population.")

    connection = get_connection()

    if connection is None:
        logger.critical("Database connection could not be established.")
        diagnose_connection_failure()
        raise DatabaseConnectionError(
            "Could not connect to the database."
        )

    cursor = connection.cursor()

    try:
        # ==========================================
        # Truncate Existing Data
        # ==========================================

        truncate_tables(cursor)

        # ==========================================
        # Generate Fake Data
        # ==========================================

        logger.info("Generating fake data...")

        stores = generate_stores()
        customers = generate_customers()
        ingredients = generate_ingredients()
        menu_items = generate_menu_items()
        order_items = generate_order_items()
        orders = generate_orders(order_items)

        logger.info(
            "Generated %d stores, %d customers, %d ingredients, "
            "%d menu items, %d orders and %d order items.",
            len(stores),
            len(customers),
            len(ingredients),
            len(menu_items),
            len(orders),
            len(order_items),
        )

        # ==========================================
        # Load Data
        # ==========================================

        load_table(cursor, STORE_QUERY, stores, "Stores")
        load_table(cursor, CUSTOMER_QUERY, customers, "Customers")
        load_table(cursor, INGREDIENT_QUERY, ingredients, "Ingredients")
        load_table(cursor, MENU_ITEM_QUERY, menu_items, "Menu Items")
        load_table(cursor, ORDER_QUERY, orders, "Orders")
        load_table(cursor, ORDER_ITEM_QUERY, order_items, "Order Items")

        # ==========================================
        # Commit Transaction
        # ==========================================

        connection.commit()

        logger.info("Database population completed successfully.")

    except Exception:

        connection.rollback()

        logger.exception(
            "Database population failed. Transaction rolled back."
        )

    finally:

        cursor.close()
        connection.close()

        logger.info("Database connection closed.")


if __name__ == "__main__":
    populate_database()