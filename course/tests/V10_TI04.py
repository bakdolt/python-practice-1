SOLUTION_FILE = 'solution.py'

import unittest
from solution import decode_reply

class Examples(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(decode_reply(*([[3, 1, 0], [0, 4, 2], [0, 0, 7]], ['За', 'каз', '<end>'], 2)), 'Заказ')
    def test_case_2(self):
        self.assertEqual(decode_reply(*([[1, 2], [3, 0]], ['да', 'стоп'], 1)), '')

class V10_TI04(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(decode_reply(*([[3, 1, 0], [0, 4, 2], [0, 0, 7]], ['За', 'каз', '<end>'], 2)), 'Заказ')
    def test_case_2(self):
        self.assertEqual(decode_reply(*([[1, 2], [3, 0]], ['да', 'стоп'], 1)), '')
    def test_case_3(self):
        self.assertEqual(decode_reply(*([], ['а', 'б'], 0)), '')
    def test_case_4(self):
        self.assertEqual(decode_reply(*([[-2, -2, -8], [-9, 0, -1]], ['Добрый', ' день', '!'], 2)), 'Добрый день')
    def test_case_5(self):
        self.assertEqual(decode_reply(*([[1, 2, 0], [4, 3, 0], [0, 1, 5]], ['#', 'А', 'Б'], 0)), 'А')
    def test_case_6(self):
        self.assertEqual(decode_reply(*([[1, 0], [1, 1]], ['x', 'y'], 1)), 'xx')
