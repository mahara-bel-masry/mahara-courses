# step 17: a file with the wrong header must fail, and the test proves it does
import unittest, os
from pipeline import run
from errors import BadRow

with open('data/wrong_header.csv', 'w', encoding='utf-8') as f:
    f.write('id,city,qty\n1,cairo,2\n')

class TestBadFile(unittest.TestCase):
    def test_wrong_header_raises(self):
        with self.assertRaises(BadRow) as ctx:
            run('data/wrong_header.csv')
        self.assertEqual(ctx.exception.reason, 'header')

    def test_missing_file_raises(self):
        with self.assertRaises(FileNotFoundError):
            run('data/not_here.csv')

if __name__ == '__main__':
    unittest.main(verbosity=2)
