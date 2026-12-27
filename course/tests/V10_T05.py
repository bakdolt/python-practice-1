SOLUTION_FILE = 'solution.py'

import unittest
from solution import embed_tokens

class Examples(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(embed_tokens(*([1, 0, 1], [[4, 2], [3, 5]], [0, 0])), [[3, 5], [4, 2], [3, 5]])
    def test_case_2(self):
        self.assertEqual(embed_tokens(*([-1, 2, 0], [[8], [9]], [-9])), [[-9], [-9], [8]])

class V10_T05(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(embed_tokens(*([1, 0, 1], [[4, 2], [3, 5]], [0, 0])), [[3, 5], [4, 2], [3, 5]])
    def test_case_2(self):
        self.assertEqual(embed_tokens(*([-1, 2, 0], [[8], [9]], [-9])), [[-9], [-9], [8]])
    def test_case_3(self):
        self.assertEqual(embed_tokens(*([], [[2]], [1])), [])
    def test_case_4(self):
        self.assertEqual(embed_tokens(*([0, -2], [], [4, 7])), [[4, 7], [4, 7]])
    def test_case_5(self):
        self.assertEqual(embed_tokens(*([2, 1, 0], [[9], [-2], [7]], [0])), [[7], [-2], [9]])
    def test_case_6(self):
        self.assertEqual(embed_tokens(*([0, 1], [[-1, 0, 3]], [1, 1, 1])), [[-1, 0, 3], [1, 1, 1]])
