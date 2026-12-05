import csv, sys
from common import version_line
print(version_line())
rows = [("order_id","item","qty","price"),
 (1,"MOUSE",2,150),(2,"LAMP",1,320),(3,"MUG",4,45),(4,"PEN",10,8),(5,"BAG",1,410),
 (6,"MOUSE",1,150),(7,"NOTE",3,25),(8,"MUG",2,45)]
with open("data/orders_sample.csv","w",newline="") as f:
    csv.writer(f).writerows(rows)
print("wrote data/orders_sample.csv with", len(rows)-1, "data rows")
