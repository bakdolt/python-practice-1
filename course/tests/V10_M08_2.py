SOLUTION_FILE = 'solution.py'

import unittest
from solution import provider_log

class Examples(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(provider_log(*([True, False, False, True, True], 2, 1)), ['ok', 'fail', 'fail', 'fallback', 'ok'])
    def test_case_2(self):
        self.assertEqual(provider_log(*([False, True, False, True], 1, 2)), ['fail', 'fallback', 'fallback', 'ok'])

class V10_M08_2(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(provider_log(*([True, False, False, True, True], 2, 1)), ['ok', 'fail', 'fail', 'fallback', 'ok'])
    def test_case_2(self):
        self.assertEqual(provider_log(*([False, True, False, True], 1, 2)), ['fail', 'fallback', 'fallback', 'ok'])
    def test_case_3(self):
        self.assertEqual(provider_log(*([], 1, 1)), [])
    def test_case_4(self):
        self.assertEqual(provider_log(*([False, True, False, True], 2, 1)), ['fail', 'ok', 'fail', 'ok'])
    def test_case_5(self):
        self.assertEqual(provider_log(*([False, False, True, False, False, True], 2, 1)), ['fail', 'fail', 'fallback', 'fail', 'fallback', 'ok'])
    def test_case_6(self):
        self.assertEqual(provider_log(*([False, False, False, True, False, True], 2, 1)), ['fail', 'fail', 'fallback', 'ok', 'fail', 'ok'])
    def test_case_7(self):
        self.assertEqual(provider_log(*([False, True], 1, 5)), ['fail', 'fallback'])
