SOLUTION_FILE = 'solution.py'

import unittest
from solution import index_pages

class Examples(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(index_pages(*('doc', ['Тариф', 'Цена'], 3)), [['doc', 1, 0, 'Тар'], ['doc', 1, 3, 'иф'], ['doc', 2, 0, 'Цен'], ['doc', 2, 3, 'а']])
    def test_case_2(self):
        self.assertEqual(index_pages(*('R', ['', 'Код'], 5)), [['R', 2, 0, 'Код']])

class V10_T08(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(index_pages(*('doc', ['Тариф', 'Цена'], 3)), [['doc', 1, 0, 'Тар'], ['doc', 1, 3, 'иф'], ['doc', 2, 0, 'Цен'], ['doc', 2, 3, 'а']])
    def test_case_2(self):
        self.assertEqual(index_pages(*('R', ['', 'Код'], 5)), [['R', 2, 0, 'Код']])
    def test_case_3(self):
        self.assertEqual(index_pages(*('X', [], 1)), [])
    def test_case_4(self):
        self.assertEqual(index_pages(*('Y', ['', ''], 4)), [])
    def test_case_5(self):
        self.assertEqual(index_pages(*('Z', ['abcd'], 2)), [['Z', 1, 0, 'ab'], ['Z', 1, 2, 'cd']])
    def test_case_6(self):
        self.assertEqual(index_pages(*('Q', [' а '], 1)), [['Q', 1, 0, ' '], ['Q', 1, 1, 'а'], ['Q', 1, 2, ' ']])
