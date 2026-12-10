# step 16: JSONDecodeError is a ValueError, so except ValueError is wider than you think
import json
print('JSONDecodeError parents: %s' % ' <- '.join(c.__name__ for c in json.JSONDecodeError.__mro__[:4]))
print('is ValueError: %s' % issubclass(json.JSONDecodeError, ValueError))
for text in ['{"a": 1}', '{"a": 1']:
    try:
        print('%-10s -> %r' % (text, json.loads(text)))
    except ValueError as e:
        print('%-10s -> %s: %s' % (text, type(e).__name__, e))
print('')
print('catch the narrowest type that can happen; catch ValueError and you also catch a broken JSON line')
