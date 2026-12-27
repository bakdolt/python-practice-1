SOLUTION_FILE = 'solution.py'

import unittest
from solution import fuse_results

class Examples(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(fuse_results(*(['a', 'b', 'c'], ['b', 'd'], 2)), ['b', 'a'])
    def test_case_2(self):
        self.assertEqual(fuse_results(*(['z', 'a'], ['a', 'z'], 5)), ['a', 'z'])

class V10_J03(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(fuse_results(*(['a', 'b', 'c'], ['b', 'd'], 2)), ['b', 'a'])
    def test_case_2(self):
        self.assertEqual(fuse_results(*(['z', 'a'], ['a', 'z'], 5)), ['a', 'z'])
    def test_case_3(self):
        self.assertEqual(fuse_results(*([], [], 3)), [])
    def test_case_4(self):
        self.assertEqual(fuse_results(*(['x'], ['x'], 0)), [])
    def test_case_5(self):
        self.assertEqual(fuse_results(*([], ['d', 'c', 'b'], 2)), ['d', 'c'])
    def test_case_6(self):
        self.assertEqual(fuse_results(*(['c', 'a', 'b'], ['b', 'c', 'z', 'a'], 3)), ['c', 'b', 'a'])
    def test_case_7(self):
        self.assertEqual(fuse_results(*(['x', 'y'], ['b', 'a'], 3)), ['b', 'x', 'a'])
