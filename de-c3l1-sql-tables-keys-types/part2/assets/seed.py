CUSTOMERS = [
    (1, "Nour", "Cairo"),
    (2, "Hana", "Giza"),
    (3, "Omar", "Alexandria"),
    (4, "Salma", "Cairo"),
    (5, "Youssef", "Aswan"),
]

PROFILES = [
    (1, "01000000001"),
    (2, "01000000002"),
    (3, "01000000003"),
    (4, "01000000004"),
    (5, "01000000005"),
]

PRODUCTS = [
    (1, "Notebook", 25.0),
    (2, "Pen", 7.5),
    (3, "Bag", 240.0),
    (4, "Mug", 60.0),
    (5, "Lamp", 180.0),
    (6, "Cable", 35.0),
]

ORDERS = [
    (1, 1, "2025-01-04", 272.5),
    (2, 1, "2025-01-19", 60.0),
    (3, 2, "2025-02-02", 215.0),
    (4, 2, "2025-02-11", 35.0),
    (5, 3, "2025-02-23", 480.0),
    (6, 3, "2025-03-01", 25.0),
    (7, 1, "2025-03-14", 187.5),
    (8, 4, "2025-03-20", 120.0),
    (9, 4, "2025-04-02", 302.5),
    (10, 2, "2025-04-15", 60.0),
    (11, 3, "2025-04-27", 240.0),
    (12, 1, "2025-05-06", 65.0),
]

ITEMS = [
    (1, 1, 1), (1, 2, 2), (1, 3, 1),
    (2, 4, 1),
    (3, 3, 1), (3, 1, 1),
    (4, 6, 1),
    (5, 3, 2),
    (6, 1, 1),
    (7, 5, 1), (7, 2, 1),
    (8, 4, 2),
    (9, 3, 1), (9, 4, 1),
    (10, 4, 1),
    (11, 3, 1),
    (12, 4, 1), (12, 2, 1),
]

DDL = [
    """CREATE TABLE customers (
    customer_id INTEGER PRIMARY KEY,
    name        TEXT NOT NULL,
    city        TEXT
)""",
    """CREATE TABLE customer_profile (
    customer_id INTEGER PRIMARY KEY REFERENCES customers(customer_id),
    phone       TEXT NOT NULL
)""",
    """CREATE TABLE products (
    product_id INTEGER PRIMARY KEY,
    name       TEXT NOT NULL,
    price      REAL NOT NULL
)""",
    """CREATE TABLE orders (
    order_id    INTEGER PRIMARY KEY,
    customer_id INTEGER NOT NULL REFERENCES customers(customer_id),
    order_date  TEXT NOT NULL,
    total       REAL NOT NULL
)""",
    """CREATE TABLE order_items (
    order_id   INTEGER NOT NULL REFERENCES orders(order_id),
    product_id INTEGER NOT NULL REFERENCES products(product_id),
    qty        INTEGER NOT NULL,
    PRIMARY KEY (order_id, product_id)
)""",
]

TABLES = ["customers", "customer_profile", "products", "orders", "order_items"]
