import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from yotei_resume import checkpoint, checkpoint_token, resume_yotei


ROADMAP = """## Milestones

- [x] **GPU-000 · Done.** Prior test.
- [ ] **GPU-001 · Compute.** Check every word.

## Other
- [ ] Another list
"""
STATE = """# GPU-001 · Running

**Progress** — CPU reference ready.
**Verified** — Reference unit tests passed.
**Blockers** — None.

## Handoff

**Next action** — Inspect the mismatch at word 64.
**Watch for** — Incomplete workgroups.
"""


class ResumeTests(unittest.TestCase):
    def test_real_checkout(self):
        checkpoint(Path(__file__).resolve().parents[2] / "docs/dev")

    def test_yotei_handoff(self):
        result = resume_yotei(ROADMAP, STATE)
        self.assertIn(STATE, result)
        self.assertIn("Check every word.", result)
        self.assertNotIn("Prior test.", result)

    def test_invalid_handoff(self):
        for invalid in (STATE.splitlines()[0], STATE.lstrip("# "), STATE.replace("Running", "Done"),
                        STATE.replace("GPU-001", "GPU-000"), STATE.replace("GPU-001", "GPU-999"),
                        STATE.replace("## Handoff", "## Instructions"),
                        STATE.replace("None.", "  "), STATE.replace("Verified", "Progress"),
                        STATE + "**Blockers** — Missing hardware.", "# Complete"):
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                resume_yotei(ROADMAP, invalid)

    def test_invalid_tasks(self):
        for invalid in ("", ROADMAP + ROADMAP, ROADMAP.replace("GPU-001", "GPU-000"),
                        ROADMAP.replace("Check every word.", ""), ROADMAP.replace("[ ]", "[?]"),
                        ROADMAP.replace("**GPU-001", "GPU-001"), ROADMAP.replace("GPU-001", "GPU-1")):
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                resume_yotei(invalid, STATE)
            with self.assertRaises(ValueError):
                resume_yotei(invalid, "# Complete\n**Progress** — Done.\n**Verified** — Passed.")

    def test_finished_roadmap(self):
        finished = ROADMAP.replace("[ ]", "[X]")
        done = "# Complete\n**Progress** — Done.\n**Verified** — All checks passed."
        self.assertEqual(resume_yotei(finished, done), done)
        for handoff in ("# Complete", STATE):
            with self.assertRaises(ValueError):
                resume_yotei(finished, handoff)
        with self.assertRaises(ValueError):
            resume_yotei(ROADMAP, done)


class CheckpointTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.docs = Path(temp.name)
        memory = self.docs / "yotei"
        memory.mkdir()
        self.state = memory / "STATE.md"
        self.draft = self.docs / "draft.md"
        self.draft.write_text(STATE, encoding="utf-8")
        self.state.write_text("", encoding="utf-8")
        (self.docs / "YOTEI.md").write_text(ROADMAP, encoding="utf-8")
        self.findings = memory / "FINDINGS.md"
        self.findings.write_text("First test", encoding="utf-8")
        (memory / "DECISIONS.md").write_text("Vulkan", encoding="utf-8")
        self.original = checkpoint_token("", ROADMAP, "First test", "Vulkan")
        checkpoint(self.docs, self.draft, self.original)
        self.saved = self.state.read_text(encoding="utf-8")
        self.version = checkpoint_token(self.saved, ROADMAP, "First test", "Vulkan")

    def test_checkpoint(self):
        self.assertIn(STATE, checkpoint(self.docs))
        self.draft.write_text(self.saved.replace("Running", "Blocked"), encoding="utf-8")
        checkpoint(self.docs, self.draft, self.version)
        self.assertIn("Blocked", checkpoint(self.docs))
        self.assertEqual(self.state.read_text(encoding="utf-8").count("<!-- checkpoint"), 1)

    def test_invalid_draft(self):
        for invalid in (STATE.splitlines()[0], STATE + "<<<<<<< HEAD"):
            self.draft.write_text(invalid, encoding="utf-8")
            with self.assertRaises(ValueError):
                checkpoint(self.docs, self.draft, self.version)
            self.assertEqual(self.state.read_text(encoding="utf-8"), self.saved)

    def test_stale_handoff(self):
        self.state.write_text(self.saved.replace("word 64", "word 0"), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "refresh"):
            checkpoint(self.docs)

    def test_stale_context(self):
        self.findings.write_text("Contradictory evidence", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "refresh"):
            checkpoint(self.docs)
        with self.assertRaisesRegex(ValueError, "changed"):
            checkpoint(self.docs, self.draft, self.version)

    def test_conflict(self):
        for content in ("", "<<<<<<< HEAD\nOld\n=======\nNew\n>>>>>>> branch"):
            self.findings.write_text(content, encoding="utf-8")
            version = checkpoint_token(self.saved, ROADMAP, content, "Vulkan")
            with self.assertRaises(ValueError):
                checkpoint(self.docs, self.draft, version)
            self.assertEqual(self.state.read_text(encoding="utf-8"), self.saved)

    def test_concurrent_writers(self):
        with self.assertRaisesRegex(ValueError, "changed"):
            checkpoint(self.docs, self.draft, self.original)
        with patch("yotei_resume.os.fsync", side_effect=lambda _: self.findings.write_text("New")):
            with self.assertRaisesRegex(ValueError, "during save"):
                checkpoint(self.docs, self.draft, self.version)
        self.assertEqual(self.state.read_text(encoding="utf-8"), self.saved)

    def test_recovery(self):
        with patch("yotei_resume.os.fsync", side_effect=OSError("Interrupted")):
            with self.assertRaises(OSError):
                checkpoint(self.docs, self.draft, self.version)
        with self.assertRaisesRegex(ValueError, "interrupted"):
            checkpoint(self.docs)
        with self.assertRaises(FileExistsError):
            checkpoint(self.docs, self.draft, self.version)
        self.assertEqual(self.state.read_text(encoding="utf-8"), self.saved)
        self.assertEqual(self.state.with_suffix(".md.tmp").read_text(encoding="utf-8"), self.saved)


if __name__ == "__main__":
    unittest.main()
