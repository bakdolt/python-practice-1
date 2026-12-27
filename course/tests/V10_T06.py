SOLUTION_FILE = 'solution.py'

import unittest
from solution import lora_sizes

class Examples(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(lora_sizes(*([[10, 4], [4, 8]], [0], 2)), [72, 28])
    def test_case_2(self):
        self.assertEqual(lora_sizes(*([[8, 8], [8, 2]], [1, 0], 1)), [80, 26])

class V10_T06(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(lora_sizes(*([[10, 4], [4, 8]], [0], 2)), [72, 28])
    def test_case_2(self):
        self.assertEqual(lora_sizes(*([[8, 8], [8, 2]], [1, 0], 1)), [80, 26])
    def test_case_3(self):
        self.assertEqual(lora_sizes(*([], [], 4)), [0, 0])
    def test_case_4(self):
        self.assertEqual(lora_sizes(*([[3, 7]], [], 2)), [21, 0])
    def test_case_5(self):
        self.assertEqual(lora_sizes(*([[4, 4], [4, 4]], [1, 1], 2)), [32, 16])
    def test_case_6(self):
        self.assertEqual(lora_sizes(*([[1024, 512]], [0], 8)), [524288, 12288])
