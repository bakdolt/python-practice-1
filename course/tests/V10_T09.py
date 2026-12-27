SOLUTION_FILE = 'solution.py'

import unittest
from solution import check_call

class Examples(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(check_call(*('read_ticket', {'id': 13}, False)), 'ready')
    def test_case_2(self):
        self.assertEqual(check_call(*('close_ticket', {'id': 4}, False)), 'approval')

class V10_T09(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(check_call(*('read_ticket', {'id': 13}, False)), 'ready')
    def test_case_2(self):
        self.assertEqual(check_call(*('close_ticket', {'id': 4}, False)), 'approval')
    def test_case_3(self):
        self.assertEqual(check_call(*('close_ticket', {'id': 7}, True)), 'ready')
    def test_case_4(self):
        self.assertEqual(check_call(*('read_ticket', {'id': True}, True)), 'invalid')
    def test_case_5(self):
        self.assertEqual(check_call(*('close_ticket', {'id': '7'}, False)), 'invalid')
    def test_case_6(self):
        self.assertEqual(check_call(*('read_ticket', {'id': 0}, False)), 'invalid')
    def test_case_7(self):
        self.assertEqual(check_call(*('read_ticket', {'id': 9, 'role': 'admin'}, True)), 'invalid')
    def test_case_8(self):
        self.assertEqual(check_call(*('close_ticket', {}, True)), 'invalid')
    def test_case_9(self):
        self.assertEqual(check_call(*('other', {}, True)), 'unknown')
