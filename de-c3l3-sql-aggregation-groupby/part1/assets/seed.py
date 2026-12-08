DATA = """Cairo,3,25.0,2025-01-04,paid
Cairo,7,12.5,2025-01-19,paid
Giza,2,240.0,2025-02-02,pending
Giza,9,60.0,2025-02-11,paid
Alexandria,1,180.0,2025-02-23,cancelled
Cairo,5,35.0,2025-03-01,
,4,90.0,2025-03-14,paid
Aswan,8,15.0,2025-03-20,pending
Giza,6,44.5,2025-04-02,paid
Cairo,,70.0,2025-04-15,cancelled
Alexandria,3,240.0,2025-04-27,paid
,2,65.0,2025-05-06,
Aswan,10,8.0,2025-05-11,pending
Cairo,1,120.0,2025-05-19,paid
Giza,5,33.0,2025-06-03,
Cairo,4,55.0,2025-06-14,pending
,7,21.0,2025-06-25,cancelled
Alexandria,2,140.0,2025-07-02,paid
Aswan,6,18.0,2025-07-18,
,3,75.0,2025-07-29,paid
Cairo,9,48.0,2025-08-05,paid
Giza,4,52.0,2025-08-13,pending
Alexandria,6,26.0,2025-08-21,paid
Aswan,5,64.0,2025-09-02,paid
Cairo,2,31.0,2025-09-09,paid
Giza,8,19.0,2025-09-17,pending
Alexandria,7,88.0,2025-09-25,paid
Cairo,6,42.0,2025-10-03,paid
Aswan,4,95.0,2025-10-12,paid
Giza,3,37.0,2025-10-20,
Cairo,10,29.0,2025-10-28,paid
Alexandria,5,110.0,2025-11-05,paid
Cairo,8,16.0,2025-11-13,pending
Giza,7,58.0,2025-11-21,paid
Aswan,2,72.0,2025-11-29,paid
Cairo,5,45.0,2025-12-07,paid
Alexandria,9,23.0,2025-12-15,pending
Cairo,3,67.0,2025-12-23,paid
Giza,6,34.0,2025-12-30,pending
Aswan,,120.0,2025-12-31,paid"""

DDL = """CREATE TABLE orders (
    order_id   INTEGER PRIMARY KEY,
    city       TEXT,
    qty        INTEGER,
    price      REAL NOT NULL,
    order_date TEXT NOT NULL,
    status     TEXT
)"""


def rows():
    out = []
    for i, line in enumerate(DATA.split("\n"), start=1):
        city, qty, price, d, status = line.split(",")
        out.append((i,
                    city if city else None,
                    int(qty) if qty else None,
                    float(price), d,
                    status if status else None))
    return out
