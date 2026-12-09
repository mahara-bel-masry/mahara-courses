# step 5: testing the failure path, not only the happy path
import unittest
from pipeline import clean_row
from errors import BadRow

class TestCleanRow(unittest.TestCase):
    def good(self):
        return {'order_id': '1', 'city': 'cairo', 'qty': '2', 'price': '10.00', 'status': 'paid'}

    def test_good_row(self):
        r = clean_row(self.good(), 2)
        self.assertEqual(r['qty'], 2)
        self.assertEqual(r['price'], 10.0)

    def test_empty_city(self):
        row = self.good(); row['city'] = ''
        with self.assertRaises(BadRow) as ctx:
            clean_row(row, 5)
        self.assertEqual(ctx.exception.reason, 'empty city')

    def test_qty_word_keeps_cause(self):
        row = self.good(); row['qty'] = 'two'
        with self.assertRaises(BadRow) as ctx:
            clean_row(row, 6)
        self.assertEqual(ctx.exception.reason, 'qty word')
        self.assertIsInstance(ctx.exception.__cause__, ValueError)

if __name__ == '__main__':
    unittest.main(verbosity=2)
