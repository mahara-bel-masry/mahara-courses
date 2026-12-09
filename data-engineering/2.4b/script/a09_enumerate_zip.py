# step 9: walking two lists together, and knowing the position.
names = ['cairo', 'giza', 'alex']
counts = [40133, 40145, 39880]
for i, (n, c) in enumerate(zip(names, counts), 1):
    print('%d. %-8s %d' % (i, n, c))
print('')
print('zip stops at the shorter list:', list(zip([1, 2, 3], ['a', 'b'])))
print('enumerate gives the position without a manual counter')
