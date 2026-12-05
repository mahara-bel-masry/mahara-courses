# Writes data/rows.txt: 14 invented order rows, pipe separated, with deliberate defects.
rows = [
    "1001|Cairo|3|120.50",
    "1002|Giza|1|45.00",
    " 1003 | Alexandria | 2 | 1200.00 ",
    "1004|CAIRO|x|80.00",
    "1005|Giza|5|19.99",
    "1006||2|60.00",
    "1007|Alexandria|10|7.50",
    "1008|giza|1|300.00",
    "1009|Cairo|4|15.25",
    "1010|Giza|2|88.00",
    "1003|Cairo|2|1200.00",
    "1011|Luxor|1|40.00",
    "1012|Aswan|0|50.00",
    "1013|Cairo|2|-15.00",
]
with open("data/rows.txt", "w", encoding="utf-8") as f:
    f.write("\n".join(rows) + "\n")
print("wrote", len(rows), "rows")
