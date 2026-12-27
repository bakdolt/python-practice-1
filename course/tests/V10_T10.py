SOLUTION_FILE = 'solution.py'

import unittest
from solution import visible_hits

class Examples(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(visible_hits(*([{'id': 'a', 'tenant': 'T', 'score': 5}, {'id': 'b', 'tenant': 'X', 'score': 8}], 'T', ['a', 'b'], 1)), ['a'])
    def test_case_2(self):
        self.assertEqual(visible_hits(*([{'id': 'a', 'tenant': 'T', 'score': 5}], 'T', [], 2)), [])

class V10_T10(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(visible_hits(*([{'id': 'a', 'tenant': 'T', 'score': 5}, {'id': 'b', 'tenant': 'X', 'score': 8}], 'T', ['a', 'b'], 1)), ['a'])
    def test_case_2(self):
        self.assertEqual(visible_hits(*([{'id': 'a', 'tenant': 'T', 'score': 5}], 'T', [], 2)), [])
    def test_case_3(self):
        self.assertEqual(visible_hits(*([], 'T', ['a'], 3)), [])
    def test_case_4(self):
        self.assertEqual(visible_hits(*([{'id': 'b', 'tenant': 'T', 'score': 4}, {'id': 'a', 'tenant': 'T', 'score': 4}], 'T', ['a', 'b'], 5)), ['b', 'a'])
    def test_case_5(self):
        self.assertEqual(visible_hits(*([{'id': 'x', 'tenant': 'T', 'score': 9}, {'id': 'b', 'tenant': 'T', 'score': 1}], 'T', ['b'], 1)), ['b'])
    def test_case_6(self):
        self.assertEqual(visible_hits(*([{'id': 'a', 'tenant': 'T', 'score': 2}], 'T', ['a'], 0)), [])
    def test_case_7(self):
        self.assertEqual(visible_hits(*([{'id': 'x', 'tenant': 'T', 'score': 1}, {'id': 'y', 'tenant': 'T', 'score': 2}], 'T', ['x', 'y'], 2)), ['y', 'x'])
