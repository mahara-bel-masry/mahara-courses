# step 6: raise is how your own code reports a bad row
def parse_amount(raw):
    if raw is None:
        raise ValueError('amount is missing')
    try:
        return float(raw)
    except ValueError:
        raise ValueError('amount is not a number: %r' % raw)

for raw in ['12.50', 'N/A', None]:
    try:
        print('%r -> %.2f' % (raw, parse_amount(raw)))
    except ValueError as e:
        print('%r -> ValueError: %s' % (raw, e))
print('')
print('raise stops the function at that line, and the message travels with the exception')
