SOLUTION_FILE = 'solution.py'

import unittest
from solution import judge_errors

class Examples(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(judge_errors(*([('ru', False, True), ('ru', True, False)],)), {'ru': (1, 1)})
    def test_case_2(self):
        self.assertEqual(judge_errors(*([('en', True, True), ('ru', True, False)],)), {'en': (0, 0), 'ru': (0, 1)})

class V10_J04_2(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(judge_errors(*([('ru', False, True), ('ru', True, False)],)), {'ru': (1, 1)})
    def test_case_2(self):
        self.assertEqual(judge_errors(*([('en', True, True), ('ru', True, False)],)), {'en': (0, 0), 'ru': (0, 1)})
    def test_case_3(self):
        self.assertEqual(judge_errors(*([],)), {})
    def test_case_4(self):
        self.assertEqual(judge_errors(*([('a', False, False)],)), {'a': (0, 0)})
    def test_case_5(self):
        self.assertEqual(judge_errors(*([('a', False, True), ('a', False, True)],)), {'a': (2, 0)})
    def test_case_6(self):
        self.assertEqual(judge_errors(*([('a', True, False), ('b', False, True), ('a', True, False)],)), {'a': (0, 2), 'b': (1, 0)})
