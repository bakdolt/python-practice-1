SOLUTION_FILE = 'solution.py'

import unittest
from solution import index_repairs

class Examples(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(index_repairs(*({'a': 2, 'b': None}, {'a': 1}, {'a': 2, 'b': 1})), ([('a', 'upsert')], [('b', 'delete')]))
    def test_case_2(self):
        self.assertEqual(index_repairs(*({'d': 1}, {}, {'x': 1})), ([('d', 'upsert')], [('d', 'upsert'), ('x', 'delete')]))

class V10_M02(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(index_repairs(*({'a': 2, 'b': None}, {'a': 1}, {'a': 2, 'b': 1})), ([('a', 'upsert')], [('b', 'delete')]))
    def test_case_2(self):
        self.assertEqual(index_repairs(*({'d': 1}, {}, {'x': 1})), ([('d', 'upsert')], [('d', 'upsert'), ('x', 'delete')]))
    def test_case_3(self):
        self.assertEqual(index_repairs(*({}, {}, {})), ([], []))
    def test_case_4(self):
        self.assertEqual(index_repairs(*({'x': None}, {}, {})), ([], []))
    def test_case_5(self):
        self.assertEqual(index_repairs(*({'a': 0}, {'a': 0}, {'a': 1})), ([], [('a', 'upsert')]))
    def test_case_6(self):
        self.assertEqual(index_repairs(*({}, {'z': 2, 'a': 3}, {'a': 3})), ([('a', 'delete'), ('z', 'delete')], [('a', 'delete')]))
    def test_case_7(self):
        self.assertEqual(index_repairs(*({'z': 4, 'y': None}, {'y': 2}, {'z': 4})), ([('y', 'delete'), ('z', 'upsert')], []))
