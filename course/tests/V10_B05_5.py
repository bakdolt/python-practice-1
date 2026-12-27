SOLUTION_FILE = 'solution.py'

import unittest
from solution import packing_time

class Examples(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(packing_time(*([4, 9, 15], [50, 35, 15])), 7.4)
    def test_case_2(self):
        self.assertEqual(packing_time(*([2, 10], [50, 30])), None)

class V10_B05_5(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(packing_time(*([4, 9, 15], [50, 35, 15])), 7.4)
    def test_case_2(self):
        self.assertEqual(packing_time(*([2, 10], [50, 30])), None)
    def test_case_3(self):
        self.assertEqual(packing_time(*([6], [100])), 6.0)
    def test_case_4(self):
        self.assertEqual(packing_time(*([0, 7, 70], [67, 33, 0])), 2.31)
    def test_case_5(self):
        self.assertEqual(packing_time(*([3, 3, 8], [10, 25, 65])), 6.25)
    def test_case_6(self):
        self.assertEqual(packing_time(*([2, 14], [105, -5])), None)
    def test_case_7(self):
        self.assertEqual(packing_time(*([8, -1], [90, 10])), None)
    def test_case_8(self):
        self.assertEqual(packing_time(*([2, 7], [100])), None)
    def test_case_9(self):
        self.assertEqual(packing_time(*([], [])), None)
    def test_case_10(self):
        self.assertEqual(packing_time(*([4, 12], [80, 40])), None)
