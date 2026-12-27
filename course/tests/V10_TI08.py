SOLUTION_FILE = 'solution.py'

import unittest
from solution import grounded_fact

class Examples(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(grounded_fact(*([{'source_id': 'doc1', 'value': ' 14 дней '}, {'source_id': 'doc2', 'value': '14 дней'}],)), ['14 дней', ['doc1', 'doc2']])
    def test_case_2(self):
        self.assertEqual(grounded_fact(*([{'source_id': 'B', 'value': '5'}, {'source_id': 'A', 'value': '7'}],)), ['conflict', []])

class V10_TI08(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(grounded_fact(*([{'source_id': 'doc1', 'value': ' 14 дней '}, {'source_id': 'doc2', 'value': '14 дней'}],)), ['14 дней', ['doc1', 'doc2']])
    def test_case_2(self):
        self.assertEqual(grounded_fact(*([{'source_id': 'B', 'value': '5'}, {'source_id': 'A', 'value': '7'}],)), ['conflict', []])
    def test_case_3(self):
        self.assertEqual(grounded_fact(*([],)), ['missing', []])
    def test_case_4(self):
        self.assertEqual(grounded_fact(*([{'source_id': 'a', 'value': None}, {'source_id': 'b', 'value': '  '}],)), ['missing', []])
    def test_case_5(self):
        self.assertEqual(grounded_fact(*([{'source_id': 'a', 'value': 'Нет'}, {'source_id': 'a', 'value': 'нет'}],)), ['conflict', []])
    def test_case_6(self):
        self.assertEqual(grounded_fact(*([{'source_id': 'b', 'value': '0'}, {'source_id': 'b', 'value': '0'}, {'source_id': 'a', 'value': '0'}],)), ['0', ['b', 'a']])
