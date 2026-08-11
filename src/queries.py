"""
SQL queries for populating the Rushmore Pizzeria database.
"""

# ==========================================================
# Stores
# ==========================================================

STORE_QUERY = """
INSERT INTO stores (
    address,
    city,
    phone_number
)
VALUES %s;
"""

# ==========================================================
# Customers
# ==========================================================

CUSTOMER_QUERY = """
INSERT INTO customers (
    first_name,
    last_name,
    email,
    phone_number
)
VALUES %s;
"""

# ==========================================================
# Ingredients
# ==========================================================

INGREDIENT_QUERY = """
INSERT INTO ingredients (
    name,
    stock_quantity,
    unit
)
VALUES %s;
"""

# ==========================================================
# Menu Items
# ==========================================================

MENU_ITEM_QUERY = """
INSERT INTO menu_items (
    name,
    category,
    size,
    price
)
VALUES %s;
"""

# ==========================================================
# Orders
# ==========================================================

ORDER_QUERY = """
INSERT INTO orders (
    customer_id,
    store_id,
    order_timestamp,
    order_status,
    total_amount
)
VALUES %s;
"""

# ==========================================================
# Order Items
# ==========================================================

ORDER_ITEM_QUERY = """
INSERT INTO order_items (
    order_id,
    item_id,
    quantity,
    unit_price
)
VALUES %s;
"""