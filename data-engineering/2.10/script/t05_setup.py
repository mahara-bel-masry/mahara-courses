# step 6: setUp runs before every test, so each test starts from the same state
import logging, unittest, json
from pipeline import run

logging.getLogger('orders').setLevel(logging.ERROR)

class TestPipelineOnSeed(unittest.TestCase):
    def setUp(self):
        with open('data/expected.json', encoding='utf-8') as f:
            self.exp = json.load(f)
        self.rep = run('data/orders.csv')

    def test_rows_add_up(self):
        self.assertEqual(self.rep['clean'] + sum(self.rep['counts'].values()), self.exp['rows'])

    def test_clean_count(self):
        self.assertEqual(self.rep['clean'], self.exp['clean'])

    def test_every_reason(self):
        self.assertEqual(self.rep['counts']['empty city'], self.exp['empty_city'])
        self.assertEqual(self.rep['counts']['qty word'], self.exp['qty_word'])

if __name__ == '__main__':
    unittest.main(verbosity=2)
