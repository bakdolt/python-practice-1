SOLUTION_FILE = 'solution.py'

import unittest
from solution import leaked_clients

class Examples(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(leaked_clients(*([5, 9, 5], [2, 9], [5, 3])), [5, 9])
    def test_case_2(self):
        self.assertEqual(leaked_clients(*([4, 4], [7, 7], [])), [])

class V10_T02(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(leaked_clients(*([5, 9, 5], [2, 9], [5, 3])), [5, 9])
    def test_case_2(self):
        self.assertEqual(leaked_clients(*([4, 4], [7, 7], [])), [])
    def test_case_3(self):
        self.assertEqual(leaked_clients(*([], [], [])), [])
    def test_case_4(self):
        self.assertEqual(leaked_clients(*([], [12, 0], [0, 12, 12])), [0, 12])
    def test_case_5(self):
        self.assertEqual(leaked_clients(*([7], [7], [7])), [7])
    def test_case_6(self):
        self.assertEqual(leaked_clients(*([8, 2, 3], [3, 5, 8], [5, 2])), [2, 3, 5, 8])
