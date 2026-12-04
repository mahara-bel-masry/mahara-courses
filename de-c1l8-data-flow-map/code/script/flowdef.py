# Lesson 1.8: the data-flow map of the made-up shop, written as data: nodes and edges.
NODES = {
    "web_orders.csv": "source", "payments.jsonl": "source", "products.csv": "source",
    "raw_orders": "raw table", "raw_payments": "raw table", "raw_products": "raw table",
    "clean_orders": "clean table", "rejects": "clean table",
    "daily_revenue": "served table", "top_products": "served table", "payment_check": "served table",
    "owner": "reader",
}
EDGES = [
    ("web_orders.csv", "raw_orders", "load_raw"), ("payments.jsonl", "raw_payments", "load_raw"),
    ("products.csv", "raw_products", "load_raw"),
    ("raw_orders", "clean_orders", "clean"), ("raw_orders", "rejects", "clean"),
    ("clean_orders", "daily_revenue", "serve"), ("clean_orders", "top_products", "serve"),
    ("clean_orders", "payment_check", "serve"), ("raw_payments", "payment_check", "serve"),
    ("raw_products", "daily_revenue", "serve"), ("raw_products", "top_products", "serve"),
    ("daily_revenue", "owner", "read"), ("top_products", "owner", "read"), ("payment_check", "owner", "read"),
]
