SOLUTION_FILE = 'solution.py'

import unittest
from solution import compare_search

class Examples(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(compare_search(*({'a': False, 'b': True}, {'b': False, 'a': True})), (['a'], ['b'], []))
    def test_case_2(self):
        self.assertEqual(compare_search(*({'old': True}, {'new': True})), ([], [], ['new', 'old']))

class V10_M01_2(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(compare_search(*({'a': False, 'b': True}, {'b': False, 'a': True})), (['a'], ['b'], []))
    def test_case_2(self):
        self.assertEqual(compare_search(*({'old': True}, {'new': True})), ([], [], ['new', 'old']))
    def test_case_3(self):
        self.assertEqual(compare_search(*({}, {})), ([], [], []))
    def test_case_4(self):
        self.assertEqual(compare_search(*({'x': False, 'y': True}, {'y': True, 'x': False})), ([], [], []))
    def test_case_5(self):
        self.assertEqual(compare_search(*({'z': False, 'x': True, 'a': False}, {'a': True, 'z': True})), (['a', 'z'], [], ['x']))
    def test_case_6(self):
        self.assertEqual(compare_search(*({}, {'c': False, 'a': True})), ([], [], ['a', 'c']))
    def test_case_7(self):
        self.assertEqual(compare_search(*({'x': False, 'b': True}, {'y': False, 'b': False})), ([], ['b'], ['x', 'y']))
