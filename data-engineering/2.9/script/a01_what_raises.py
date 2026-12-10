# step 2: the same call, three ways it can fail
cases = [('int("42")', lambda: int('42')),
         ('int("N/A")', lambda: int('N/A')),
         ('{}["amount"]', lambda: {}['amount']),
         ('open("data/missing.json")', lambda: open('data/missing.json'))]
for label, fn in cases:
    try:
        r = fn()
        print('%-26s -> ok: %r' % (label, r))
    except Exception as e:
        print('%-26s -> %s: %s' % (label, type(e).__name__, e))
print('')
print('an exception is an object: it has a type and a message, and it stops the line it happened on')
