SOLUTION_FILE = 'solution.py'

import unittest
from solution import trace_agent

class Examples(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(trace_agent(*(['find(1)', 'find(1)', 'done'], 4)), [1, 'repeat'])
    def test_case_2(self):
        self.assertEqual(trace_agent(*(['find(1)', 'find(2)', 'done'], 2)), [2, 'done'])

class V10_TI09(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(trace_agent(*(['find(1)', 'find(1)', 'done'], 4)), [1, 'repeat'])
    def test_case_2(self):
        self.assertEqual(trace_agent(*(['find(1)', 'find(2)', 'done'], 2)), [2, 'done'])
    def test_case_3(self):
        self.assertEqual(trace_agent(*(['a', 'b', 'a'], 3)), [3, 'waiting'])
    def test_case_4(self):
        self.assertEqual(trace_agent(*(['a', 'a'], 1)), [1, 'limit'])
    def test_case_5(self):
        self.assertEqual(trace_agent(*(['done', 'a'], 0)), [0, 'done'])
    def test_case_6(self):
        self.assertEqual(trace_agent(*([], 0)), [0, 'waiting'])
    def test_case_7(self):
        self.assertEqual(trace_agent(*(['read'], 0)), [0, 'limit'])
    def test_case_8(self):
        self.assertEqual(trace_agent(*(['a', 'b', 'c'], 2)), [2, 'limit'])
