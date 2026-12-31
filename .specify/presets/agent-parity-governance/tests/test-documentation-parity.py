"""Offline tests for the shipped rule and the project-side parity check."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
CHECK = ROOT / "scripts/check-documentation-parity.py"
SOURCE = ROOT / "templates/agent-file-addendum.md"
START = "<!-- documentation-review:start -->"
END = "<!-- documentation-review:end -->"


class ParityTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.inventory = self.root / "surfaces.json"
        self.rows = [
            {"kind": "guidance", "path": "Agent.md"},
            {"kind": "guidance", "path": "custom/instructions.md",
             "deviation": {"reason": "Local keyboard hints", "owner": "Docs", "trigger": "CLI update"}},
            {"kind": "template", "path": "plan.md"},
            {"kind": "command", "path": "agent/plan.md",
             "template": "plan.md", "expected": "approved/plan.md"},
        ]
        self.rule = SOURCE.read_text(encoding="utf-8")
        self.rendered = self.rule + "\nCore and other preset contributions\n"
        self.put("Agent.md", self.rule)
        self.put("custom/instructions.md", "Local keyboard hints\n" + self.rule)
        template = self.rule + "\n{CORE_TEMPLATE}\n"
        self.put("plan.md", template)
        self.rows[-1]["templateSha256"] = hashlib.sha256(template.encode("utf-8")).hexdigest()
        self.put("agent/plan.md", self.rendered.replace("\n", "\r\n"))
        self.put("approved/plan.md", self.rendered)

    def put(self, name, text):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(text.encode("utf-8"))

    def check(self, code, message):
        self.put(self.inventory.name, json.dumps({"surfaces": self.rows}))
        before = {p: p.read_bytes() for p in self.root.rglob("*") if p.is_file()}
        result = subprocess.run([sys.executable, "-X", "utf8", "-B", str(CHECK), str(self.inventory)],
                                capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(result.returncode, code, result.stderr)
        self.assertIn(message, result.stderr + result.stdout)
        self.assertEqual(before, {p: p.read_bytes() for p in self.root.rglob("*") if p.is_file()})

    def test_independent_inventory(self):
        self.put(self.inventory.name, json.dumps({"surfaces": self.rows}))
        command = [sys.executable, "-B", str(CHECK), str(self.inventory), "--required", "Agent.md"]
        self.assertEqual(subprocess.run(command, capture_output=True).returncode, 0)
        self.put("omitted.md", self.rule)
        self.assertEqual(subprocess.run(command + ["--required", "omitted.md"],
                                        capture_output=True).returncode, 1)

    def test_shipped_guidance(self):
        self.assertIn(START, self.rule)
        mandatory = self.rule.split(START)[1].split(END)[0]
        for term in ("DE:", "EN:", "1.2", "changedPaths", "changeSetSha256", "changeId",
                     "planningReview", "finalReview", "affectedDocuments", "reviewedDocuments",
                     "validationResults", "languageParity", "exampleVerification",
                     "UpdateRequired", "NoUpdateRequired", "GeneratedUpdate", "FollowUp"):
            self.assertIn(term, mandatory)
        paths = sorted(ROOT.glob("templates/*.md")) + sorted(ROOT.glob("commands/*.md"))
        self.assertGreaterEqual(len(paths), 9)
        for path in paths:
            text = path.read_text(encoding="utf-8")
            self.assertEqual(text.count(START), 1, path)
            self.assertEqual(text.count(END), 1, path)
            self.assertIn(START + mandatory + END, text, path)
            if path.parent.name == "commands":
                self.assertEqual(text.count("{CORE_TEMPLATE}"), 1, path)

    def test_installed_checker_path(self):
        # DE: Spec Kit schreibt einen bloßen Skriptpfad in den Core-Ordner um.
        # EN: Spec Kit rewrites a bare script path into the core directory.
        installed = ".specify/presets/agent-parity-governance/scripts/check-documentation-parity.py"
        for name in ("commands/speckit.tasks.md", "templates/tasks-addendum.md",
                     "templates/agent-parity-checklist-template.md"):
            text = (ROOT / name).read_text(encoding="utf-8")
            self.assertIn(installed, text, name)
            self.assertNotIn("`scripts/check-documentation-parity.py`", text, name)
        self.assertTrue((ROOT / installed.split("agent-parity-governance/")[1]).is_file())

    def test_extensions_deviation_and_crlf(self):
        self.check(0, "PASS")

    def test_missing_surface(self):
        (self.root / "custom/instructions.md").unlink()
        self.check(1, "custom/instructions.md")

    def test_stale_guidance_template_and_command(self):
        for name in ("Agent.md", "plan.md", "agent/plan.md"):
            with self.subTest(name=name):
                original = (self.root / name).read_text(encoding="utf-8")
                self.put(name, original.replace("finalReview", "optionalReview"))
                self.check(1, name)
                self.put(name, original)

    def test_empty_and_duplicate_blocks(self):
        for invalid in ("No review here", self.rule + self.rule):
            self.put("Agent.md", invalid)
            self.check(1, "Agent.md")

    def test_stale_composition_and_unresolved_core(self):
        self.put("agent/plan.md", self.rule)
        self.check(1, "agent/plan.md")
        for name in ("agent/plan.md", "approved/plan.md"):
            self.put(name, self.rule + "\n{CORE_TEMPLATE}\n")
        self.check(1, "agent/plan.md")

    def test_missing_or_self_reference(self):
        self.rows[-1]["expected"] = "agent/plan.md"
        self.check(1, "expected")
        self.rows[-1]["expected"] = "approved/missing.md"
        self.check(1, "approved/missing.md")

    def test_template_changed_outside_review_block(self):
        self.put("plan.md", self.rule + "\nNew wrapper\n{CORE_TEMPLATE}\n")
        self.check(1, "plan.md")

    def test_undeclared_template(self):
        self.rows.pop(2)
        self.check(1, "template")

    def test_invalid_deviation(self):
        self.rows[1]["deviation"]["reason"] = " "
        self.check(1, "deviation")

    def test_invalid_inventory(self):
        self.rows.append(self.rows[0])
        self.check(1, "Agent.md")
        self.rows = [{"kind": "guidance", "path": "../outside.md"}]
        self.check(1, "../outside.md")
        self.rows = []
        self.check(1, "surfaces")


if __name__ == "__main__":
    unittest.main()
