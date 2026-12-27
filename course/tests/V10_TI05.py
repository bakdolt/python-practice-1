SOLUTION_FILE = 'solution.py'

import unittest
from solution import pool_batch

class Examples(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(pool_batch(*([[[2, 0], [4, 8], [99, 99]]], [[1, 1, 0]])), [[3, 4]])
    def test_case_2(self):
        self.assertEqual(pool_batch(*([[[3], [5]], [[8], [2]]], [[0, 1], [0, 0]])), [[5], None])

class V10_TI05(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(pool_batch(*([[[2, 0], [4, 8], [99, 99]]], [[1, 1, 0]])), [[3, 4]])
    def test_case_2(self):
        self.assertEqual(pool_batch(*([[[3], [5]], [[8], [2]]], [[0, 1], [0, 0]])), [[5], None])
    def test_case_3(self):
        self.assertEqual(pool_batch(*([], [])), [])
    def test_case_4(self):
        self.assertEqual(pool_batch(*([[[-2, 0, 7]]], [[1]])), [[-2, 0, 7]])
    def test_case_5(self):
        self.assertEqual(pool_batch(*([[[2], [0], [2]]], [[1, 1, 1]])), [[1.3333]])
    def test_case_6(self):
        self.assertEqual(pool_batch(*([[[0, 0], [2, -4]], [[1, 1], [9, 5]]], [[1, 1], [1, 0]])), [[1, -2], [1, 1]])
