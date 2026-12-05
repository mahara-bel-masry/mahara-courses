def parse_row(line):
    """Return (order, None) for a clean row, or (None, reason) for a rejected one."""
    parts = [p.strip() for p in line.strip().split("|")]
    if len(parts) != 4:
        return None, "field count"
    return tuple(parts), None

print(parse_row.__doc__)
print(parse_row("1001|Cairo|3|120.50"))
print(parse_row("1003 | Alexandria"))
