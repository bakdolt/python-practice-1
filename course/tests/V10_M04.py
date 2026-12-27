SOLUTION_FILE = 'solution.py'

import unittest
from solution import compensation_plan

class Examples(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(compensation_plan(*([('seat', 'done'), ('room', 'done')],)), ['room', 'seat'])
    def test_case_2(self):
        self.assertEqual(compensation_plan(*([('a', 'done'), ('b', 'done'), ('b', 'undone')],)), ['a'])

class V10_M04(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(compensation_plan(*([('seat', 'done'), ('room', 'done')],)), ['room', 'seat'])
    def test_case_2(self):
        self.assertEqual(compensation_plan(*([('a', 'done'), ('b', 'done'), ('b', 'undone')],)), ['a'])
    def test_case_3(self):
        self.assertEqual(compensation_plan(*([],)), [])
    def test_case_4(self):
        self.assertEqual(compensation_plan(*([('a', 'undone'), ('a', 'done')],)), ['a'])
    def test_case_5(self):
        self.assertEqual(compensation_plan(*([('x', 'done'), ('x', 'undone'), ('x', 'done')],)), [])
    def test_case_6(self):
        self.assertEqual(compensation_plan(*([('b', 'done'), ('a', 'done'), ('b', 'done'), ('z', 'done')],)), ['z', 'a', 'b'])
    def test_case_7(self):
        self.assertEqual(compensation_plan(*([('b', 'done'), ('c', 'done'), ('b', 'undone'), ('b', 'undone')],)), ['c'])
