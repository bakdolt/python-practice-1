SOLUTION_FILE = 'solution.py'

import unittest
from solution import nearest_articles

class Examples(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(nearest_articles(*([1, 0], [[5, 5], [1, 0], [0, 1]], 2)), [1, 0])
    def test_case_2(self):
        self.assertEqual(nearest_articles(*([1, 2], [[0, 0], [-1, -2], [1, 2]], 4)), [2, 1])

class V10_T05_SEARCH(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(nearest_articles(*([1, 0], [[5, 5], [1, 0], [0, 1]], 2)), [1, 0])
    def test_case_2(self):
        self.assertEqual(nearest_articles(*([1, 2], [[0, 0], [-1, -2], [1, 2]], 4)), [2, 1])
    def test_case_3(self):
        self.assertEqual(nearest_articles(*([0, 0], [[1, 1]], 1)), [])
    def test_case_4(self):
        self.assertEqual(nearest_articles(*([2], [], 1)), [])
    def test_case_5(self):
        self.assertEqual(nearest_articles(*([-1], [[1], [4], [-2], [-3]], 3)), [2, 3, 0])
    def test_case_6(self):
        self.assertEqual(nearest_articles(*([1, 0, -1], [[1, 1, 0], [0, 0, -2], [1, 0, -1]], 3)), [2, 1, 0])
    def test_case_7(self):
        self.assertEqual(nearest_articles(*([1], [[1]], 0)), [])
    def test_case_8(self):
        self.assertEqual(nearest_articles(*([1], [[1]], -1)), [])
