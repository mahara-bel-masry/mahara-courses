# step 4: guard clauses - reject early, keep the happy path flat.
def check_row(city, qty, price):
    if not city:
        return 'empty city'
    if not isinstance(qty, int) or qty <= 0:
        return 'bad qty'
    try:
        p = float(price)
    except (TypeError, ValueError):
        return 'bad price'
    if p <= 0:
        return 'bad price'
    return None

cases = [('cairo', 2, '120.5'), ('', 2, '120.5'), ('giza', -1, '10'),
         ('alex', 2, ''), ('asyut', 2, 'N/A'), ('giza', 'two', '10'), ('cairo', 1, '0')]
for c in cases:
    print('%-28r -> %s' % (c, check_row(*c) or 'ok'))
