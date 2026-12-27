SOLUTION_FILE = 'solution.sql'

import unittest
from collections import Counter
from pathlib import Path
import sqlite3

def run_query(tables, columns, ordered, expected):
    source = Path("solution.sql").read_text(encoding="utf-8")
    with sqlite3.connect(":memory:") as db:
        for name, (schema, rows) in tables.items():
            db.execute(f"CREATE TABLE {name} ({schema})")
            if rows:
                slots = ", ".join("?" for value in rows[0])
                db.executemany(f"INSERT INTO {name} VALUES ({slots})", rows)
        db.commit()
        db.execute("PRAGMA query_only = ON")
        def authorize(action, arg1, arg2, database, trigger):
            readable = action == sqlite3.SQLITE_READ and database == "main" and arg1 in tables
            function = action == sqlite3.SQLITE_FUNCTION and arg2 not in {"load_extension", "randomblob", "zeroblob"}
            return sqlite3.SQLITE_OK if readable or function or action == sqlite3.SQLITE_SELECT else sqlite3.SQLITE_DENY
        db.set_authorizer(authorize)
        cursor = db.execute(source)
        actual_columns = tuple(column[0].lower() for column in cursor.description or ())
        if actual_columns != columns:
            raise AssertionError(f"Ожидаются столбцы {columns}, получены {actual_columns}")
        actual = cursor.fetchmany(len(expected) + 1)
        if (actual != expected if ordered else Counter(actual) != Counter(expected)):
            raise AssertionError(f"Ожидаются строки {expected!r}, получены {actual!r}")

class Examples(unittest.TestCase):
    def test_case_1(self):
        run_query({'users': ('id INT PRIMARY KEY NOT NULL', [(3,), (5,)]), 'documents': ('id INT PRIMARY KEY NOT NULL, user_id INT', [(9, 3), (6, None), (2, 4), (7, 5)])}, ('document_id',), True, [(2,), (6,)])
    def test_case_2(self):
        run_query({'users': ('id INT PRIMARY KEY NOT NULL', [(1,)]), 'documents': ('id INT PRIMARY KEY NOT NULL, user_id INT', [(4, 1), (2, 1)])}, ('document_id',), True, [])

class V10_B04_4(unittest.TestCase):
    def test_case_1(self):
        run_query({'users': ('id INT PRIMARY KEY NOT NULL', [(3,), (5,)]), 'documents': ('id INT PRIMARY KEY NOT NULL, user_id INT', [(9, 3), (6, None), (2, 4), (7, 5)])}, ('document_id',), True, [(2,), (6,)])
    def test_case_2(self):
        run_query({'users': ('id INT PRIMARY KEY NOT NULL', [(1,)]), 'documents': ('id INT PRIMARY KEY NOT NULL, user_id INT', [(4, 1), (2, 1)])}, ('document_id',), True, [])
    def test_case_3(self):
        run_query({'users': ('id INT PRIMARY KEY NOT NULL', []), 'documents': ('id INT PRIMARY KEY NOT NULL, user_id INT', [(3, 10), (2, 10)])}, ('document_id',), True, [(2,), (3,)])
    def test_case_4(self):
        run_query({'users': ('id INT PRIMARY KEY NOT NULL', [(1,)]), 'documents': ('id INT PRIMARY KEY NOT NULL, user_id INT', [])}, ('document_id',), True, [])
    def test_case_5(self):
        run_query({'users': ('id INT PRIMARY KEY NOT NULL', [(0,), (7,)]), 'documents': ('id INT PRIMARY KEY NOT NULL, user_id INT', [(7, 0), (1, 7), (2, None)])}, ('document_id',), True, [(2,)])
    def test_case_6(self):
        run_query({'users': ('id INT PRIMARY KEY NOT NULL', [(2,)]), 'documents': ('id INT PRIMARY KEY NOT NULL, user_id INT', [(4, 3), (2, 1), (3, 2), (1, 3)])}, ('document_id',), True, [(1,), (2,), (4,)])
