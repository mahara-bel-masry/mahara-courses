# step 8: nested loops - the cross table, and what it costs.
import csv, timeit
rows = list(csv.DictReader(open('data/dirty_orders.csv', newline='', encoding='utf-8')))
cities = ['cairo', 'giza', 'alex', 'mansoura', 'asyut']
statuses = ['new', 'paid', 'shipped', 'refunded']

def cross():
    table = {}
    for c in cities:
        for s in statuses:
            n = 0
            for r in rows:
                if r['city'] == c and r['status'] == s:
                    n += 1
            table[(c, s)] = n
    return table

t = timeit.timeit(cross, number=1)
table = cross()
print('rows:', len(rows))
print('cells:', len(table))
print('cairo/paid:', table[('cairo', 'paid')])
print('one nested pass took %.2f seconds' % t)
print('this is the shape that makes people think python is slow - it is the loops, not the language')
