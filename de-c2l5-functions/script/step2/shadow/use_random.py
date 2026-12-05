import random

try:
    print(random.randint(1, 6))
except AttributeError:
    print("random.randint is missing; random came from:", random.__file__)
