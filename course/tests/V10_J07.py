SOLUTION_FILE = 'solution.py'

import unittest
from solution import origin_latency

class Examples(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(origin_latency(*([(True, 80), (False, 50), (False, 20)],)), (2, 50))
    def test_case_2(self):
        self.assertEqual(origin_latency(*([(True, 8), (True, 10)],)), (0, None))

class V10_J07(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(origin_latency(*([(True, 80), (False, 50), (False, 20)],)), (2, 50))
    def test_case_2(self):
        self.assertEqual(origin_latency(*([(True, 8), (True, 10)],)), (0, None))
    def test_case_3(self):
        self.assertEqual(origin_latency(*([],)), (0, None))
    def test_case_4(self):
        self.assertEqual(origin_latency(*([(False, 0)],)), (1, 0))
    def test_case_5(self):
        self.assertEqual(origin_latency(*([(False, 7), (False, 7), (True, 99), (False, 3)],)), (3, 7))
    def test_case_6(self):
        self.assertEqual(origin_latency(*([(False, 99), (False, 1), (False, 2), (False, 3), (False, 4), (False, 5), (False, 6), (False, 7), (False, 8), (False, 9), (False, 10), (False, 11), (False, 12), (False, 13), (False, 14), (False, 15), (False, 16), (False, 17), (False, 18), (False, 19)],)), (20, 19))
