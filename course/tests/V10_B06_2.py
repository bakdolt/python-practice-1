SOLUTION_FILE = 'solution.py'

import unittest
from solution import seats_status

class Examples(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(seats_status(*('application/json', '{"free":0,"floor":2}')), 'ok')
    def test_case_2(self):
        self.assertEqual(seats_status(*('application/json', '{"free":"4"}')), 'schema')

class V10_B06_2(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(seats_status(*('application/json', '{"free":0,"floor":2}')), 'ok')
    def test_case_2(self):
        self.assertEqual(seats_status(*('application/json', '{"free":"4"}')), 'schema')
    def test_case_3(self):
        self.assertEqual(seats_status(*('text/html', '<p>Нет мест</p>')), 'format')
    def test_case_4(self):
        self.assertEqual(seats_status(*('', '{"free":3}')), 'format')
    def test_case_5(self):
        self.assertEqual(seats_status(*('application/json', '{"free":')), 'syntax')
    def test_case_6(self):
        self.assertEqual(seats_status(*('application/json', '{"free":true}')), 'schema')
    def test_case_7(self):
        self.assertEqual(seats_status(*('application/json', '{"free":-1}')), 'schema')
    def test_case_8(self):
        self.assertEqual(seats_status(*('application/json', '{"free":2.0}')), 'schema')
    def test_case_9(self):
        self.assertEqual(seats_status(*('application/json', '{"free":null}')), 'schema')
    def test_case_10(self):
        self.assertEqual(seats_status(*('application/json', '{}')), 'schema')
    def test_case_11(self):
        self.assertEqual(seats_status(*('application/json', '[{"free":7}]')), 'schema')
    def test_case_12(self):
        self.assertEqual(seats_status(*('application/json', '{"free":12}')), 'ok')
