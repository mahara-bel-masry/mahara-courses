# step 7: running a suite from code and reading the result
import unittest

class A(unittest.TestCase):
    def test_one(self):
        self.assertEqual(1 + 1, 2)
    def test_two(self):
        self.assertTrue('cairo'.startswith('cai'))

class B(unittest.TestCase):
    def test_three(self):
        self.assertEqual(sorted([3, 1, 2]), [1, 2, 3])

loader = unittest.TestLoader()
suite = unittest.TestSuite([loader.loadTestsFromTestCase(A), loader.loadTestsFromTestCase(B)])
res = unittest.TextTestRunner(verbosity=1).run(suite)
print('')
print('tests run: %d | failures: %d | errors: %d | was successful: %s'
      % (res.testsRun, len(res.failures), len(res.errors), res.wasSuccessful()))
