import cleaning

lines = ["1001|Cairo|3|120.50", "1004|CAIRO|x|80.00"]
kept, rejected = cleaning.clean_rows(lines)
print("kept:", kept)
print("rejected:", rejected)
