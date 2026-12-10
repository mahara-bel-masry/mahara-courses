# step 8: what every exception already has
from errors import BadRow

try:
    int('N/A')
except ValueError as e:
    print('class: %s' % type(e).__name__)
    print('args: %r' % (e.args,))
    print('str: %s' % str(e))
    print('parents: %s' % ' <- '.join(c.__name__ for c in type(e).__mro__[:4]))
print('')
e = BadRow('bad ts', 12, "'2026-13-45 99:99'")
print('BadRow args: %r' % (e.args,))
print('BadRow parents: %s' % ' <- '.join(c.__name__ for c in type(e).__mro__[:4]))
print('')
print('KeyError, ValueError, JSONDecodeError and BadRow are all Exception; that is why one except Exception catches them')
