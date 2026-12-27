SOLUTION_FILE = 'solution.py'

import unittest
from solution import alert_metrics

class Examples(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(alert_metrics(*([1, 0, 1, 0, 1], [1, 1, 0, 0, 0])), [0.5, 0.3333, 0.4])
    def test_case_2(self):
        self.assertEqual(alert_metrics(*([1, 1, 0], [1, 1, 1])), [0.6667, 1.0, 0.8])

class V10_T03(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(alert_metrics(*([1, 0, 1, 0, 1], [1, 1, 0, 0, 0])), [0.5, 0.3333, 0.4])
    def test_case_2(self):
        self.assertEqual(alert_metrics(*([1, 1, 0], [1, 1, 1])), [0.6667, 1.0, 0.8])
    def test_case_3(self):
        self.assertEqual(alert_metrics(*([], [])), [0, 0, 0])
    def test_case_4(self):
        self.assertEqual(alert_metrics(*([0, 0], [1, 0])), [0, 0, 0])
    def test_case_5(self):
        self.assertEqual(alert_metrics(*([1, 0], [0, 0])), [0, 0, 0])
    def test_case_6(self):
        self.assertEqual(alert_metrics(*([1, 0, 0], [1, 0, 0])), [1, 1, 1])
    def test_case_7(self):
        self.assertEqual(alert_metrics(*([1, 1, 1, 1, 0, 0], [1, 1, 0, 0, 1, 0])), [0.6667, 0.5, 0.5714])
