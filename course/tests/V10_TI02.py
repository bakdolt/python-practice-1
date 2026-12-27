SOLUTION_FILE = 'solution.py'

import unittest
from solution import choose_threshold

class Examples(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(choose_threshold(*([[90, 1], [80, 0], [70, 1]], [90, 80, 70], 3)), 70)
    def test_case_2(self):
        self.assertEqual(choose_threshold(*([[90, 1], [80, 0], [70, 1]], [70, 80, 90], 2)), 90)

class V10_TI02(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(choose_threshold(*([[90, 1], [80, 0], [70, 1]], [90, 80, 70], 3)), 70)
    def test_case_2(self):
        self.assertEqual(choose_threshold(*([[90, 1], [80, 0], [70, 1]], [70, 80, 90], 2)), 90)
    def test_case_3(self):
        self.assertEqual(choose_threshold(*([[50, 1], [50, 0]], [50, 40], 1)), None)
    def test_case_4(self):
        self.assertEqual(choose_threshold(*([], [10, 70, 50], 0)), 70)
    def test_case_5(self):
        self.assertEqual(choose_threshold(*([[0, 0]], [], 2)), None)
    def test_case_6(self):
        self.assertEqual(choose_threshold(*([[40, 1], [60, 1]], [60, 41, 40], 1)), 60)
    def test_case_7(self):
        self.assertEqual(choose_threshold(*([[5, 1]], [6, 5], 0)), 6)
