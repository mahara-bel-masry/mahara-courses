# Writes data/raw_lines.txt: 8 invented, messy order lines. Not real data.
lines = [
    "  1001 ; Ahmed Ali ; cairo ; 3 ; 120.50  ",
    "1002;SARA HASSAN;Giza;1;45",
    "1003 ; mona  said ; alexandria ; 2 ; 1,200.00",
    "1004;Omar Fathy;CAIRO;x;80",
    "1005 ; Laila Nour ; Giza ; 5 ; 19.99",
    "1006;;Cairo;2;60",
    "1007 ; Youssef Adel ; Alexandria ; 10 ; 7.5 ",
    "1008;Hala Samir;giza;1;300",
]
with open("data/raw_lines.txt", "w", encoding="utf-8") as f:
    f.write("\n".join(lines) + "\n")
print("wrote", len(lines), "lines")
