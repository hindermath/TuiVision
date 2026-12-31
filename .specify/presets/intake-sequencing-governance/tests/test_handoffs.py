"""DE: Übergaben ohne Git oder Netzzugriff. EN: Offline dependency checks."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

VALIDATOR = Path(__file__).resolve().parents[1] / "scripts" / "validate-intake-series.py"


class Handoffs(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.manifest = self.root / "series.json"
        self.data = dict(schemaVersion="1.0", documentType="IntakeSeriesManifest",
                         seriesId="95c405ad-fa22-4da9-b9a0-04efaf5a2063", title="Inventory",
                         policy="default", status="Active", requireHandoffs=True,
                         orderedTargets=[], roots=["import.md"], dependencies=[])
        for name, state in [("import.md", "Completed"), ("export.md", "Eligible")]:
            raw = name.encode()
            (self.root / name).write_bytes(raw)
            self.data["orderedTargets"].append(dict(
                path=name, role="OrderedMember", status=state,
                normalizedSha256=hashlib.sha256(raw).hexdigest()))
        self.data["dependencies"].append({"from": "import.md", "to": "export.md",
                                         "kind": "HardCompletionGate", "binding": True})
        self.first, self.second = self.data["orderedTargets"]
        raw = b"sku,quantity\r\n32,2\r\n"
        (self.root / "goods.csv").write_bytes(raw)
        self.first.update(handoffPath="goods.csv", handoffSha256=hashlib.sha256(raw).hexdigest())

    def check_result(self, ok):
        self.manifest.write_text(json.dumps(self.data), encoding="utf-8")
        before = {p: p.read_bytes() for p in self.root.iterdir()}
        cmd = [sys.executable, str(VALIDATOR), "--kind", "manifest", "--file",
               str(self.manifest), "--repo", str(self.root), "--json"]
        result = subprocess.run(cmd, capture_output=True, text=True, check=False)
        self.assertEqual(result.returncode, 0 if ok else 2, result.stdout + result.stderr)
        if ok:
            self.assertEqual(json.loads(result.stdout)["eligible"], ["export.md"])
        else:
            self.assertIn("ISG010", result.stderr)
        self.assertEqual(before, {p: p.read_bytes() for p in self.root.iterdir()})

    def test_shared_contract(self):
        source = self.root / "shared.md"
        source.write_bytes(b"rules")
        key = hashlib.sha256(source.read_bytes()).hexdigest()
        self.data["sharedRequirements"] = dict(path=source.name, normalizedSha256=key)
        self.first["sharedRequirementsSha256"] = key
        self.check_result(False)
        self.second["sharedRequirementsSha256"] = key
        self.check_result(True)
        source.write_bytes(b"new")
        self.check_result(False)
        del self.data["sharedRequirements"]
        self.check_result(False)

    def test_bytes_and_resume(self):
        self.check_result(True)
        (self.root / "goods.csv").write_bytes(b"sku,quantity\n32,2\n")
        self.check_result(False)

    def test_legacy_and_missing(self):
        del self.first["handoffSha256"]
        self.check_result(False)
        del self.first["handoffPath"]
        self.check_result(False)
        del self.data["requireHandoffs"]
        self.check_result(True)

    def test_non_boolean_and_unfinished(self):
        self.data["requireHandoffs"] = "true"
        self.check_result(False)
        self.data["requireHandoffs"] = True
        self.second.update(handoffPath="other", handoffSha256="a" * 64)
        self.check_result(False)

    def test_invalid_binding(self):
        for path in ["../outside", "missing", "/tmp/file", "import.md", "export.md"]:
            with self.subTest(path=path):
                self.first["handoffPath"] = path
                if (self.root / path).name in ("import.md", "export.md"):
                    self.first["handoffSha256"] = hashlib.sha256(path.encode()).hexdigest()
                self.check_result(False)

    def test_skipped_predecessor(self):
        self.first = self.data["orderedTargets"][0]
        self.first["status"] = "Pending"
        self.second["status"] = "Completed"
        for field in ("handoffPath", "handoffSha256"):
            self.second[field] = self.first.pop(field)
        self.check_result(False)

    def test_linked_output(self):
        alias = self.root / "alias.csv"
        try:
            alias.symlink_to("goods.csv")
        except OSError:
            self.skipTest("symlink permission unavailable")
        self.first["handoffPath"] = alias.name
        self.check_result(False)

    def test_filesystem_root_is_not_a_project(self):
        import runpy
        core = runpy.run_path(str(VALIDATOR))
        with self.assertRaises(core["ValidationError"]):
            core["open_output"](Path(self.root.anchor), "fixture.csv")

    def test_hardlinked_output(self):
        try:
            (self.root / "other.csv").hardlink_to(self.root / "goods.csv")
        except OSError:
            self.skipTest("hard links unavailable")
        self.check_result(False)

    def test_reused_evidence(self):
        self.second.update(status="Completed", handoffPath=self.first["handoffPath"],
                           handoffSha256=self.first["handoffSha256"])
        self.check_result(False)


if __name__ == "__main__":
    unittest.main()
