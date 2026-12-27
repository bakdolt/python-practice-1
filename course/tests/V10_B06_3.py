SOLUTION_FILE = 'solution.py'

import unittest
from solution import request_log

class Examples(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(request_log(*({'X-Request-ID': 'A5', 'Authorization': 'Bearer example'}, 900, 250)), ('A5', True, 650))
    def test_case_2(self):
        self.assertEqual(request_log(*({'x-request-id': 'Job7'}, 80, 95)), ('Job7', False, 0))

class V10_B06_3(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(request_log(*({'X-Request-ID': 'A5', 'Authorization': 'Bearer example'}, 900, 250)), ('A5', True, 650))
    def test_case_2(self):
        self.assertEqual(request_log(*({'x-request-id': 'Job7'}, 80, 95)), ('Job7', False, 0))
    def test_case_3(self):
        self.assertEqual(request_log(*({}, 500, 0)), (None, False, 500))
    def test_case_4(self):
        self.assertEqual(request_log(*({'AUTHORIZATION': ''}, 330, 330)), (None, True, 0))
    def test_case_5(self):
        self.assertEqual(request_log(*({'X-ReQuEsT-Id': 'Az1', 'Cookie': 'example'}, 0, 0)), ('Az1', False, 0))
    def test_case_6(self):
        self.assertEqual(request_log(*({'Authorization': 'demo', 'Accept': 'text/plain'}, 200, 201)), (None, True, 0))
    def test_case_7(self):
        self.assertEqual(request_log(*({'X-Request-ID': '', 'X-Authorization': 'sample'}, 10, 4)), ('', False, 6))
