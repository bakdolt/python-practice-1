SOLUTION_FILE = 'solution.py'

import unittest
from solution import calibrate

class Examples(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(calibrate(*(2.0, 10.0, 0.25, 2)), (8.0, 4.0))
    def test_case_2(self):
        self.assertEqual(calibrate(*(4.0, 1.0, 0.75, 1)), (-0.5, 2.25))

class V10_B05_3(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(calibrate(*(2.0, 10.0, 0.25, 2)), (8.0, 4.0))
    def test_case_2(self):
        self.assertEqual(calibrate(*(4.0, 1.0, 0.75, 1)), (-0.5, 2.25))
    def test_case_3(self):
        self.assertEqual(calibrate(*(-3.0, 2.0, 0.1, 0)), (-3.0, 25.0))
    def test_case_4(self):
        self.assertEqual(calibrate(*(7.0, 7.0, 0.2, 4)), (7.0, 0.0))
    def test_case_5(self):
        self.assertEqual(calibrate(*(3.0, -2.0, 0.0, 2)), (3.0, 25.0))
    def test_case_6(self):
        self.assertEqual(calibrate(*(1.0, -1.0, 1.25, 2)), (3.5, 20.25))
    def test_case_7(self):
        self.assertEqual(calibrate(*(0.0, 1.0, 0.13, 5)), (0.7781, 0.0492))
    def test_case_8(self):
        self.assertEqual(calibrate(*(0.0, 1.0, 0.03, 4)), (0.2193, 0.6096))
    def test_case_9(self):
        self.assertEqual(calibrate(*(-2.5, 1.0, 0.5, 1)), (1.0, 0.0))
