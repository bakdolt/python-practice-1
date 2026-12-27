SOLUTION_FILE = 'solution.py'

import unittest
from solution import inspection_cost

class Examples(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(inspection_cost(*([(90, True), (70, False), (20, True), (10, False)], 70, 2, 15)), 17)
    def test_case_2(self):
        self.assertEqual(inspection_cost(*([(24, True), (49, True), (51, False)], 50, 3, 20)), 43)

class V10_B05_6(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(inspection_cost(*([(90, True), (70, False), (20, True), (10, False)], 70, 2, 15)), 17)
    def test_case_2(self):
        self.assertEqual(inspection_cost(*([(24, True), (49, True), (51, False)], 50, 3, 20)), 43)
    def test_case_3(self):
        self.assertEqual(inspection_cost(*([], 30, 2, 7)), 0)
    def test_case_4(self):
        self.assertEqual(inspection_cost(*([(40, True), (39, False)], 40, 4, 8)), 0)
    def test_case_5(self):
        self.assertEqual(inspection_cost(*([(80, False), (80, False)], 80, 7, 2)), 14)
    def test_case_6(self):
        self.assertEqual(inspection_cost(*([(5, True), (10, False)], 8, 0, 9)), 9)
    def test_case_7(self):
        self.assertEqual(inspection_cost(*([(0, True), (0, False)], 1, 8, 0)), 0)
