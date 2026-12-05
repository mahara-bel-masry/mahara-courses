echo "--- ex1: strip and title"
python3.13 -c 'print(repr("  hala   samir ".strip().title()), repr(" ".join("  hala   samir ".split()).title()))'
echo "--- ex2: parse a price"
python3.13 -c 'print(float("1,200.00".replace(",", "")) * 3)'
echo "--- ex3: count bad lines in the second file"
printf '2001;A;Cairo;1;10\n2002;B;Giza;two;20\n' > data/ex3.txt
python3.13 script/parse_orders.py data/ex3.txt
