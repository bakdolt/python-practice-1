SOLUTION_FILE = 'solution.py'

import unittest
from solution import error_balance

class Examples(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(error_balance(*([(500, 2), (500, 1)], 9950)), 2)
    def test_case_2(self):
        self.assertEqual(error_balance(*([(100, 3)], 9900)), -2)

class V10_M08_1(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(error_balance(*([(500, 2), (500, 1)], 9950)), 2)
    def test_case_2(self):
        self.assertEqual(error_balance(*([(100, 3)], 9900)), -2)
    def test_case_3(self):
        self.assertEqual(error_balance(*([], 9999)), 0)
    def test_case_4(self):
        self.assertEqual(error_balance(*([(0, 0)], 0)), 0)
    def test_case_5(self):
        self.assertEqual(error_balance(*([(50, 0), (50, 0)], 9900)), 1)
    def test_case_6(self):
        self.assertEqual(error_balance(*([(99, 1)], 9900)), -1)
    def test_case_7(self):
        self.assertEqual(error_balance(*([(500, 1), (500, 9)], 10000)), -10)
    def test_case_8(self):
        self.assertEqual(error_balance(*([(4, 3)], 0)), 1)
