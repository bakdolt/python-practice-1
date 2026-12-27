SOLUTION_FILE = 'solution.py'

import unittest
from solution import late_share

class Examples(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(late_share(*([('А', 7), ('Б', 20), ('А', 5), ('А', 0)], 'А')), 0.3333)
    def test_case_2(self):
        self.assertEqual(late_share(*([('Т2', 12)], 'Т7')), None)

class V10_B05_4(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(late_share(*([('А', 7), ('Б', 20), ('А', 5), ('А', 0)], 'А')), 0.3333)
    def test_case_2(self):
        self.assertEqual(late_share(*([('Т2', 12)], 'Т7')), None)
    def test_case_3(self):
        self.assertEqual(late_share(*([], 'М1')), None)
    def test_case_4(self):
        self.assertEqual(late_share(*([('К', 6), ('К', 6), ('К', -2)], 'К')), 0.6667)
    def test_case_5(self):
        self.assertEqual(late_share(*([('С', 0), ('С', 5), ('С', -5)], 'С')), 0.0)
    def test_case_6(self):
        self.assertEqual(late_share(*([('Э', 8), ('Э', 13)], 'Э')), 1.0)
    def test_case_7(self):
        self.assertEqual(late_share(*([('X', 0), ('x', 15), ('X', 10)], 'X')), 0.5)
