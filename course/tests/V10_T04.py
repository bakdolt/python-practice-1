SOLUTION_FILE = 'solution.py'

import unittest
from solution import train_step

class Examples(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(train_step(*(1, [[2, 6]], 0.1)), [2.6, 0.64])
    def test_case_2(self):
        self.assertEqual(train_step(*(0, [[1, 2], [3, 4]], 0.1)), [1.4, 0.2])

class V10_T04(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(train_step(*(1, [[2, 6]], 0.1)), [2.6, 0.64])
    def test_case_2(self):
        self.assertEqual(train_step(*(0, [[1, 2], [3, 4]], 0.1)), [1.4, 0.2])
    def test_case_3(self):
        self.assertEqual(train_step(*(2, [[1, 2], [4, 8]], 0.5)), [2, 0])
    def test_case_4(self):
        self.assertEqual(train_step(*(1, [[0, 5], [0, 1]], 0.3)), [1, 13])
    def test_case_5(self):
        self.assertEqual(train_step(*(-1, [[-2, 3], [1, 1]], 0)), [-1, 2.5])
    def test_case_6(self):
        self.assertEqual(train_step(*(0, [[1, 1], [1, 0], [1, 0]], 0.1)), [0.0667, 0.2933])
