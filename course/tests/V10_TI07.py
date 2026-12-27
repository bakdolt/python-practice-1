SOLUTION_FILE = 'solution.py'

import unittest
from solution import create_document

class Examples(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(create_document(*({'title': 'Инструкция', 'owner_id': 7}, 7, False)), [201, ['document', 'index_job']])
    def test_case_2(self):
        self.assertEqual(create_document(*({'title': 'Файл', 'owner_id': 7}, 7, True)), [500, []])

class V10_TI07(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(create_document(*({'title': 'Инструкция', 'owner_id': 7}, 7, False)), [201, ['document', 'index_job']])
    def test_case_2(self):
        self.assertEqual(create_document(*({'title': 'Файл', 'owner_id': 7}, 7, True)), [500, []])
    def test_case_3(self):
        self.assertEqual(create_document(*({'owner_id': 2}, 3, True)), [422, []])
    def test_case_4(self):
        self.assertEqual(create_document(*({'title': '  ', 'owner_id': 2}, 2, False)), [422, []])
    def test_case_5(self):
        self.assertEqual(create_document(*({'title': 'план', 'owner_id': 5}, 6, True)), [403, []])
    def test_case_6(self):
        self.assertEqual(create_document(*({'title': 'план', 'owner_id': True}, 1, False)), [422, []])
    def test_case_7(self):
        self.assertEqual(create_document(*({'title': 17, 'owner_id': 1}, 1, False)), [422, []])
    def test_case_8(self):
        self.assertEqual(create_document(*({'title': ' отчёт ', 'owner_id': 1, 'id': 8}, 1, False)), [201, ['document', 'index_job']])
    def test_case_9(self):
        self.assertEqual(create_document(*({'title': 'документ', 'owner_id': 0}, 1, False)), [422, []])
