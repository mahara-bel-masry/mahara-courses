# step 3: one chain, one decision, and a final else that never hides a case.
def action(status):
    if status == 'paid':
        return 'ship'
    elif status == 'shipped':
        return 'track'
    elif status == 'refunded':
        return 'close'
    elif status == 'new':
        return 'review'
    else:
        return 'reject: unknown status'

for s in ['paid', 'shipped', 'refunded', 'new', 'PAID', '']:
    print('%-9r -> %s' % (s, action(s)))
