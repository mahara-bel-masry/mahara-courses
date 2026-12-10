# step 13: retry a call that can fail for a while, then give up loudly
from errors import BadRow

attempts = {'n': 0}

def flaky():
    attempts['n'] += 1
    if attempts['n'] < 3:
        raise BadRow('bad ts', attempts['n'], 'temporary')
    return 'ok on attempt %d' % attempts['n']

def with_retry(fn, limit=3):
    for i in range(1, limit + 1):
        try:
            return fn()
        except BadRow as e:
            print('attempt %d failed: %s' % (i, e.reason))
            if i == limit:
                raise

print(with_retry(flaky))
print('')
attempts['n'] = 0
def always_bad():
    attempts['n'] += 1
    raise BadRow('non numeric', attempts['n'], 'never works')
try:
    with_retry(always_bad, limit=3)
except BadRow as e:
    print('gave up after %d attempts: %s' % (attempts['n'], e))
print('')
print('retry is only for failures that can pass later; a bad row will never pass, so it belongs in the counts')
