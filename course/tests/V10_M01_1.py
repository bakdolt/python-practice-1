SOLUTION_FILE = 'solution.py'

import unittest
from solution import scenario_slo

class Examples(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(scenario_slo(*({'search': 50}, [('search', 50), ('search', 90)], 50)), {'search': True})
    def test_case_2(self):
        self.assertEqual(scenario_slo(*({'ask': 100, 'chat': 200}, [('ask', 110)], 95)), {'ask': False, 'chat': None})

class V10_M01_1(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(scenario_slo(*({'search': 50}, [('search', 50), ('search', 90)], 50)), {'search': True})
    def test_case_2(self):
        self.assertEqual(scenario_slo(*({'ask': 100, 'chat': 200}, [('ask', 110)], 95)), {'ask': False, 'chat': None})
    def test_case_3(self):
        self.assertEqual(scenario_slo(*({}, [('ask', 1)], 100)), {})
    def test_case_4(self):
        self.assertEqual(scenario_slo(*({'a': 5}, [('b', 5)], 0)), {'a': None})
    def test_case_5(self):
        self.assertEqual(scenario_slo(*({'a': 10}, [('a', 5), ('a', 8), ('a', 19)], 67)), {'a': False})
    def test_case_6(self):
        self.assertEqual(scenario_slo(*({'a': 10, 'b': 10}, [('a', 10), ('b', 11), ('b', 5)], 100)), {'a': True, 'b': False})
    def test_case_7(self):
        self.assertEqual(scenario_slo(*({'a': 1}, [('a', 10)], 0)), {'a': True})
