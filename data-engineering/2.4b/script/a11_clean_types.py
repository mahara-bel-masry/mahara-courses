# step 11: cleaning step two - convert, and decide what a failure means.
import csv
def to_int(v):
    try:
        return int(v), None
    except (TypeError, ValueError):
        return None, 'qty not an integer'

def to_float(v):
    if v is None:
        return None, 'price missing'
    v = v.strip().replace(',', '')
    if v.upper() == 'N/A' or v == '':
        return None, 'price missing'
    try:
        return float(v), None
    except ValueError:
        return None, 'price not a number'

cases = [('3', '120.50'), ('two', '10'), ('-2', '10'), ('1', ''), ('1', 'N/A'), ('2', '1,200.50'), ('2', '0')]
for q, p in cases:
    qi, qe = to_int(q)
    pf, pe = to_float(p)
    print('qty=%-4r price=%-9r -> qty %s | price %s' % (q, p, qi if qi is not None else qe, pf if pf is not None else pe))
print('')
print('the reason string is the value: a cleaning report is a count of reasons, not a count of rows')
