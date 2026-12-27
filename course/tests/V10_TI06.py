SOLUTION_FILE = 'solution.py'

import unittest
from solution import keep_turns

class Examples(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(keep_turns(*([7, 3, 5], 16, 5, 3)), [1, 2])
    def test_case_2(self):
        self.assertEqual(keep_turns(*([1, 9], 10, 2, 1)), [])

class V10_TI06(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(keep_turns(*([7, 3, 5], 16, 5, 3)), [1, 2])
    def test_case_2(self):
        self.assertEqual(keep_turns(*([1, 9], 10, 2, 1)), [])
    def test_case_3(self):
        self.assertEqual(keep_turns(*([], 9, 5, 5)), None)
    def test_case_4(self):
        self.assertEqual(keep_turns(*([], 5, 2, 3)), [])
    def test_case_5(self):
        self.assertEqual(keep_turns(*([4, 8, 2], 20, 3, 3)), [0, 1, 2])
    def test_case_6(self):
        self.assertEqual(keep_turns(*([5, 0, 0], 4, 2, 2)), [1, 2])
    def test_case_7(self):
        self.assertEqual(keep_turns(*([1, 20, 3], 12, 4, 2)), [2])
