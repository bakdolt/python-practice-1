SOLUTION_FILE = 'solution.py'

import unittest
from solution import encode_text

class Examples(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(encode_text(*('запрос', {'за': 2, 'зап': 7, 'рос': 5})), [7, 5])
    def test_case_2(self):
        self.assertEqual(encode_text(*('А а!', {'а': 0, ' ': 3})), [-1, 3, 0, -1])

class V10_T05_TOKENS(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(encode_text(*('запрос', {'за': 2, 'зап': 7, 'рос': 5})), [7, 5])
    def test_case_2(self):
        self.assertEqual(encode_text(*('А а!', {'а': 0, ' ': 3})), [-1, 3, 0, -1])
    def test_case_3(self):
        self.assertEqual(encode_text(*('', {'а': 2})), [])
    def test_case_4(self):
        self.assertEqual(encode_text(*('код', {})), [-1, -1, -1])
    def test_case_5(self):
        self.assertEqual(encode_text(*('aaaaa', {'a': 3, 'aa': 4, 'aaa': 1})), [1, 4])
    def test_case_6(self):
        self.assertEqual(encode_text(*('abc', {'a': 1, 'ab': 2, 'bc': 3})), [2, -1])
    def test_case_7(self):
        self.assertEqual(encode_text(*('!?а!', {'!?': 7, '!': 1})), [7, -1, 1])
