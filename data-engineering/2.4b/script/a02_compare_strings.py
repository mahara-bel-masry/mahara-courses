# step 2: the same word in different clothes - case and spaces.
values = ['paid', 'Paid', 'PAID', ' paid ', 'paid\n']
for v in values:
    print('%-8r == paid: %-5s | strip().lower() == paid: %s' % (v, v == 'paid', v.strip().lower() == 'paid'))
print('')
print('raw matches:', sum(1 for v in values if v == 'paid'), 'of', len(values))
print('normalised matches:', sum(1 for v in values if v.strip().lower() == 'paid'), 'of', len(values))
