SOLUTION_FILE = 'solution.py'

import unittest
from solution import alert_events

class Examples(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(alert_events(*([120, 110, 150, 100, 80], 100, 2, 2)), [(2, 'open'), (5, 'close')])
    def test_case_2(self):
        self.assertEqual(alert_events(*([9, None, 9, 8], 8, 2, 1)), [])

class V10_M08_3(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(alert_events(*([120, 110, 150, 100, 80], 100, 2, 2)), [(2, 'open'), (5, 'close')])
    def test_case_2(self):
        self.assertEqual(alert_events(*([9, None, 9, 8], 8, 2, 1)), [])
    def test_case_3(self):
        self.assertEqual(alert_events(*([], 10, 1, 1)), [])
    def test_case_4(self):
        self.assertEqual(alert_events(*([11, 12, 12, 13], 10, 1, 2)), [(1, 'open')])
    def test_case_5(self):
        self.assertEqual(alert_events(*([20, 9, None, 8, 10, 30], 10, 1, 2)), [(1, 'open'), (5, 'close'), (6, 'open')])
    def test_case_6(self):
        self.assertEqual(alert_events(*([5, 5, 5], 5, 1, 1)), [])
    def test_case_7(self):
        self.assertEqual(alert_events(*([20, 15, 5, 12, 0, 5], 10, 2, 2)), [(2, 'open'), (6, 'close')])
