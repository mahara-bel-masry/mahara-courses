# step 7: your own exception type carries what you need
from errors import BadRow

e = BadRow('non numeric', 41, 'N/A 12.50')
print('type: %s' % type(e).__name__)
print('str: %s' % str(e))
print('reason: %s' % e.reason)
print('line_no: %d' % e.line_no)
print('detail: %s' % e.detail)
print('is an Exception: %s' % isinstance(e, Exception))
try:
    raise BadRow('negative', 9, '-5.00')
except BadRow as caught:
    print('caught reason: %s' % caught.reason)
print('')
print('a plain Exception cannot tell you which row failed; this one can')
