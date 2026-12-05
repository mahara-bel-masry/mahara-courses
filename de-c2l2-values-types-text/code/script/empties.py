for v in ["", " ", "0", None, 0, 0.0, []]:
    print(f"{v!r:<6} bool -> {bool(v)}")
name = ""
print("name == '' ->", name == "", "| name is None ->", name is None, "| not name ->", not name)
