# step 10: except Exception is wide; a bare except is wider and hides bugs
def risky(kind):
    if kind == 'value':
        raise ValueError('bad value')
    if kind == 'key':
        raise KeyError('amount')
    if kind == 'type':
        raise TypeError('amount is None')
    return 'fine'

for kind in ['value', 'key', 'type', 'none']:
    try:
        print('%-6s -> %s' % (kind, risky(kind)))
    except Exception as e:
        print('%-6s -> caught %s: %s' % (kind, type(e).__name__, e))
print('')
print('Exception does not catch KeyboardInterrupt or SystemExit; those are BaseException, and they should stop the program')
print('a bare except catches them too, which is why it is the wrong tool here')
