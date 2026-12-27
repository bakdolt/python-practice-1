SOLUTION_FILE = 'solution.py'

import unittest
from solution import search_scope

class Examples(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(search_scope(*('a', ['sales'], [('a', 'plan', ['sales']), ('b', 'brief', ['sales'])])), ['plan'])
    def test_case_2(self):
        self.assertEqual(search_scope(*('t', ['qa', 'dev'], [('t', 'x', ['dev', 'qa']), ('t', 'y', [])])), ['x'])

class V10_J06(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(search_scope(*('a', ['sales'], [('a', 'plan', ['sales']), ('b', 'brief', ['sales'])])), ['plan'])
    def test_case_2(self):
        self.assertEqual(search_scope(*('t', ['qa', 'dev'], [('t', 'x', ['dev', 'qa']), ('t', 'y', [])])), ['x'])
    def test_case_3(self):
        self.assertEqual(search_scope(*('a', [], [('a', 'd', ['all'])])), [])
    def test_case_4(self):
        self.assertEqual(search_scope(*('a', ['g'], [])), [])
    def test_case_5(self):
        self.assertEqual(search_scope(*('a', ['g'], [('b', 'k', ['g']), ('a', 'k', ['h'])])), [])
    def test_case_6(self):
        self.assertEqual(search_scope(*('a', ['qa'], [('a', 'z', ['QA']), ('a', 'c', ['dev', 'qa']), ('a', 'a', ['qa'])])), ['c', 'a'])
    def test_case_7(self):
        self.assertEqual(search_scope(*('x', ['u', 'u'], [('x', 's', ['u', 'u']), ('y', 's', ['u'])])), ['s'])
