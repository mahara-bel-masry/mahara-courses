# step 3: try/except keeps the program alive
values = ['12.50', 'N/A', '7', '12,50', '9.99']
total = 0.0
for v in values:
    try:
        total += float(v)
        print('%-7s -> added' % v)
    except ValueError as e:
        print('%-7s -> skipped (%s)' % (v, e))
print('')
print('total: %.2f' % total)
print('without the try, the loop stops at the first bad value and the rest is lost')
