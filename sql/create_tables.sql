/*
=====================================================
Rushmore Pizzeria Database
Create Tables
Author: Favour Eforuoku
=====================================================
*/

-----------------------------------------------------
-- Stores
-----------------------------------------------------

CREATE TABLE stores
(
    store_id SERIAL PRIMARY KEY,
    address VARCHAR(255) NOT NULL,
    city VARCHAR(100) NOT NULL,
    phone_number VARCHAR(20) UNIQUE NOT NULL,
    opened_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);


-----------------------------------------------------
-- Customers
-----------------------------------------------------

CREATE TABLE customers
(
    customer_id SERIAL PRIMARY KEY,
    first_name VARCHAR(100) NOT NULL,
    last_name VARCHAR(100) NOT NULL,
    email VARCHAR(255) UNIQUE NOT NULL,
    phone_number VARCHAR(20) UNIQUE NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);


-----------------------------------------------------
-- Ingredients
-----------------------------------------------------

CREATE TABLE ingredients
(
    ingredient_id SERIAL PRIMARY KEY,
    name VARCHAR(100) UNIQUE NOT NULL,
    stock_quantity NUMERIC(10,2) DEFAULT 0,
    unit VARCHAR(20) NOT NULL
);


-----------------------------------------------------
-- Menu Items
-----------------------------------------------------

CREATE TABLE menu_items
(
    item_id SERIAL PRIMARY KEY,
    name VARCHAR(150) NOT NULL,
    category VARCHAR(50) NOT NULL,
    size VARCHAR(20),
    price NUMERIC(10,2)
);


-----------------------------------------------------
-- Orders
-----------------------------------------------------

CREATE TABLE orders
(
    order_id SERIAL PRIMARY KEY,
    customer_id INTEGER,
    store_id INTEGER NOT NULL,
    order_timestamp TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    order_status VARCHAR(30),
    total_amount NUMERIC(10,2) DEFAULT 0
);


-----------------------------------------------------
-- Order Items
-----------------------------------------------------

CREATE TABLE order_items
(
    order_item_id SERIAL PRIMARY KEY,
    order_id INTEGER NOT NULL,
    item_id INTEGER NOT NULL,
    quantity INTEGER NOT NULL,
    unit_price NUMERIC(10,2) DEFAULT 0
);


-----------------------------------------------------
-- Orders Table Constraints
-----------------------------------------------------

ALTER TABLE orders
ADD CONSTRAINT fk_orders_customer
FOREIGN KEY (customer_id)
REFERENCES customers(customer_id)
ON DELETE SET NULL;

ALTER TABLE orders
ADD CONSTRAINT fk_orders_store
FOREIGN KEY (store_id)
REFERENCES stores(store_id)
ON DELETE RESTRICT;


-----------------------------------------------------
-- Order Items Table Constraints
-----------------------------------------------------

ALTER TABLE order_items
ADD CONSTRAINT fk_order_items_order
FOREIGN KEY (order_id)
REFERENCES orders(order_id)
ON DELETE CASCADE;

ALTER TABLE order_items
ADD CONSTRAINT fk_order_items_menu_item
FOREIGN KEY (item_id)
REFERENCES menu_items(item_id)
ON DELETE RESTRICT;


-----------------------------------------------------
-- Business Rules
-----------------------------------------------------

ALTER TABLE ingredients
ADD CONSTRAINT chk_stock_quantity
CHECK (stock_quantity >= 0);

ALTER TABLE menu_items
ADD CONSTRAINT chk_menu_price
CHECK (price >= 0);

ALTER TABLE order_items
ADD CONSTRAINT chk_quantity
CHECK (quantity > 0);

ALTER TABLE order_items
ADD CONSTRAINT chk_unit_price
CHECK (unit_price >= 0);

ALTER TABLE orders
ADD CONSTRAINT chk_total_amount
CHECK (total_amount >= 0);