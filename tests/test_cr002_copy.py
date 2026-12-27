"""Verification tests for CR-002: copy-resume-as-text button."""

import unittest
from pathlib import Path


ROOT_DIR = Path(__file__).resolve().parents[1]


class CopyResumeFeatureTest(unittest.TestCase):
    def test_resume_page_has_copy_button(self):
        html = (ROOT_DIR / "src" / "frontend" / "resume.html").read_text(encoding="utf-8")
        self.assertIn('id="copy-btn"', html)
        self.assertIn("Copy Resume as Text", html)

    def test_app_js_has_clipboard_helper(self):
        js = (ROOT_DIR / "src" / "frontend" / "app.js").read_text(encoding="utf-8")
        self.assertIn("copyTextToClipboard", js)


if __name__ == "__main__":
    unittest.main()
