# step 8: a red test is information, not a disaster
import unittest

def discount(price):
    return price * 0.9

class WrongTest(unittest.TestCase):
    def test_discount(self):
        self.assertEqual(discount(100), 85.0)   # wrong expectation on purpose

class RightTest(unittest.TestCase):
    def test_discount(self):
        self.assertEqual(discount(100), 90.0)

r1 = unittest.TextTestRunner(verbosity=0).run(unittest.TestLoader().loadTestsFromTestCase(WrongTest))
print('first run: tests %d | failures %d | ok %s' % (r1.testsRun, len(r1.failures), r1.wasSuccessful()))
r2 = unittest.TextTestRunner(verbosity=0).run(unittest.TestLoader().loadTestsFromTestCase(RightTest))
print('second run: tests %d | failures %d | ok %s' % (r2.testsRun, len(r2.failures), r2.wasSuccessful()))
print('')
print('the test that failed was right about the code being wrong: the expectation was the bug')
