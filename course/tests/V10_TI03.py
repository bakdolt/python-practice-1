SOLUTION_FILE = 'solution.py'

import unittest
from solution import fill_durations

class Examples(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(fill_durations(*([9, None, 2, 5], [100, None])), [[9, 5, 2, 5], [100, 5]])
    def test_case_2(self):
        self.assertEqual(fill_durations(*([3, 6], [None, 99])), [[3, 6], [4.5, 99]])

class V10_TI03(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(fill_durations(*([9, None, 2, 5], [100, None])), [[9, 5, 2, 5], [100, 5]])
    def test_case_2(self):
        self.assertEqual(fill_durations(*([3, 6], [None, 99])), [[3, 6], [4.5, 99]])
    def test_case_3(self):
        self.assertEqual(fill_durations(*([], [22])), None)
    def test_case_4(self):
        self.assertEqual(fill_durations(*([None, None], [0, None])), None)
    def test_case_5(self):
        self.assertEqual(fill_durations(*([None, 0, 0, 8], [])), [[0, 0, 0, 8], []])
    def test_case_6(self):
        self.assertEqual(fill_durations(*([12, 1, 9, 3, None], [None, 1, None])), [[12, 1, 9, 3, 6], [6, 1, 6]])
