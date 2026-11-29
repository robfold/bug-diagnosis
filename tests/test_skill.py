from pathlib import Path
import re
import subprocess
import unittest


ROOT = Path(__file__).resolve().parents[1]
SKILL_DIR = ROOT / "skills" / "diagnose-bug"
SKILL = SKILL_DIR / "SKILL.md"
LOOPS = SKILL_DIR / "references" / "feedback-loops.md"
GATES = SKILL_DIR / "references" / "phase-gates.md"
SCRIPT = SKILL_DIR / "scripts" / "human-loop.template.sh"
OPENAI_YAML = SKILL_DIR / "agents" / "openai.yaml"
README = ROOT / "README.md"
README_KO = ROOT / "README.ko.md"
LICENSE = ROOT / "LICENSE"


def read(path):
    return path.read_text(encoding="utf-8")


class DiagnoseBugSkillTest(unittest.TestCase):
    def test_frontmatter_is_discoverable(self):
        text = read(SKILL)
        self.assertRegex(text, r"(?m)^name: diagnose-bug$")
        self.assertRegex(text, r"(?m)^description: Use when .+")
        self.assertIn("Korean triggers", text)
        self.assertNotIn("TODO", text)

    def test_workflow_and_gates_are_explicit(self):
        text = read(SKILL)
        for phrase in (
            "Loop → Reproduce → Minimise → Hypothesise → Probe → Fix → Close",
            "A fix without a red-then-green loop is not done.",
            "No command, no theory.",
            "Gate:",
            "can go red on this bug",
            "load-bearing",
            "three to five ranked hypotheses",
            "Change one variable at a time.",
            "measure a baseline first and bisect",
        ):
            self.assertIn(phrase, text)
        self.assertEqual(text.count("Gate:"), 7)

    def test_evidence_is_not_invented(self):
        text = read(SKILL) + read(GATES)
        for phrase in (
            "Confirmed",
            "Inferred",
            "Unknown",
            "Never move an item from Unknown to Confirmed without a run that shows it.",
        ):
            self.assertIn(phrase, text)

    def test_guardrails_cover_the_false_exits(self):
        text = read(SKILL)
        for phrase in (
            "Do not change two things in one experiment.",
            "Do not call a bug fixed",
            "seam too shallow",
            "<REDACTED>",
            "If you cannot build a loop, stop and say so.",
            "active permission rules",
        ):
            self.assertIn(phrase, text)

    def test_references_hold_the_depth(self):
        loops = read(LOOPS)
        for phrase in (
            "Red-capable",
            "Deterministic",
            "Fast",
            "Unattended",
            "git bisect run",
            "reproduction rate",
            "Human-run loop",
            "never ask for passwords",
        ):
            self.assertIn(phrase, loops)
        gates = read(GATES)
        for phrase in (
            "Gate table",
            "delta debugging",
            "falsifiable",
            "If <cause>, then <change> makes the bug vanish",
            "[DBG-7c1e]",
            "correct seam",
            "If no correct seam exists, that is a finding.",
        ):
            self.assertIn(phrase, gates)

    def test_skill_links_resolve(self):
        text = read(SKILL)
        for target in re.findall(r"\]\(([^)]+)\)", text):
            self.assertTrue((SKILL_DIR / target).is_file(), target)

    def test_human_loop_script_is_valid_bash(self):
        text = read(SCRIPT)
        self.assertTrue(text.startswith("#!/usr/bin/env bash"))
        self.assertIn("set -euo pipefail", text)
        self.assertIn("Never ask for passwords", text)
        result = subprocess.run(
            ["bash", "-n", str(SCRIPT)], capture_output=True, text=True
        )
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_human_loop_script_prints_answers(self):
        replies = "\nyes\nempty file\n12:00:00\n"
        result = subprocess.run(
            ["bash", str(SCRIPT)],
            input=replies,
            capture_output=True,
            text=True,
            timeout=10,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        for line in ("SAW_BUG=yes", "SYMPTOM=empty file", "SEEN_AT=12:00:00"):
            self.assertIn(line, result.stdout)

    def test_ui_metadata_invokes_the_skill(self):
        text = read(OPENAI_YAML)
        self.assertIn('display_name: "Diagnose Bug"', text)
        self.assertIn(
            'short_description: "Make the bug fail on command, then fix it"', text
        )
        self.assertIn("$diagnose-bug", text)

    def test_skill_stays_small(self):
        words = re.findall(r"\S+", read(SKILL))
        self.assertLessEqual(len(words), 700)


class PublicSurfaceTest(unittest.TestCase):
    def test_public_files_exist(self):
        for path in (README, README_KO, LICENSE):
            self.assertTrue(path.is_file(), path)

    def test_readmes_share_the_promise_and_install_path(self):
        english = read(README)
        korean = read(README_KO)
        self.assertIn("Make the bug fail on command before you explain it", english)
        self.assertIn("버그를 설명하기 전에 명령 하나로 재현하고", korean)
        for text in (english, korean):
            self.assertIn("npx skills add robfold/bug-diagnosis", text)
            self.assertIn("https://github.com/robfold/bug-diagnosis.git", text)
            self.assertIn("skills/diagnose-bug", text)
            self.assertIn("$diagnose-bug", text)
            self.assertIn(
                "Loop → Reproduce → Minimise → Hypothesise → Probe → Fix → Close", text
            )

    def test_sources_are_attributed(self):
        for text in (read(README), read(README_KO)):
            for phrase in (
                "Matt Pocock",
                "mattpocock/skills",
                "diagnosing-bugs",
                "David J. Agans",
                "Andreas Zeller",
                "Why Programs Fail",
                "git bisect",
            ):
                self.assertIn(phrase, text)

    def test_license_is_mit_and_credits_both_authors(self):
        text = read(LICENSE)
        self.assertIn("MIT License", text)
        self.assertIn("Copyright (c) 2026 Matt Pocock", text)
        self.assertIn("Copyright (c) 2026 Rob", text)

    def test_public_files_do_not_leak_private_lanes(self):
        private_lanes = ("Medi" + "builder", "Capi" + "tome")
        forbidden = re.compile(
            "/"
            + r"Users/|[A-Za-z0-9._%+-]+@(gmail|naver|daum)\.com|"
            + "|".join(private_lanes),
            re.IGNORECASE,
        )
        for path in ROOT.rglob("*"):
            if not path.is_file() or ".git" in path.parts or path.suffix == ".pyc":
                continue
            text = path.read_text(encoding="utf-8")
            self.assertIsNone(forbidden.search(text), path)


if __name__ == "__main__":
    unittest.main()
