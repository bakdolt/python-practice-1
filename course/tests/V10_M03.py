SOLUTION_FILE = 'solution.py'

import unittest
from solution import audit_rubric

class Examples(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(audit_rubric(*([(False, False, False, True), (False, False, True, False)],)), ([], [1], [2]))
    def test_case_2(self):
        self.assertEqual(audit_rubric(*([(True, False, True, False), (True, True, False, True)],)), ([1], [], []))

class V10_M03(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(audit_rubric(*([(False, False, False, True), (False, False, True, False)],)), ([], [1], [2]))
    def test_case_2(self):
        self.assertEqual(audit_rubric(*([(True, False, True, False), (True, True, False, True)],)), ([1], [], []))
    def test_case_3(self):
        self.assertEqual(audit_rubric(*([],)), ([], [], []))
    def test_case_4(self):
        self.assertEqual(audit_rubric(*([(False, False, True, True), (False, False, False, False)],)), ([], [], []))
    def test_case_5(self):
        self.assertEqual(audit_rubric(*([(False, True, False, True), (True, False, False, True)],)), ([1, 2], [], []))
    def test_case_6(self):
        self.assertEqual(audit_rubric(*([(True, True, True, False), (False, False, True, False), (False, False, False, True)],)), ([], [3], [2]))
    def test_case_7(self):
        self.assertEqual(audit_rubric(*([(False, False, False, True), (True, True, True, True), (False, False, False, True)],)), ([], [1, 3], []))
