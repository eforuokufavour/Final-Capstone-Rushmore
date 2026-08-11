# ==========================================================
# Constants
# ==========================================================

MIN_STOCK = 20
MAX_STOCK = 500

COUNT_UNITS = {
    "units",
    "pcs",
    "items"
}

# ==========================================================
# Ingredients
# ==========================================================

INGREDIENTS = [
    ("Pizza Dough", "kg"),
    ("Mozzarella Cheese", "kg"),
    ("Cheddar Cheese", "kg"),
    ("Tomato Sauce", "liters"),
    ("Pepperoni", "kg"),
    ("Chicken", "kg"),
    ("Ham", "kg"),
    ("Bacon", "kg"),
    ("Beef", "kg"),
    ("Mushrooms", "kg"),
    ("Onions", "kg"),
    ("Green Peppers", "kg"),
    ("Red Peppers", "kg"),
    ("Black Olives", "kg"),
    ("Sweetcorn", "kg"),
    ("Pineapple", "kg"),
    ("Spinach", "kg"),
    ("Jalapeños", "kg"),
    ("Garlic", "kg"),
    ("Basil", "kg"),
    ("Oregano", "kg"),
    ("Parmesan Cheese", "kg"),
    ("Butter", "kg"),
    ("BBQ Sauce", "liters"),
    ("Mayonnaise", "liters"),
    ("Chili Sauce", "liters"),
    ("Garlic Sauce", "liters"),
    ("Olive Oil", "liters"),
    ("Salt", "kg"),
    ("Black Pepper", "kg"),
    ("Flour", "kg"),
    ("Yeast", "kg"),
    ("Sugar", "kg"),
    ("Milk", "liters"),
    ("Eggs", "units"),
    ("Soft Drink Syrup", "liters"),
    ("Ice Cubes", "kg"),
    ("Pizza Boxes", "units"),
    ("Paper Bags", "units"),
    ("Napkins", "units"),
    ("Plastic Cups", "units"),
    ("Plastic Cutlery", "units"),
    ("Tomatoes", "kg"),
    ("Cucumbers", "kg"),
    ("Lettuce", "kg"),
]



    
MENU_ITEMS = [
    # ----------------------------
    # Pizzas
    # ----------------------------
    ("Margherita", "Pizza", "Small", 8.99),
    ("Margherita", "Pizza", "Medium", 10.99),
    ("Margherita", "Pizza", "Large", 12.99),

    ("Pepperoni", "Pizza", "Small", 9.99),
    ("Pepperoni", "Pizza", "Medium", 11.99),
    ("Pepperoni", "Pizza", "Large", 13.99),

    ("BBQ Chicken", "Pizza", "Small", 10.99),
    ("BBQ Chicken", "Pizza", "Medium", 12.99),
    ("BBQ Chicken", "Pizza", "Large", 14.99),

    ("Vegetarian", "Pizza", "Small", 9.49),
    ("Vegetarian", "Pizza", "Medium", 11.49),
    ("Vegetarian", "Pizza", "Large", 13.49),

    ("Hawaiian", "Pizza", "Small", 9.99),
    ("Hawaiian", "Pizza", "Medium", 11.99),
    ("Hawaiian", "Pizza", "Large", 13.99),

    ("Meat Feast", "Pizza", "Small", 11.49),
    ("Meat Feast", "Pizza", "Medium", 13.49),
    ("Meat Feast", "Pizza", "Large", 15.49),

    # ----------------------------
    # Sides
    # ----------------------------
    ("Garlic Bread", "Side", "Regular", 4.99),
    ("Chicken Wings", "Side", "6 Pieces", 6.99),
    ("Potato Wedges", "Side", "Regular", 4.49),
    ("French Fries", "Side", "Regular", 3.99),

    # ----------------------------
    # Drinks
    # ----------------------------
    ("Coca-Cola", "Drink", "330ml", 2.49),
    ("Coca-Cola", "Drink", "500ml", 3.49),
    ("Sprite", "Drink", "330ml", 2.49),
    ("Fanta", "Drink", "330ml", 2.49),
    ("Water", "Drink", "500ml", 1.99),
]

ORDER_STATUSES = [
    "Completed",
    "Preparing",
    "Out for Delivery",
    "Cancelled"
]

# ==========================================================
# Record Counts
# ==========================================================

NUM_STORES = 5
NUM_CUSTOMERS = 2000
NUM_ORDERS = 5000
MAX_ITEMS_PER_ORDER = 5

# ==========================================================
# Price Lookup
# ==========================================================

PRICE_LOOKUP = {
    item_id: price
    for item_id, (_, _, _, price) in enumerate(MENU_ITEMS, start=1)
}