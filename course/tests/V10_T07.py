SOLUTION_FILE = 'solution.py'

import unittest
from solution import valid_contract_date

class Examples(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(valid_contract_date(*('{"status":"ok","date":"2025-03-12"}',)), True)
    def test_case_2(self):
        self.assertEqual(valid_contract_date(*('{"status":"missing","date":"нет"}',)), False)

class V10_T07(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(valid_contract_date(*('{"status":"ok","date":"2025-03-12"}',)), True)
    def test_case_2(self):
        self.assertEqual(valid_contract_date(*('{"status":"missing","date":"нет"}',)), False)
    def test_case_3(self):
        self.assertEqual(valid_contract_date(*('{"date":null,"status":"missing"}',)), True)
    def test_case_4(self):
        self.assertEqual(valid_contract_date(*('{"status":"ok","date":20250101}',)), False)
    def test_case_5(self):
        self.assertEqual(valid_contract_date(*('{"status":"ok","date":"2025-3-12"}',)), False)
    def test_case_6(self):
        self.assertEqual(valid_contract_date(*('{"status":"missing"}',)), False)
    def test_case_7(self):
        self.assertEqual(valid_contract_date(*('{"status":"missing","date":null,"detail":"x"}',)), False)
    def test_case_8(self):
        self.assertEqual(valid_contract_date(*('{"status":"invalid_format","date":null}',)), False)
    def test_case_9(self):
        self.assertEqual(valid_contract_date(*('[]',)), False)
    def test_case_10(self):
        self.assertEqual(valid_contract_date(*('{',)), False)
    def test_case_11(self):
        self.assertEqual(valid_contract_date(*('{"status":"ok","date":"2025-99-99"}',)), True)
