from cleaning import parse_row

for line in ["1001|Cairo|3|120.50", "1013|Cairo|2|-15.00"]:
    print(line, "->", parse_row(line))
