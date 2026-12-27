SOLUTION_FILE = 'solution.py'

import unittest
from solution import confirmed_operations

class Examples(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(confirmed_operations(*([('GET', 200, True), ('POST', 200, True), ('DELETE', 204, False)],)), [0, 2])
    def test_case_2(self):
        self.assertEqual(confirmed_operations(*([('GET', 200, False), ('POST', 201, True)],)), [1])

class V10_B06_1(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(confirmed_operations(*([('GET', 200, True), ('POST', 200, True), ('DELETE', 204, False)],)), [0, 2])
    def test_case_2(self):
        self.assertEqual(confirmed_operations(*([('GET', 200, False), ('POST', 201, True)],)), [1])
    def test_case_3(self):
        self.assertEqual(confirmed_operations(*([],)), [])
    def test_case_4(self):
        self.assertEqual(confirmed_operations(*([('POST', 201, False), ('GET', 201, True), ('DELETE', 200, True)],)), [])
    def test_case_5(self):
        self.assertEqual(confirmed_operations(*([('PUT', 200, True), ('DELETE', 204, True), ('GET', 404, True)],)), [1])
    def test_case_6(self):
        self.assertEqual(confirmed_operations(*([('GET', 200, True), ('GET', 200, True), ('POST', 201, True)],)), [0, 1, 2])
    def test_case_7(self):
        self.assertEqual(confirmed_operations(*([('POST', 500, True), ('GET', 204, True)],)), [])
