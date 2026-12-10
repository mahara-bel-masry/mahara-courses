# step 4: different exceptions, different handlers
rows = [{'amount': '10'}, {'amount': 'x'}, {'city': 'cairo'}, {'amount': '-5'}]
for r in rows:
    try:
        v = float(r['amount'])
        if v < 0:
            raise ValueError('negative amount')
        print('%r -> ok %.2f' % (r, v))
    except KeyError as e:
        print('%r -> KeyError: no key %s' % (r, e))
    except ValueError as e:
        print('%r -> ValueError: %s' % (r, e))
print('')
print('the handler you write is the handler that runs; anything you do not catch keeps going up')
