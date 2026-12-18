"""Contract consumed by Autonomous Run Governance, independent of user settings."""
import json
import os
import shutil
import subprocess
import tempfile
import uuid
from pathlib import Path
import unittest


class RoutingTests(unittest.TestCase):
    def test_complete_fail_closed_catalog(self):
        root = Path(__file__).resolve().parents[1]
        catalog = json.loads((root / "model-routing.json").read_text(encoding="utf-8"))
        self.assertEqual(catalog["schemaVersion"], "1.0")
        self.assertEqual(catalog["presetId"], "constitution-governance")
        self.assertEqual(catalog["fallbackPolicy"], "fail-closed")
        self.assertEqual(catalog["defaultRole"], "frontier-reasoning")
        self.assertEqual(catalog["commands"], {
            "speckit.constitution-create": "frontier-reasoning",
            "speckit.constitution-review": "frontier-reasoning",
            "speckit.constitution-update": "frontier-reasoning",
            "speckit.constitution-status": "script-only",
        })

    @unittest.skipUnless(os.environ.get("CONSTITUTION_PROFILE_ROOT"), "requires installed 15-preset profile")
    def test_installed_profile_with_real_runner(self):
        # Use the installed consumer with a disposable copy of catalog data only.
        installed = Path.cwd() / ".specify" / "presets"
        self.assertEqual(os.environ["CONSTITUTION_PROFILE_ROOT"], str(installed))
        self.assertEqual(installed.resolve(strict=True), installed)
        catalogs = list(installed.glob("*/model-routing.json"))
        self.assertEqual(len(catalogs), 15)
        runner = installed / "autonomous-run-governance/scripts/invoke-autonomous-model-phase.ps1"
        candidate = Path(__file__).resolve().parents[1] / "model-routing.json"
        with tempfile.TemporaryDirectory() as work:
            root = Path(work)
            data = root / "catalog"
            for source in catalogs:
                folder = data / source.parent.name
                folder.mkdir(parents=True)
                shutil.copyfile(source, folder / source.name)
            target = data / "constitution-governance/model-routing.json"
            self.assertTrue(target.exists())
            catalog = json.loads(candidate.read_text(encoding="utf-8"))
            phases = [
                dict(phaseId=name.split("-")[-1], command=name, routingRole=role,
                     status="Pending", expectedTasks=1, expectedPayloadPath="specs/test/output.md")
                for name, role in catalog["commands"].items()
            ]
            state = root / "specs/test/state.json"
            state.parent.mkdir(parents=True)
            state.write_text(json.dumps(dict(
                runId=str(uuid.uuid4()), status="Active",
                routing=dict(policy="balanced-v1", fallbackPolicy="fail-closed", phases=phases),
            )), encoding="utf-8")
            for missing in (None, "presetId", "fallbackPolicy", "defaultRole"):
                with self.subTest(missing=missing):
                    test_data = catalog.copy()
                    if missing:
                        del test_data[missing]
                    target.write_text(json.dumps(test_data), encoding="utf-8")
                    result = subprocess.run(
                        ["pwsh", "-NoProfile", "-File", str(runner), "-Action", "Status",
                         "-State", str(state), "-RoutingRoot", str(data)],
                        capture_output=True, text=True, timeout=45,
                    )
                    if missing:
                        self.assertNotEqual(result.returncode, 0)
                        self.assertIn(missing, result.stderr)
                    else:
                        self.assertEqual(result.returncode, 0, result.stderr)
                        self.assertEqual(len(json.loads(result.stdout)["phases"]), 4)
