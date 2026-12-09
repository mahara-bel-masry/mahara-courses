# step 16: the tests hold the numbers, so a change that breaks them shows up here
import logging, unittest, json
from pipeline import run

logging.getLogger('orders').setLevel(logging.ERROR)

class TestResult(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with open('data/expected.json', encoding='utf-8') as f:
            cls.exp = json.load(f)
        cls.rep = run('data/orders.csv')

    def test_total_rows(self):
        self.assertEqual(self.rep['clean'] + sum(self.rep['counts'].values()), self.exp['rows'])

    def test_clean(self):
        self.assertEqual(self.rep['clean'], self.exp['clean'])

    def test_counts(self):
        self.assertEqual(self.rep['counts']['empty city'], self.exp['empty_city'])
        self.assertEqual(self.rep['counts']['qty word'], self.exp['qty_word'])
        self.assertEqual(self.rep['counts']['qty negative'], self.exp['qty_negative'])
        self.assertEqual(self.rep['counts']['price comma'], self.exp['price_comma'])
        self.assertEqual(self.rep['counts']['status case'], self.exp['status_case'])

if __name__ == '__main__':
    unittest.main(verbosity=2)
