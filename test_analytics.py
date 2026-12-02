import sqlite3
import unittest
from datetime import datetime, timezone
from xml.etree import ElementTree

from generate_charts import chart_changes, chart_dau, load_queries


def timestamp(value):
    return int(datetime.fromisoformat(value).replace(tzinfo=timezone.utc).timestamp())


class AnalyticsTests(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(":memory:")
        self.db.executescript(
            """
            CREATE TABLE login_history (user_id INTEGER, login_timestamp INTEGER);
            CREATE TABLE card (id INTEGER PRIMARY KEY);
            CREATE TABLE card_change_history
                (cardID INTEGER, oldStatus TEXT, newStatus TEXT, timestamp INTEGER);
            """
        )
        self.queries = load_queries()

    def tearDown(self):
        self.db.close()

    def test_daily_users_deduplicates_and_includes_zero_days_and_boundaries(self):
        self.db.executemany(
            "INSERT INTO login_history VALUES (?, ?)",
            [
                (1, timestamp("2018-05-25T23:59:59")),
                (1, timestamp("2018-05-26T00:00:00")),
                (1, timestamp("2018-05-26T12:00:00")),
                (2, timestamp("2018-06-01T23:59:59")),
                (3, timestamp("2018-06-02T00:00:00")),
                (4, timestamp("2018-06-08T23:59:59")),
                (5, timestamp("2018-06-09T00:00:00")),
            ],
        )
        rows = self.db.execute(self.queries[0]).fetchall()
        self.assertEqual(len(rows), 14)
        self.assertEqual([row[2] for row in rows], [1, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 1])
        self.assertEqual(rows[6][1], "before")
        self.assertEqual(rows[7][1], "after")
        self.assertAlmostEqual(rows[0][3], 2 / 7)
        self.assertAlmostEqual(rows[7][3], 2 / 7)
        ElementTree.fromstring(chart_dau(rows))

    def test_card_transitions_exclude_creation_and_unchanged_status(self):
        self.db.executemany("INSERT INTO card VALUES (?)", [(1,), (2,)])
        self.db.executemany(
            "INSERT INTO card_change_history VALUES (?, ?, ?, ?)",
            [
                (1, None, "backlog", timestamp("2018-06-02T00:00:00")),
                (1, "backlog", "backlog", timestamp("2018-06-02T12:00:00")),
                (1, "backlog", "in-progress", timestamp("2018-06-03T00:00:00")),
                (1, "in-progress", "complete", timestamp("2018-06-03T23:59:59")),
                (2, "backlog", None, timestamp("2018-06-04T00:00:00")),
            ],
        )
        rows = self.db.execute(self.queries[1]).fetchall()
        self.assertEqual(
            rows,
            [
                ("2018-06-02", 1, 0), ("2018-06-03", 1, 2), ("2018-06-04", 1, 0),
                ("2018-06-02", 2, 0), ("2018-06-03", 2, 0), ("2018-06-04", 2, 0),
            ],
        )
        ElementTree.fromstring(chart_changes(rows))


if __name__ == "__main__":
    unittest.main()
