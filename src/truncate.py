from utils.logger import logger


TRUNCATE_QUERY = """
TRUNCATE TABLE
    order_items,
    orders,
    menu_items,
    ingredients,
    customers,
    stores
RESTART IDENTITY CASCADE;
"""


def truncate_tables(cursor):
    """
    Remove all existing data before loading a new dataset.
    """

    logger.info("Truncating existing tables...")

    cursor.execute(TRUNCATE_QUERY)

    logger.info("Tables truncated successfully.")