# step 4: unittest groups the checks and counts them
import unittest

def qty_of(raw):
    return int(raw)

class TestQty(unittest.TestCase):
    def test_plain_number(self):
        self.assertEqual(qty_of('3'), 3)

    def test_zero(self):
        self.assertEqual(qty_of('0'), 0)

    def test_word_raises(self):
        with self.assertRaises(ValueError):
            qty_of('two')

if __name__ == '__main__':
    unittest.main(verbosity=2)
