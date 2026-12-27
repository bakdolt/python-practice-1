SOLUTION_FILE = 'solution.py'

import unittest
from solution import first_violation

class Examples(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(first_violation(*([(4, 9, None), (6, 9, 'docs')], 9, 10, ['docs'])), (2, ['cpu']))
    def test_case_2(self):
        self.assertEqual(first_violation(*([(3, 12, 'files')], 5, 10, [])), (1, ['memory', 'network']))

class V10_M07(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(first_violation(*([(4, 9, None), (6, 9, 'docs')], 9, 10, ['docs'])), (2, ['cpu']))
    def test_case_2(self):
        self.assertEqual(first_violation(*([(3, 12, 'files')], 5, 10, [])), (1, ['memory', 'network']))
    def test_case_3(self):
        self.assertEqual(first_violation(*([], 0, 0, [])), None)
    def test_case_4(self):
        self.assertEqual(first_violation(*([(2, 5, 'a'), (3, 5, None)], 5, 5, ['a'])), None)
    def test_case_5(self):
        self.assertEqual(first_violation(*([(1, 1, 'A')], 0, 0, ['a'])), (1, ['cpu', 'memory', 'network']))
    def test_case_6(self):
        self.assertEqual(first_violation(*([(1, 2, None), (1, 3, 'd')], 10, 1, [])), (1, ['memory']))
    def test_case_7(self):
        self.assertEqual(first_violation(*([(0, 0, None), (0, 0, 'docs')], 0, 0, ['docs-v2'])), (2, ['network']))
