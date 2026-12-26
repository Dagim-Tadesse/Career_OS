"""Verification tests for CR-003: application status field."""

import shutil
import sys
import tempfile
import unittest
from pathlib import Path


ROOT_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT_DIR / "src" / "core"))

from application_service import (
    load_db,
    save_application,
    update_application_status,
)


class ApplicationStatusTest(unittest.TestCase):
    def setUp(self):
        self.tmp_dir = Path(tempfile.mkdtemp())
        self.tmp_db = self.tmp_dir / "db.json"
        shutil.copy(ROOT_DIR / "src" / "data" / "db.json", self.tmp_db)

    def tearDown(self):
        shutil.rmtree(self.tmp_dir)

    def test_schema_version_is_2(self):
        db = load_db(self.tmp_db)
        self.assertEqual(db["schema_version"], 2)
        self.assertEqual(db["applications"][0]["status"], "Applied")

    def test_save_and_update_status(self):
        rec = save_application(
            "usr-001", "QA Engineer", "Test Co", ["Python"], "Resume", db_path=self.tmp_db
        )
        self.assertEqual(rec["status"], "Applied")

        updated = update_application_status(rec["id"], "Interview", db_path=self.tmp_db)
        self.assertIsNotNone(updated)
        self.assertEqual(updated["status"], "Interview")

        with self.assertRaises(ValueError):
            update_application_status(rec["id"], "Unknown", db_path=self.tmp_db)


if __name__ == "__main__":
    unittest.main()
