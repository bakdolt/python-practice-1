SOLUTION_FILE = 'solution.py'

import unittest
from solution import canary_decision

class Examples(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(canary_decision(*([(True, True, 100, 1), (True, True, 20, 0)], 2, 1)), 'expand')
    def test_case_2(self):
        self.assertEqual(canary_decision(*([(True, True, 100, 2)], 2, 1)), 'rollback')

class V10_M06(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(canary_decision(*([(True, True, 100, 1), (True, True, 20, 0)], 2, 1)), 'expand')
    def test_case_2(self):
        self.assertEqual(canary_decision(*([(True, True, 100, 2)], 2, 1)), 'rollback')
    def test_case_3(self):
        self.assertEqual(canary_decision(*([], 1, 0)), 'wait')
    def test_case_4(self):
        self.assertEqual(canary_decision(*([(True, True, 10, 0), (True, False, 0, 0), (True, True, 10, 0)], 2, 0)), 'wait')
    def test_case_5(self):
        self.assertEqual(canary_decision(*([(True, True, 0, 0)], 1, 0)), 'wait')
    def test_case_6(self):
        self.assertEqual(canary_decision(*([(False, False, 0, 0)], 2, 100)), 'rollback')
    def test_case_7(self):
        self.assertEqual(canary_decision(*([(True, True, 10, 0), (False, False, 0, 0)], 1, 0)), 'expand')
    def test_case_8(self):
        self.assertEqual(canary_decision(*([(True, True, 3, 1)], 1, 33)), 'rollback')
