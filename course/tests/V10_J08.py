SOLUTION_FILE = 'solution.py'

import unittest
from solution import pick_model

class Examples(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(pick_model(*([('base', 450, [95, 74]), ('lora', 520, [85, 82])], 600, 70)), 'lora')
    def test_case_2(self):
        self.assertEqual(pick_model(*([('q4', 300, [90, 60]), ('q8', 520, [91, 87])], 500, 70)), None)

class V10_J08(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(pick_model(*([('base', 450, [95, 74]), ('lora', 520, [85, 82])], 600, 70)), 'lora')
    def test_case_2(self):
        self.assertEqual(pick_model(*([('q4', 300, [90, 60]), ('q8', 520, [91, 87])], 500, 70)), None)
    def test_case_3(self):
        self.assertEqual(pick_model(*([], 500, 80)), None)
    def test_case_4(self):
        self.assertEqual(pick_model(*([('a', 100, []), ('b', 500, [80])], 500, 80)), 'b')
    def test_case_5(self):
        self.assertEqual(pick_model(*([('z', 10, [90]), ('a', 20, [90])], 20, 0)), 'z')
    def test_case_6(self):
        self.assertEqual(pick_model(*([('b', 10, [95, 70]), ('a', 10, [70, 71])], 10, 70)), 'a')
    def test_case_7(self):
        self.assertEqual(pick_model(*([('a', 64, []), ('b', 32, [])], 64, 0)), None)
