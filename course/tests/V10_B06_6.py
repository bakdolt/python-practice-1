SOLUTION_FILE = 'solution.py'

import unittest
from solution import first_key_conflict

class Examples(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(first_key_conflict(*([('A', 'k1'), ('B', 'k2'), ('A', 'k3')],)), 2)
    def test_case_2(self):
        self.assertEqual(first_key_conflict(*([('A', 'k1'), ('B', 'k2'), ('A', 'k1')],)), None)

class V10_B06_6(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(first_key_conflict(*([('A', 'k1'), ('B', 'k2'), ('A', 'k3')],)), 2)
    def test_case_2(self):
        self.assertEqual(first_key_conflict(*([('A', 'k1'), ('B', 'k2'), ('A', 'k1')],)), None)
    def test_case_3(self):
        self.assertEqual(first_key_conflict(*([],)), None)
    def test_case_4(self):
        self.assertEqual(first_key_conflict(*([('one', 'shared'), ('two', 'shared')],)), 1)
    def test_case_5(self):
        self.assertEqual(first_key_conflict(*([('a', '1'), ('a', '1'), ('a', '1')],)), None)
    def test_case_6(self):
        self.assertEqual(first_key_conflict(*([('X', 'k'), ('x', 'K')],)), None)
    def test_case_7(self):
        self.assertEqual(first_key_conflict(*([('A', 'x'), ('B', 'y'), ('B', 'y'), ('C', 'x')],)), 3)
    def test_case_8(self):
        self.assertEqual(first_key_conflict(*([('R', 't'), ('R', 'u'), ('S', 't')],)), 1)
    def test_case_9(self):
        self.assertEqual(first_key_conflict(*([('a', 'b'), ('b', 'a')],)), None)
