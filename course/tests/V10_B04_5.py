SOLUTION_FILE = 'solution.py'

import unittest
from solution import move_stock

class Examples(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(move_stock(*([8, 0, 3], [(0, 1, 5), (1, 2, 4)])), [3, 1, 7])
    def test_case_2(self):
        self.assertEqual(move_stock(*([4, 1], [(0, 1, 3), (0, 1, 2)])), [4, 1])

class V10_B04_5(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(move_stock(*([8, 0, 3], [(0, 1, 5), (1, 2, 4)])), [3, 1, 7])
    def test_case_2(self):
        self.assertEqual(move_stock(*([4, 1], [(0, 1, 3), (0, 1, 2)])), [4, 1])
    def test_case_3(self):
        self.assertEqual(move_stock(*([5, 0], [(0, 1, 5)])), [0, 5])
    def test_case_4(self):
        self.assertEqual(move_stock(*([7, 2], [(1, 0, 1), (0, 2, 3)])), [7, 2])
    def test_case_5(self):
        self.assertEqual(move_stock(*([6, 2], [(0, 1, 2), (-1, 0, 1)])), [6, 2])
    def test_case_6(self):
        self.assertEqual(move_stock(*([6, 2], [(0, 1, 2), (1, -1, 1)])), [6, 2])
    def test_case_7(self):
        self.assertEqual(move_stock(*([5, 2], [(0, 1, 1), (1, 1, 2)])), [5, 2])
    def test_case_8(self):
        self.assertEqual(move_stock(*([5, 2], [(0, 1, 1), (1, 0, 0)])), [5, 2])
    def test_case_9(self):
        self.assertEqual(move_stock(*([3, 1], [(1, 0, 1), (0, 1, -2)])), [3, 1])
    def test_case_10(self):
        self.assertEqual(move_stock(*([9], [])), [9])
    def test_case_11(self):
        self.assertEqual(move_stock(*([], [])), [])
