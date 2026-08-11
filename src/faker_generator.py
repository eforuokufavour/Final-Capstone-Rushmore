from faker import Faker
import random

from constants import (
    MAX_STOCK,
    MIN_STOCK,
    COUNT_UNITS,
    INGREDIENTS,
    MENU_ITEMS,
    ORDER_STATUSES,
    NUM_STORES,
    NUM_CUSTOMERS,
    NUM_ORDERS,
    MAX_ITEMS_PER_ORDER,
    PRICE_LOOKUP,
)

fake = Faker()

def generate_stores(num_stores=5):
    """
    Generate fake store records.
    """

    stores = []

    for _ in range(num_stores):

        phone = fake.numerify("647########")

        stores.append(
            (
                fake.street_address(),
                fake.city(),
                phone,
            )
        )

    return stores



def generate_customers(num_customers=2000):
    """
    Generate fake customer records.
    """

    customers = []

    for _ in range(num_customers):

        customers.append(
            (
                fake.first_name(),
                fake.last_name(),
                fake.unique.email(),
                fake.unique.numerify("07#########"),
            )
        )

    return customers




def generate_ingredients():
    """
    Generate ingredient records with realistic stock quantities.

    Returns:
        list[tuple]: (ingredient_name, stock_quantity, unit)
    """

    ingredients = []

    for ingredient, unit in INGREDIENTS:

        if unit in COUNT_UNITS:
            stock_quantity = random.randint(MIN_STOCK, MAX_STOCK)
        else:
            stock_quantity = round(
                random.uniform(MIN_STOCK, MAX_STOCK), 2
            )

        ingredients.append(
            (
                ingredient,
                stock_quantity,
                unit,
            )
        )

    return ingredients




def generate_menu_items():
    """
    Generate menu item records.

    Returns:
        list[tuple]: (item_name, category, size, price)
    """

    menu_items = []

    for name, category, size, price in MENU_ITEMS:

        menu_items.append(
            (
                name,
                category,
                size,
                price,
            )
        )

    return menu_items



def generate_orders(
    order_items,
    num_orders=NUM_ORDERS,
    num_customers=NUM_CUSTOMERS,
    num_stores=NUM_STORES,
):
    """
    Generate fake customer orders with calculated totals.

    Returns:
        list[tuple]:
        (customer_id, store_id, order_timestamp,
         order_status, total_amount)
    """

    # ==========================================
    # Calculate order totals once
    # ==========================================

    order_totals = {}

    for oid, _, quantity, unit_price in order_items:

        order_totals[oid] = (
            order_totals.get(oid, 0)
            + quantity * unit_price
        )

    # ==========================================
    # Generate Orders
    # ==========================================

    orders = []

    for order_id in range(1, num_orders + 1):

        customer_id = random.randint(1, num_customers)

        store_id = random.randint(1, num_stores)

        order_timestamp = fake.date_time_between(
            start_date="-1y",
            end_date="now"
        )

        order_status = random.choices(
            ORDER_STATUSES,
            weights=[80, 10, 8, 2],
            k=1,
        )[0]

        total_amount = round(
            order_totals.get(order_id, 0),
            2
        )

        orders.append(
            (
                customer_id,
                store_id,
                order_timestamp,
                order_status,
                total_amount,
            )
        )

    return orders


def generate_order_items(
    num_orders=NUM_ORDERS,
    num_menu_items=len(MENU_ITEMS),
):
    """
    Generate order items with realistic prices.

    Returns:
        list[tuple]:
        (order_id, item_id, quantity, unit_price)
    """

    order_items = []

    for order_id in range(1, num_orders + 1):

        number_of_items = random.randint(
            1,
            MAX_ITEMS_PER_ORDER,
        )

        selected_items = random.sample(
            range(1, num_menu_items + 1),
            k=number_of_items,
        )

        for item_id in selected_items:

            quantity = random.randint(1, 3)

            unit_price = PRICE_LOOKUP[item_id]

            order_items.append(
                (
                    order_id,
                    item_id,
                    quantity,
                    unit_price,
                )
            )

    return order_items

if __name__ == "__main__":
    stores = generate_stores()
    for store in stores:
        print(store)