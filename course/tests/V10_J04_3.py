SOLUTION_FILE = 'solution.py'

import unittest
from solution import blocked_groups

class Examples(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(blocked_groups(*({'ru': 80, 'en': 70}, {'ru': 74, 'en': 91}, {'ru': 70}, 5)), ['ru'])
    def test_case_2(self):
        self.assertEqual(blocked_groups(*({'a': 80}, {'a': 77}, {'a': 77}, 3)), [])

class V10_J04_3(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(blocked_groups(*({'ru': 80, 'en': 70}, {'ru': 74, 'en': 91}, {'ru': 70}, 5)), ['ru'])
    def test_case_2(self):
        self.assertEqual(blocked_groups(*({'a': 80}, {'a': 77}, {'a': 77}, 3)), [])
    def test_case_3(self):
        self.assertEqual(blocked_groups(*({}, {}, {}, 0)), [])
    def test_case_4(self):
        self.assertEqual(blocked_groups(*({'z': 98}, {'a': 98}, {'z': 70, 'a': 70}, 5)), ['a', 'z'])
    def test_case_5(self):
        self.assertEqual(blocked_groups(*({'b': 60}, {'b': 67}, {'b': 68}, 0)), ['b'])
    def test_case_6(self):
        self.assertEqual(blocked_groups(*({'x': 90, 'y': 100}, {'x': 90, 'y': 0}, {'x': 90}, 0)), [])
    def test_case_7(self):
        self.assertEqual(blocked_groups(*({'x': 90}, {'x': 60}, {'x': 65}, 1)), ['x'])
