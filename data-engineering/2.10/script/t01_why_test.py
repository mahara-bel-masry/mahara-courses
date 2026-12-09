# step 2: the eye is not a test
def total(items):
    s = 0
    for it in items:
        s += it['qty'] * it['price']
    return s

small = [{'qty': 2, 'price': 10.0}, {'qty': 1, 'price': 5.5}]
print('looks right: %r -> %.2f' % (small, total(small)))
print('empty list -> %.2f' % total([]))
print('one item with qty 0 -> %.2f' % total([{'qty': 0, 'price': 99.0}]))
print('')
print('the eye says fine on all three, and the third one hides a real question: is qty 0 allowed?')
print('a test writes the answer down, so the next change cannot quietly break it')
