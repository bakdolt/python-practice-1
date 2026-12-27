SOLUTION_FILE = 'solution.py'

import unittest
from solution import route_tickets

class Examples(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(route_tickets(*(['СРОК доставки', 'забыл пароль'], {'доставки': 'post', 'пароль': 'login'})), ['post', 'login'])
    def test_case_2(self):
        self.assertEqual(route_tickets(*(['счёт возврат', 'Вопрос'], {'счёт': 'billing', 'возврат': 'returns'})), ['manual', 'manual'])

class V10_T01(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(route_tickets(*(['СРОК доставки', 'забыл пароль'], {'доставки': 'post', 'пароль': 'login'})), ['post', 'login'])
    def test_case_2(self):
        self.assertEqual(route_tickets(*(['счёт возврат', 'Вопрос'], {'счёт': 'billing', 'возврат': 'returns'})), ['manual', 'manual'])
    def test_case_3(self):
        self.assertEqual(route_tickets(*([], {'оплата': 'pay'})), [])
    def test_case_4(self):
        self.assertEqual(route_tickets(*(['', 'оплата'], {})), ['manual', 'manual'])
    def test_case_5(self):
        self.assertEqual(route_tickets(*(['срок   СРОК', 'срок дата'], {'срок': 'time', 'дата': 'time'})), ['time', 'time'])
    def test_case_6(self):
        self.assertEqual(route_tickets(*(['заказ?', 'предзаказ', 'мой заказ'], {'заказ': 'sale'})), ['manual', 'manual', 'sale'])
