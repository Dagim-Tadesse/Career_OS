"""Tiny smoke test for the resume-generation core."""

import sys
import unittest
from pathlib import Path


CORE_DIR = Path(__file__).resolve().parents[1] / "src" / "core"
sys.path.insert(0, str(CORE_DIR))

from resume_generator import generate_tailored_resume


class SmokeTest(unittest.TestCase):
    def test_generate_tailored_resume(self):
        profile = {
            "full_name": "Test Candidate",
            "skills": ["Python", "SQL"],
        }

        result = generate_tailored_resume(
            profile, "Developer", "Example Co", "Seeking Python experience"
        )

        self.assertEqual(result["matched_skills"], ["Python"])
        self.assertIn("Target Role: Developer at Example Co", result["tailored_resume"])


if __name__ == "__main__":
    unittest.main()
