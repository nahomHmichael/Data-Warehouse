import os
import tempfile
import unittest
from pathlib import Path

from warehouse_load import load_snapshot


@unittest.skipUnless(os.getenv("TRAFFIC_TEST_DATABASE_URL"), "requires a disposable PostgreSQL DB")
class SnapshotTest(unittest.TestCase):
    def test_rerun_and_rollback(self):
        import psycopg

        sample = Path(__file__).parent / "data" / "sample.csv"
        with psycopg.connect(os.environ["TRAFFIC_TEST_DATABASE_URL"], autocommit=True) as conn:
            self.assertEqual(load_snapshot(conn, sample), (3, 4))
            self.assertEqual(load_snapshot(conn, sample), (3, 4))
            with tempfile.TemporaryDirectory() as directory:
                invalid = Path(directory) / "bad.csv"
                invalid.write_text("track_id;type\n1;Car;12;30;37;23\n")
                with self.assertRaisesRegex(ValueError, "line 2"):
                    load_snapshot(conn, invalid)
            self.assertEqual(conn.execute("select count(*) from raw.vehicles").fetchone(), (3,))
            self.assertEqual(conn.execute("select count(*) from raw.trajectory_points").fetchone(), (4,))
