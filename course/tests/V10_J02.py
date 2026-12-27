SOLUTION_FILE = 'solution.py'

import unittest
from solution import delivery_statuses

class Examples(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(delivery_statuses(*([('a', '1', 'x'), ('a', '1', 'x')],)), ['new', 'repeat'])
    def test_case_2(self):
        self.assertEqual(delivery_statuses(*([('a', '2', 'x'), ('a', '2', 'y'), ('b', '2', 'y')],)), ['new', 'conflict', 'new'])

class V10_J02(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(delivery_statuses(*([('a', '1', 'x'), ('a', '1', 'x')],)), ['new', 'repeat'])
    def test_case_2(self):
        self.assertEqual(delivery_statuses(*([('a', '2', 'x'), ('a', '2', 'y'), ('b', '2', 'y')],)), ['new', 'conflict', 'new'])
    def test_case_3(self):
        self.assertEqual(delivery_statuses(*([],)), [])
    def test_case_4(self):
        self.assertEqual(delivery_statuses(*([('a', 'k', 'f'), ('a', 'm', 'f')],)), ['new', 'new'])
    def test_case_5(self):
        self.assertEqual(delivery_statuses(*([('a', '1', 'x'), ('a', '1', 'y'), ('a', '1', 'x')],)), ['new', 'conflict', 'repeat'])
    def test_case_6(self):
        self.assertEqual(delivery_statuses(*([('a', 'z', 'x'), ('b', 'z', 'x'), ('a', 'z', 'X')],)), ['new', 'new', 'conflict'])
    def test_case_7(self):
        self.assertEqual(delivery_statuses(*([('ab', 'c', 'a'), ('a', 'bc', 'b'), ('ab', 'c', 'a')],)), ['new', 'new', 'repeat'])
