# step 9: one test, many cases, and you see which case failed
import unittest

def qty_of(raw):
    return int(raw)

class TestTable(unittest.TestCase):
    def test_cases(self):
        cases = [('1', 1), ('7', 7), ('0', 0), ('12', 12), ('-3', -3), ('100', 100)]
        for raw, want in cases:
            with self.subTest(raw=raw):
                self.assertEqual(qty_of(raw), want)

r = unittest.TextTestRunner(verbosity=0).run(unittest.TestLoader().loadTestsFromTestCase(TestTable))
print('cases: 6 | tests run: %d | failures: %d' % (r.testsRun, len(r.failures)))
