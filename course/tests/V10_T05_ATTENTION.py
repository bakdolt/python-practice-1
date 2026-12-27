SOLUTION_FILE = 'solution.py'

import unittest
from solution import attend

class Examples(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(attend(*([[2, 0], [0, 2], [9, 9]], [7, 3, 90], 1)), [1.4, 0.6])
    def test_case_2(self):
        self.assertEqual(attend(*([[1], [2]], [1, 2], 1)), [1.6667])

class V10_T05_ATTENTION(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(attend(*([[2, 0], [0, 2], [9, 9]], [7, 3, 90], 1)), [1.4, 0.6])
    def test_case_2(self):
        self.assertEqual(attend(*([[1], [2]], [1, 2], 1)), [1.6667])
    def test_case_3(self):
        self.assertEqual(attend(*([[1, 2], [4, 5]], [0, 7], 0)), [0, 0])
    def test_case_4(self):
        self.assertEqual(attend(*([[3], [-3]], [1, 2], 0)), [3])
    def test_case_5(self):
        self.assertEqual(attend(*([[2, 4, -1], [1, 3, 2]], [0, 2], 1)), [1, 3, 2])
    def test_case_6(self):
        self.assertEqual(attend(*([[1], [2], [-3]], [1, 1, 1], 2)), [0])
