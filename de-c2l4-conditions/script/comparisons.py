# What each comparison returns, and the trap of comparing text with numbers.
print("3 == 3:", 3 == 3)
print("3 != 3:", 3 != 3)
print("3 > 5:", 3 > 5)
print("3 <= 3:", 3 <= 3)
print("---")
print("'Cairo' == 'cairo':", "Cairo" == "cairo")
print("'Cairo'.lower() == 'cairo':", "Cairo".lower() == "cairo")
print("---")
print("'10' == 10:", "10" == 10)
print("'10' < '9':", "10" < "9")
print("int('10') < 9:", int("10") < 9)
print("---")
qty_text = "3"
price = 120.5
print("qty_text * 2:", qty_text * 2)
print("int(qty_text) * 2:", int(qty_text) * 2)
