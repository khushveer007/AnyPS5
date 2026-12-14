import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from yotei_resume import resume_yotei


ROADMAP = "- [x] **GPU-000 · Done.** Prior test.\n- [ ] **GPU-001 · Compute.** Check every word."


class ResumeTests(unittest.TestCase):
    def test_yotei_handoff(self):
        state = "# GPU-001 · Running\n\nNext action — inspect a mismatch at word 64."
        result = resume_yotei(ROADMAP, state)
        self.assertIn(state, result)
        self.assertIn("Check every word.", result)
        self.assertNotIn("Prior test.", result)

    def test_stale_handoff(self):
        for heading in ("# GPU-000", "# GPU-999", "# Complete"):
            with self.assertRaises(ValueError):
                resume_yotei(ROADMAP, heading)
        for invalid in ("", ROADMAP + "\n" + ROADMAP):
            with self.assertRaises(ValueError):
                resume_yotei(invalid, "# GPU-001")

    def test_finished_roadmap(self):
        self.assertEqual(resume_yotei(ROADMAP.replace("[ ]", "[x]"), "# Complete"), "# Complete")


if __name__ == "__main__":
    unittest.main()
