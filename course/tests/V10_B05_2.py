SOLUTION_FILE = 'solution.py'

import unittest
from solution import query_similarity

class Examples(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(query_similarity(*([2, 1], [1, 2])), 0.8)
    def test_case_2(self):
        self.assertEqual(query_similarity(*([0, 0], [1, 2])), None)

class V10_B05_2(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(query_similarity(*([2, 1], [1, 2])), 0.8)
    def test_case_2(self):
        self.assertEqual(query_similarity(*([0, 0], [1, 2])), None)
    def test_case_3(self):
        self.assertEqual(query_similarity(*([4, -2, 1], [8, -4, 2])), 1.0)
    def test_case_4(self):
        self.assertEqual(query_similarity(*([1, 4], [-4, 1])), 0.0)
    def test_case_5(self):
        self.assertEqual(query_similarity(*([1, -2], [0, 3])), -0.8944)
    def test_case_6(self):
        self.assertEqual(query_similarity(*([-2], [7])), -1.0)
    def test_case_7(self):
        self.assertEqual(query_similarity(*([3, 2], [3])), None)
    def test_case_8(self):
        self.assertEqual(query_similarity(*([7], [0])), None)
    def test_case_9(self):
        self.assertEqual(query_similarity(*([], [])), None)
