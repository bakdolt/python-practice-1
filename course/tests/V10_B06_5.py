SOLUTION_FILE = 'solution.py'

import unittest
from solution import retry_pauses

class Examples(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(retry_pauses(*([0, 5, 0], [1, 0, 2], 20)), [2, 5, 6])
    def test_case_2(self):
        self.assertEqual(retry_pauses(*([0, 0, 0], [0, 0, 0], 7)), [1, 2])

class V10_B06_5(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(retry_pauses(*([0, 5, 0], [1, 0, 2], 20)), [2, 5, 6])
    def test_case_2(self):
        self.assertEqual(retry_pauses(*([0, 0, 0], [0, 0, 0], 7)), [1, 2])
    def test_case_3(self):
        self.assertEqual(retry_pauses(*([], [], 10)), [])
    def test_case_4(self):
        self.assertEqual(retry_pauses(*([0], [0], 0)), [])
    def test_case_5(self):
        self.assertEqual(retry_pauses(*([9, 0], [0, 0], 15)), [9, 2])
    def test_case_6(self):
        self.assertEqual(retry_pauses(*([0, 0, 0, 0, 0], [0, 0, 5, 3, 0], 30)), [1, 2, 8, 8, 8])
    def test_case_7(self):
        self.assertEqual(retry_pauses(*([1, 8, 0], [0, 1, 0], 8)), [1])
    def test_case_8(self):
        self.assertEqual(retry_pauses(*([2, 2], [4, 1], 9)), [5, 3])
    def test_case_9(self):
        self.assertEqual(retry_pauses(*([0], [9], 8)), [])
