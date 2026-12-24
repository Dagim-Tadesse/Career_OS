"""Verification tests for CR-001: empty login field handling."""

import sys
import unittest
from pathlib import Path


ROOT_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT_DIR / "src" / "core"))

from application_service import authenticate_user


class LoginValidationTest(unittest.TestCase):
    def test_empty_credentials_rejected(self):
        self.assertIsNone(authenticate_user("", ""))
        self.assertIsNone(authenticate_user("demo@careeros.local", ""))

    def test_login_page_has_inline_empty_field_error(self):
        html = (ROOT_DIR / "src" / "frontend" / "login.html").read_text(encoding="utf-8")
        self.assertIn("novalidate", html)
        self.assertIn("Please enter both email and password.", html)


if __name__ == "__main__":
    unittest.main()
