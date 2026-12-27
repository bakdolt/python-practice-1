SOLUTION_FILE = 'solution.py'

import unittest
from solution import error_action

class Examples(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(error_action(*(409, True, 2)), 'refresh')
    def test_case_2(self):
        self.assertEqual(error_action(*(503, False, 3)), 'stop')

class V10_B06_4(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(error_action(*(409, True, 2)), 'refresh')
    def test_case_2(self):
        self.assertEqual(error_action(*(503, False, 3)), 'stop')
    def test_case_3(self):
        self.assertEqual(error_action(*(401, False, 0)), 'login')
    def test_case_4(self):
        self.assertEqual(error_action(*(403, True, 1)), 'denied')
    def test_case_5(self):
        self.assertEqual(error_action(*(404, False, 2)), 'missing')
    def test_case_6(self):
        self.assertEqual(error_action(*(429, True, 1)), 'wait')
    def test_case_7(self):
        self.assertEqual(error_action(*(429, True, 0)), 'stop')
    def test_case_8(self):
        self.assertEqual(error_action(*(429, False, 2)), 'stop')
    def test_case_9(self):
        self.assertEqual(error_action(*(500, True, 3)), 'retry')
    def test_case_10(self):
        self.assertEqual(error_action(*(502, True, 1)), 'retry')
    def test_case_11(self):
        self.assertEqual(error_action(*(503, True, 1)), 'retry')
    def test_case_12(self):
        self.assertEqual(error_action(*(504, True, 2)), 'retry')
    def test_case_13(self):
        self.assertEqual(error_action(*(504, True, 0)), 'stop')
    def test_case_14(self):
        self.assertEqual(error_action(*(501, True, 1)), 'stop')
    def test_case_15(self):
        self.assertEqual(error_action(*(400, True, 2)), 'stop')
