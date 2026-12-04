# Makes the invented orders file for the lesson. Seeded, so every run gives the same file.
import csv, random, sys, sqlite3
print("python", sys.version.split()[0], "| sqlite", sqlite3.sqlite_version)
random.seed(11)
products = {"NOTE":("Notebook",35.0),"PEN":("Pen box",20.0),"BAG":("Backpack",450.0),"LAMP":("Lamp",180.0),"MOUSE":("Mouse",250.0)}
rows=[]
for i in range(1,41):
    pid=random.choice(list(products)); day=random.randint(1,28)
    rows.append([1000+i, "C"+random.choice("ABCDEFGHI"), pid, random.randint(1,4), products[pid][1],
        f"2026-11-{day:02d}"])
# five deliberate problems, so the pipeline has something to catch
rows[6][1]=""                 # missing customer
rows[13][3]=-2                # negative quantity
rows[20][5]="2026-13-40"      # impossible date
rows.append(list(rows[3]))    # exact duplicate of an earlier row
rows[30][4]="abc"             # price is text
with open("data/orders_raw.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow(["order_id","customer_id","product_id","qty","unit_price","order_date"]); w.writerows(rows)
print("wrote data/orders_raw.csv rows:", len(rows))
