from pathlib import Path
import json
import re
import subprocess
import unittest


ROOT = Path(__file__).resolve().parents[1]
SKILL_DIR = ROOT / "skills" / "make-it-fail"
SKILL = SKILL_DIR / "SKILL.md"
SKILL_KO = SKILL_DIR / "SKILL.ko.md"
REFS = SKILL_DIR / "references"
LOGBOOK = REFS / "logbook.md"
LOOP = REFS / "loop.md"
MINIMISE = REFS / "minimise.md"
HYPOTHESES = REFS / "hypotheses.md"
FIX = REFS / "fix.md"
SOURCES = REFS / "sources.md"
SOURCES_KO = REFS / "sources.ko.md"
SCRIPT = SKILL_DIR / "scripts" / "human-loop.template.sh"
OPENAI_YAML = SKILL_DIR / "agents" / "openai.yaml"
README = ROOT / "README.md"
README_KO = ROOT / "README.ko.md"
LICENSE = ROOT / "LICENSE"
PLUGIN = ROOT / ".claude-plugin" / "plugin.json"
MARKETPLACE = ROOT / ".claude-plugin" / "marketplace.json"


def read(path):
    return path.read_text(encoding="utf-8")


def headings(text, level):
    return re.findall(rf"(?m)^{'#' * level} \S", text)


def section(text, title):
    match = re.search(rf"(?ms)^## {re.escape(title)}\n(.*?)(?=^## |\Z)", text)
    return match.group(1) if match else ""


class DiagnoseBugSkillTest(unittest.TestCase):
    def test_frontmatter_is_discoverable(self):
        """Given the skill metadata, when Claude reads the description, then it can identify when to verify an existing test."""
        text = read(SKILL)
        front = re.match(r"^---\n(.*?)\n---", text, re.S)
        self.assertIsNotNone(front)
        self.assertRegex(front.group(1), r"(?m)^name: make-it-fail$")
        self.assertRegex(front.group(1), r"(?m)^description: \S.+Use when .+")
        self.assertIn("Korean triggers", front.group(1))
        self.assertIn("reintroduce the fault", front.group(1))
        self.assertNotIn("TODO", text)
        try:
            import yaml
        except ImportError:
            return
        data = yaml.safe_load(front.group(1))
        self.assertEqual(data["name"], "make-it-fail")

    def test_shape_matches_the_house_style(self):
        text = read(SKILL)
        self.assertIn("Debugging without this skill fails in three ways:", text)
        self.assertEqual(
            re.findall(r"(?m)^## .+$", text),
            ["## Steps", "## Rules that hold at every size", "## Sources"],
        )
        steps = re.findall(r"(?m)^### (\d)\. ", text)
        self.assertEqual(steps, [str(n) for n in range(1, 9)])

    def test_steps_and_gates_are_explicit(self):
        text = read(SKILL)
        for phrase in (
            "ten minutes",
            "can go red on this bug",
            "load-bearing",
            "three to five ranked hypotheses",
            "explains every observation in the logbook",
            "changing one variable at a time",
            "measure a baseline first and bisect",
            "Take the fix out and watch it fail",
            "**diagnosis note**",
            "Read it back to the user.",
        ):
            self.assertIn(phrase, text)
        self.assertEqual(text.count("Gate:"), 7)

    def test_evidence_is_labelled_not_invented(self):
        text = read(SKILL) + read(LOGBOOK)
        for phrase in (
            "**confirmed**",
            "**inferred**",
            "**unknown**",
            "Never move an item from unknown to confirmed without a run that shows the state itself.",
            "A tool's success message is not that run",
        ):
            self.assertIn(phrase, text)

    def test_rules_cover_the_false_exits(self):
        rules = section(read(SKILL), "Rules that hold at every size")
        for phrase in (
            "**A fix without a red-then-green loop is not done.**",
            "**No command, no theory.**",
            "**One change per experiment.**",
            "**Two candidates before a retry.**",
            "**A success line is not a run.**",
            "**A seam too shallow is a finding.**",
            "<REDACTED>",
            "**If you cannot build a loop, stop and say so.**",
            "active permission rules",
        ):
            self.assertIn(phrase, rules)

    def test_references_hold_the_depth(self):
        expectations = {
            LOGBOOK: (
                "Quick look first",
                "ten minutes",
                "The prediction each hypothesis makes.",
                "Gate table",
                "Not verified:",
            ),
            LOOP: (
                "Red-capable",
                "Deterministic",
                "Fast",
                "Unattended",
                "Start from a known state",
                "control layer",
                "Stimulate, do not simulate",
                "signature",
                "reproduction rate",
                "Human-run loop",
                "never ask for passwords",
            ),
            MINIMISE: (
                "**relevant**",
                "delta debugging",
                "Stop early",
                "Shrink the difference, not the case",
                "git bisect run",
            ),
            HYPOTHESES: (
                "scientific method",
                "explain every observation in the logbook",
                "If <cause>, then <change> makes the bug vanish",
                "preconditions",
                "**Drill up**",
                "[DBG-7c1e]",
                "Before any retry",
            ),
            FIX: (
                "**correct seam**",
                "If no correct seam exists, that is a finding.",
                "Take the fix out, changing nothing else",
                "It never goes away by itself",
                "Fix the cause",
            ),
        }
        for path, phrases in expectations.items():
            text = read(path)
            for phrase in phrases:
                self.assertIn(phrase, text, f"{path.name}: {phrase}")

    def test_relative_links_resolve(self):
        files = [SKILL, SKILL_KO, *sorted(REFS.glob("*.md")), README, README_KO]
        for path in files:
            for target in re.findall(r"\]\(([^)\s]+)\)", read(path)):
                if target.startswith(("http://", "https://", "#")):
                    continue
                target = target.split("#", 1)[0]
                self.assertTrue((path.parent / target).exists(), f"{path.name}: {target}")

    def test_korean_skill_mirrors_the_english(self):
        english, korean = read(SKILL), read(SKILL_KO)
        self.assertFalse(korean.startswith("---"))
        self.assertTrue(korean.startswith("# Make It Fail (한국어)\n"))
        self.assertIn("에이전트가 읽는 정본은 [SKILL.md](SKILL.md)다.", korean)
        for level in (2, 3):
            self.assertEqual(len(headings(english, level)), len(headings(korean, level)), level)
        self.assertEqual(english.count("Gate:"), korean.count("관문:"))

    def test_korean_sources_mirror_the_english(self):
        english, korean = read(SOURCES), read(SOURCES_KO)
        for level in (2, 3):
            self.assertEqual(len(headings(english, level)), len(headings(korean, level)), level)

    def test_sources_name_the_reading_and_the_upstream(self):
        text = read(SOURCES)
        practice = section(text, "Practice")
        self.assertIn("| Rule | What happened |", practice)
        self.assertIn("| Rule | Reason |", practice)
        reading = section(text, "Reading")
        self.assertIn("the authors do not make that claim", reading)
        for phrase in (
            "Andreas Zeller",
            "Why Programs Fail",
            "David J. Agans",
            "Diomidis Spinellis",
            "Effective Debugging",
        ):
            self.assertIn(phrase, reading)
        upstream = section(text, "Upstream")
        for phrase in ("mattpocock/skills", "diagnosing-bugs", "bbadaa6"):
            self.assertIn(phrase, upstream)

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
        self.assertIn('display_name: "Make It Fail"', text)
        self.assertIn(
            'short_description: "Make the bug fail on command, then fix it"', text
        )
        self.assertIn("$make-it-fail", text)

    def test_skill_stays_small(self):
        words = re.findall(r"\S+", read(SKILL))
        self.assertLessEqual(len(words), 900)


class PublicSurfaceTest(unittest.TestCase):
    def test_public_files_exist(self):
        for path in (README, README_KO, LICENSE, PLUGIN, MARKETPLACE, SKILL_KO, SOURCES_KO):
            self.assertTrue(path.is_file(), path)

    def test_readmes_share_the_promise_and_install_paths(self):
        english = read(README)
        korean = read(README_KO)
        self.assertIn("Make the bug fail on command before you explain it", english)
        self.assertIn("원인을 설명하기 전에 명령 하나로 버그를 재현합니다", korean)
        for text in (english, korean):
            for phrase in (
                "/plugin marketplace add robfold/make-it-fail",
                "/plugin install make-it-fail@make-it-fail",
                "npx skills add robfold/make-it-fail",
                "skills/make-it-fail",
                "$make-it-fail",
                "SKILL.ko.md",
            ):
                self.assertIn(phrase, text)

    def test_sources_are_attributed(self):
        for text in (read(README), read(README_KO)):
            for phrase in (
                "Matt Pocock",
                "mattpocock/skills",
                "diagnosing-bugs",
                "David J. Agans",
                "Andreas Zeller",
                "Why Programs Fail",
                "Diomidis Spinellis",
            ):
                self.assertIn(phrase, text)

    def test_plugin_manifests_name_this_repo(self):
        plugin = json.loads(read(PLUGIN))
        self.assertEqual(plugin["name"], "make-it-fail")
        self.assertEqual(plugin["version"], "0.3.0")
        self.assertEqual(plugin["license"], "MIT")
        self.assertEqual(plugin["repository"], "https://github.com/robfold/make-it-fail")
        market = json.loads(read(MARKETPLACE))
        self.assertEqual(market["name"], "make-it-fail")
        self.assertEqual(market["plugins"][0]["name"], "make-it-fail")
        self.assertEqual(market["plugins"][0]["source"], "./")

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

    def test_old_names_are_gone_outside_upstream(self):
        old = ("diagnose-bug", "bug-diagnosis", "deep-modules", "architecture-survey",
               "shared-language", "grill-plan", "domain-glossary", "grill-with-glossary",
               "pr-body", "write-pr", "decision-questionnaire", "to-questionnaire")
        pattern = re.compile(
            r"(\$|skills/|robfold/|name: )(" + "|".join(re.escape(n) for n in old) + r")\b"
        )
        for path in ROOT.rglob("*"):
            if (not path.is_file() or ".git" in path.parts or "tests" in path.parts
                    or path.suffix == ".pyc"):
                continue
            text = without_upstream(path.read_text(encoding="utf-8"))
            for line in text.splitlines():
                if "mattpocock" in line:
                    continue
                self.assertIsNone(pattern.search(line), f"{path}: {line}")


def without_upstream(text):
    """Drop every "## Upstream" section: it names upstream's own skills on purpose."""
    kept, skipping = [], False
    for line in text.splitlines():
        if line.startswith("## "):
            skipping = line.startswith("## Upstream")
        if not skipping:
            kept.append(line)
    return "\n".join(kept)


if __name__ == "__main__":
    unittest.main()
