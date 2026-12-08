DDL = """CREATE TABLE orders (
    order_id   INTEGER PRIMARY KEY,
    city       TEXT,
    qty        INTEGER,
    price      REAL NOT NULL,
    order_date TEXT NOT NULL,
    status     TEXT
)"""

ROWS = [
    (1, "Cairo", 3, 25.0, "2025-01-04", "paid"),
    (2, "Cairo", 7, 12.5, "2025-01-19", "paid"),
    (3, "Giza", 2, 240.0, "2025-02-02", "pending"),
    (4, "Giza", 9, 60.0, "2025-02-11", "paid"),
    (5, "Alexandria", 1, 180.0, "2025-02-23", "cancelled"),
    (6, "Cairo", 5, 35.0, "2025-03-01", None),
    (7, None, 4, 90.0, "2025-03-14", "paid"),
    (8, "Aswan", 8, 15.0, "2025-03-20", "pending"),
    (9, "Giza", 6, 44.5, "2025-04-02", "paid"),
    (10, "Cairo", None, 70.0, "2025-04-15", "cancelled"),
    (11, "Alexandria", 3, 240.0, "2025-04-27", "paid"),
    (12, None, 2, 65.0, "2025-05-06", None),
    (13, "Aswan", 10, 8.0, "2025-05-11", "pending"),
    (14, "Cairo", 1, 120.0, "2025-05-19", "paid"),
    (15, "Giza", 5, 33.0, "2025-06-03", None),
    (16, "Cairo", 4, 55.0, "2025-06-14", "pending"),
    (17, None, 7, 21.0, "2025-06-25", "cancelled"),
    (18, "Alexandria", 2, 140.0, "2025-07-02", "paid"),
    (19, "Aswan", 6, 18.0, "2025-07-18", None),
    (20, None, 3, 75.0, "2025-07-29", "paid"),
]
