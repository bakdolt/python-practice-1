SOLUTION_FILE = 'solution.py'

import unittest
from solution import latency_percentiles

class Examples(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(latency_percentiles(*([9, 1, None, 2, 4],)), [2, 9, 9])
    def test_case_2(self):
        self.assertEqual(latency_percentiles(*([40, -1, 0, 0],)), [0, 40, 40])

class V10_TI11(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(latency_percentiles(*([9, 1, None, 2, 4],)), [2, 9, 9])
    def test_case_2(self):
        self.assertEqual(latency_percentiles(*([40, -1, 0, 0],)), [0, 40, 40])
    def test_case_3(self):
        self.assertEqual(latency_percentiles(*([],)), [])
    def test_case_4(self):
        self.assertEqual(latency_percentiles(*([None, -3, -5],)), [])
    def test_case_5(self):
        self.assertEqual(latency_percentiles(*([7],)), [7, 7, 7])
    def test_case_6(self):
        self.assertEqual(latency_percentiles(*([20, 2, 5, 6, 9, 3, 10, 4, 18, 19, 13, 1, 8, 11, 12, 14, 17, 7, 16, 15],)), [10, 19, 20])
    def test_case_7(self):
        self.assertEqual(latency_percentiles(*([5, 5, 6, 7, 7],)), [6, 7, 7])
