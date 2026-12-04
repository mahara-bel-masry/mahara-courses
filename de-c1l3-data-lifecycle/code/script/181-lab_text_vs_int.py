# Lesson 1.3 lab: why store keeps qty as text and process converts it. Invented values, in memory.
import sqlite3
from common import versions
versions()
con = sqlite3.connect(":memory:")
con.execute("CREATE TABLE t_text (qty TEXT)")
con.execute("CREATE TABLE t_int (qty INTEGER)")
for v in ("9", "10", "100", "2"):
    con.execute("INSERT INTO t_text VALUES (?)", (v,))
    con.execute("INSERT INTO t_int VALUES (?)", (int(v),))
print("text sorted:", [r[0] for r in con.execute("SELECT qty FROM t_text ORDER BY qty")])
print("int sorted: ", [r[0] for r in con.execute("SELECT qty FROM t_int ORDER BY qty")])
print("max as text:", con.execute("SELECT MAX(qty) FROM t_text").fetchone()[0], "| max as int:",
    con.execute("SELECT MAX(qty) FROM t_int").fetchone()[0])
print("typeof:", con.execute("SELECT typeof(qty) FROM t_text LIMIT 1").fetchone()[0],
    con.execute("SELECT typeof(qty) FROM t_int LIMIT 1").fetchone()[0])
# What an INTEGER column does with a word or an empty string (sqlite default tables, not STRICT).
con.execute("CREATE TABLE t_word (qty INTEGER)")
for v in ("5", "اتنين", "", "7.5", "12"):
    con.execute("INSERT INTO t_word VALUES (?)", (v,))
print("INTEGER column, values in:", ["5", "word", "empty", "7.5", "12"])
print("typeof stored:", [r[0] for r in con.execute("SELECT typeof(qty) FROM t_word")])
print("max:", con.execute("SELECT MAX(qty) FROM t_word").fetchone()[0] == "اتنين", "(the word counts as the largest)")
