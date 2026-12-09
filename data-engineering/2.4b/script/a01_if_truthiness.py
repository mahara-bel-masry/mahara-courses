# step 1: "if value:" is not the same question as "if the value is valid".
samples = ['', None, '0', 0, 'N/A', 'cairo', ' ', 0.0]
for v in samples:
    print('%-8r -> if value: %-5s | is None: %-5s | == "" : %s' % (v, bool(v), v is None, v == ''))
print('')
print('a space passes the if test but is not a city')
print('zero and 0.0 fail the test, and sometimes zero is a real number')
