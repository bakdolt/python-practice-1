SOLUTION_FILE = 'solution.py'

import unittest
from solution import batch_waits

class Examples(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(batch_waits(*([0, 2, 9], 2, 5)), [2, 0, 5])
    def test_case_2(self):
        self.assertEqual(batch_waits(*([3, 5, 7], 4, 4)), [4, 2, 0])

class V10_M05(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(batch_waits(*([0, 2, 9], 2, 5)), [2, 0, 5])
    def test_case_2(self):
        self.assertEqual(batch_waits(*([3, 5, 7], 4, 4)), [4, 2, 0])
    def test_case_3(self):
        self.assertEqual(batch_waits(*([], 8, 20)), [])
    def test_case_4(self):
        self.assertEqual(batch_waits(*([0, 0, 1], 1, 9)), [0, 0, 0])
    def test_case_5(self):
        self.assertEqual(batch_waits(*([1, 1, 2, 3], 3, 0)), [0, 0, 0, 0])
    def test_case_6(self):
        self.assertEqual(batch_waits(*([2, 5, 6, 9, 10], 2, 3)), [3, 0, 3, 0, 3])
    def test_case_7(self):
        self.assertEqual(batch_waits(*([0, 3, 6, 7, 8], 3, 4)), [4, 1, 2, 1, 0])
    def test_case_8(self):
        self.assertEqual(batch_waits(*([1, 1, 1, 1, 2], 3, 2)), [0, 0, 0, 2, 1])
