SOLUTION_FILE = 'solution.py'

import unittest
from solution import clean_holdout

class Examples(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(clean_holdout(*([('a', 'cat')], [('b', 'cat'), ('c', 'dog')])), ['c'])
    def test_case_2(self):
        self.assertEqual(clean_holdout(*([], [('q3', 'x'), ('q1', 'x'), ('q2', 'y')])), ['q3', 'q2'])

class V10_J04_1(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(clean_holdout(*([('a', 'cat')], [('b', 'cat'), ('c', 'dog')])), ['c'])
    def test_case_2(self):
        self.assertEqual(clean_holdout(*([], [('q3', 'x'), ('q1', 'x'), ('q2', 'y')])), ['q3', 'q2'])
    def test_case_3(self):
        self.assertEqual(clean_holdout(*([], [])), [])
    def test_case_4(self):
        self.assertEqual(clean_holdout(*([('q', 'r')], [('q', 'diff'), ('z', 'diff')])), ['z'])
    def test_case_5(self):
        self.assertEqual(clean_holdout(*([('a', 'x')], [('b', 'x'), ('b', 'z'), ('b', 'y'), ('c', 'y')])), ['b', 'c'])
    def test_case_6(self):
        self.assertEqual(clean_holdout(*([], [('b', 'a'), ('a', 'b'), ('b', 'a')])), ['b', 'a'])
    def test_case_7(self):
        self.assertEqual(clean_holdout(*([('x', 'a'), ('y', 'b')], [('x', 'b'), ('z', 'a')])), [])
