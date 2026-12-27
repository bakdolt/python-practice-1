SOLUTION_FILE = 'solution.py'

import unittest
from solution import compare_versions

class Examples(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(compare_versions(*({'a': True, 'b': False}, {'a': False, 'b': True}, [], 0)), 'regression')
    def test_case_2(self):
        self.assertEqual(compare_versions(*({'a': False}, {'a': False}, ['a'], 1)), 'blocked')

class V10_TI10(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(compare_versions(*({'a': True, 'b': False}, {'a': False, 'b': True}, [], 0)), 'regression')
    def test_case_2(self):
        self.assertEqual(compare_versions(*({'a': False}, {'a': False}, ['a'], 1)), 'blocked')
    def test_case_3(self):
        self.assertEqual(compare_versions(*({}, {}, [], 0)), 'incomparable')
    def test_case_4(self):
        self.assertEqual(compare_versions(*({'a': True}, {'b': True}, ['a'], 1)), 'incomparable')
    def test_case_5(self):
        self.assertEqual(compare_versions(*({'a': True, 'b': True}, {'a': True, 'b': False}, ['a'], 1)), 'ready')
    def test_case_6(self):
        self.assertEqual(compare_versions(*({'a': True, 'b': True}, {'a': False, 'b': False}, ['b'], 0)), 'blocked')
    def test_case_7(self):
        self.assertEqual(compare_versions(*({'a': False, 'b': False}, {'b': True, 'a': False}, [], 0)), 'ready')
