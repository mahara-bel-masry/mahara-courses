# step 3: assert is the smallest test
def add_one(n):
    return n + 1

assert add_one(1) == 2
assert add_one(-1) == 0
print('two asserts passed, program continued')
try:
    assert add_one(2) == 4, 'add_one(2) should be 3'
except AssertionError as e:
    print('AssertionError: %s' % e)
print('')
print('assert stops the script at the first wrong claim, and the message says which claim')
print('assert is for checks, not for validating user data: python -O removes it')
