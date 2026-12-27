SOLUTION_FILE = 'solution.py'

import unittest
from solution import ready_actions

class Examples(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(ready_actions(*([('a', 'open'), ('a', 'approve'), ('a', 'approve')],)), ['a'])
    def test_case_2(self):
        self.assertEqual(ready_actions(*([('x', 'open'), ('x', 'approve'), ('x', 'done')],)), [])

class V10_J05(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(ready_actions(*([('a', 'open'), ('a', 'approve'), ('a', 'approve')],)), ['a'])
    def test_case_2(self):
        self.assertEqual(ready_actions(*([('x', 'open'), ('x', 'approve'), ('x', 'done')],)), [])
    def test_case_3(self):
        self.assertEqual(ready_actions(*([],)), [])
    def test_case_4(self):
        self.assertEqual(ready_actions(*([('a', 'approve'), ('a', 'open'), ('b', 'approve')],)), [])
    def test_case_5(self):
        self.assertEqual(ready_actions(*([('z', 'open'), ('a', 'open'), ('a', 'approve'), ('z', 'approve')],)), ['a', 'z'])
    def test_case_6(self):
        self.assertEqual(ready_actions(*([('a', 'open'), ('a', 'reject'), ('a', 'open'), ('a', 'approve')],)), [])
    def test_case_7(self):
        self.assertEqual(ready_actions(*([('a', 'open'), ('a', 'done'), ('a', 'approve'), ('a', 'reject')],)), ['a'])
    def test_case_8(self):
        self.assertEqual(ready_actions(*([('z', 'open'), ('z', 'approve'), ('z', 'done'), ('z', 'open'), ('z', 'approve')],)), [])
