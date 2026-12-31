import hashlib
import importlib.util
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

ENGINE = Path(__file__).resolve().parents[1] / "scripts" / "constitution_governance.py"


class ConstitutionTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(dir="/private/tmp" if sys.platform == "darwin" else None)
        self.addCleanup(self.temp.cleanup)
        if os.name == "nt":
            operator = subprocess.check_output(["whoami"], text=True).strip()
            subprocess.run(["icacls", self.temp.name, "/inheritance:r", "/grant:r",
                            f"{operator}:(OI)(CI)F", "*S-1-5-18:(OI)(CI)F",
                            "*S-1-5-32-544:(OI)(CI)F"],
                           check=True, capture_output=True, text=True)
        self.repo = Path(self.temp.name) / "repo"
        self.repo.mkdir()
        (self.repo / ".specify" / "memory").mkdir(parents=True)
        self.level0_root = None
        self.workspace_root = Path(self.temp.name)
        self.candidate = Path(self.temp.name) / "candidate.md"
        self.candidate.write_text(
            "# Example Constitution\n\n## Principles\n\n### I. Integrity\n\n"
            "The project MUST validate input because invalid data causes harm.\n\n"
            "## Governance\n\nAmendments require human review.\n\n"
            "**Version**: 0.1.0 | **Ratified**: 2026-12-12 | **Last Amended**: 2026-12-12\n",
            encoding="utf-8",
        )
        self.context = Path(self.temp.name) / "context.json"
        self.context.write_text(json.dumps({
            "schemaVersion": "1.0", "level": 0, "repositoryMode": "ManagedHierarchy",
            "projectName": "Example", "purpose": "Test", "audience": "Developers",
            "ratified": "2026-12-12", "projectFacts": {}
        }), encoding="utf-8")

    def run_engine(self, operation, *extra):
        if "--apply" in extra and "--approved-preview-sha256" not in extra:
            preview = list(extra)
            preview.remove("--apply")
            for flag in ("--approved-sha256", "--expected-sha256"):
                if flag in preview:
                    offset = preview.index(flag)
                    del preview[offset:offset + 2]
            _, preview_json = self.run_engine(operation, *preview)
            if "approvalSha256" in preview_json:
                extra += ("--approved-preview-sha256", preview_json["approvalSha256"])
        trusted = (["--level0-root", str(self.level0_root),
                    "--workspace-root", str(self.workspace_root)] if self.level0_root else [])
        proc = subprocess.run([sys.executable, str(ENGINE), operation,
            "--repo", str(self.repo), "--context", str(self.context), *trusted, *extra],
            text=True, capture_output=True)
        if not proc.stdout:
            self.fail(f"validator emitted no JSON: {proc.stderr}")
        return proc, json.loads(proc.stdout)

    def make_parent(self, level=1):
        parent_dir = Path(self.temp.name) / "parent-repo"
        parent_dir.mkdir()
        parent = parent_dir / "constitution.md"
        parent.write_bytes(self.candidate.read_bytes())
        subprocess.run(["git", "init", "-q", "-b", "main", str(parent_dir)], check=True)
        subprocess.run(["git", "-C", str(parent_dir), "remote", "add", "origin",
                        "https://example.invalid/parent.git"], check=True)
        if level == 1:
            self.level0_root = parent_dir
        else:
            self.level0_root = Path(self.temp.name) / "level0"
            self.level0_root.mkdir()
            subprocess.run(["git", "init", "-q", "-b", "main", str(self.level0_root)], check=True)
            self.repo = parent_dir / "repo"
            self.repo.mkdir()
            (self.repo / ".specify/memory").mkdir(parents=True)
        subprocess.run(["git", "init", "-q", "-b", "main", str(self.repo)], check=True)
        subprocess.run(["git", "-C", str(self.repo), "remote", "add", "origin",
                        "https://example.invalid/child.git"], check=True)
        rows = [{"id": "child", "level": level, "path":
                 "repo" if level == 1 else "parent-repo/repo", "active": True,
                 "remote": "https://example.invalid/child.git"}]
        if level == 2:
            rows.insert(0, {"id": "parent", "level": 1, "path": "parent-repo",
                            "active": True, "remote": "https://example.invalid/parent.git"})
        registry = self.level0_root / "scripts/config/agentic-workspace-fleet.json"
        registry.parent.mkdir(parents=True)
        registry.write_text(json.dumps({"targets": rows}), encoding="utf-8")
        subprocess.run(["git", "-C", str(self.level0_root), "add",
                        "scripts/config/agentic-workspace-fleet.json"], check=True)
        subprocess.run(["git", "-C", str(self.level0_root), "-c", "user.name=Test",
                        "-c", "user.email=test@example.invalid", "commit", "-qm", "registry"], check=True)
        subprocess.run(["git", "-C", str(parent_dir), "add", "constitution.md"], check=True)
        subprocess.run(["git", "-C", str(parent_dir), "-c", "user.name=Test",
                        "-c", "user.email=test@example.invalid", "commit", "-qm", "parent"], check=True)
        commit = subprocess.run(["git", "-C", str(parent_dir), "rev-parse", "HEAD"],
                                check=True, text=True, capture_output=True).stdout.strip()
        return parent, commit

    def commit_pair(self, data):
        for name in ("constitution.md", ".specify/memory/constitution.md"):
            (self.repo / name).write_bytes(data)
        subprocess.run(["git", "-C", str(self.repo), "-c", "core.autocrlf=false", "add", "constitution.md",
                        ".specify/memory/constitution.md"], check=True)
        subprocess.run(["git", "-C", str(self.repo), "-c", "user.name=Test",
                        "-c", "user.email=test@example.invalid", "commit", "-qm", "test pair"], check=True)

    def prepare_legacy(self):
        parent, commit = self.make_parent(level=2)
        ctx = json.loads(self.context.read_text())
        ctx.update(level=2, parent={"path": str(parent),
                   "sha256": hashlib.sha256(parent.read_bytes()).hexdigest(), "commit": commit},
                   projectFacts={key: "Evidence" for key in (
                       "runtime", "build", "test", "documentationAndA11y", "security", "agentSurfaces")})
        self.context.write_text(json.dumps(ctx))
        # Old project predates the parent rule, but has its own mandatory rule.
        legacy = self.candidate.read_bytes().replace(b"validate input", b"retain local checks")
        self.commit_pair(legacy)
        self.candidate.write_bytes(self.candidate.read_bytes().replace(b"0.1.0", b"0.2.0").replace(
            b"## Governance", b"The project MUST retain local checks because invalid data causes harm.\n\n## Governance"))
        self.legacy = legacy
        return ("--adopt-legacy", "--expected-sha256", hashlib.sha256(legacy).hexdigest(),
                "--candidate", str(self.candidate))

    def test_adoption_requires_registered_level_two_and_full_history(self):
        args = self.prepare_legacy()
        original = self.context.read_bytes()
        ctx = json.loads(original)
        ctx["level"] = 0
        del ctx["parent"]
        self.context.write_text(json.dumps(ctx))
        self.assertIn("registered Level 2", self.run_engine("update", *args)[1]["issues"][0])
        self.context.write_bytes(original)
        head = subprocess.check_output(["git", "-C", str(self.repo), "rev-parse", "HEAD"])
        (self.repo / ".git/shallow").write_bytes(head)
        self.assertIn("full local history", self.run_engine("update", *args)[1]["issues"][0])

    def test_explicit_legacy_preview_apply_status(self):
        args = self.prepare_legacy()
        for op in ("create", "status", "review"):
            self.assertEqual(self.run_engine(op, *args)[1]["result"], "Blocked")
        self.assertEqual(self.run_engine("update", *args[3:])[1]["result"], "NeedsClarification")
        self.assertEqual(self.run_engine("update", args[0], *args[3:])[1]["result"], "Blocked")
        _, preview = self.run_engine("update", *args)
        self.assertEqual(preview["result"], "Pass", preview)
        self.assertEqual(preview["operation"], "AdoptLegacy")
        self.assertEqual(preview["changedPaths"], [])
        self.assertEqual((self.repo / "constitution.md").read_bytes(), self.legacy)
        apply = (*args, "--apply", "--approved-sha256", preview["candidateSha256"],
                 "--approved-preview-sha256", preview["approvalSha256"])
        for index in (2, 7, 9):
            bad = list(apply)
            bad[index] = "0" * 64
            self.assertEqual(self.run_engine("update", *bad)[1]["result"], "Blocked")
        _, result = self.run_engine("update", *apply)
        self.assertEqual(result["result"], "Pass", result)
        self.assertEqual(result["changedPaths"],
                         ["constitution.md", str(Path(".specify/memory/constitution.md"))])
        self.assertEqual(self.run_engine("status")[1]["result"], "Pass")
        self.assertEqual(self.run_engine("review")[1]["result"], "Pass")
        self.assertEqual(self.run_engine("update", *apply)[1]["result"], "Blocked")
        self.commit_pair((self.repo / "constitution.md").read_bytes())
        _, reject = self.run_engine("update", *args[:2], result["rootSha256"], *args[3:])
        self.assertIn("existing provenance", reject["issues"][0])
        self.commit_pair(self.legacy)
        _, reject = self.run_engine("update", *args)
        self.assertIn("prior provenance", reject["issues"][0])

    def test_adoption_retains_local_and_inherited_rules_and_version_gate(self):
        args = self.prepare_legacy()
        original = self.candidate.read_bytes()
        for token, issue in [(b"retain local checks", "existing MUST"),
                             (b"validate input", "inherited MUST"), (b"0.2.0", "version must increase")]:
            self.candidate.write_bytes(original.replace(token, b"0.1.0"))
            _, reject = self.run_engine("update", *args)
            self.assertIn(issue, reject["issues"][0])
        self.candidate.write_bytes(original)
        addendum = self.repo / ".specify/presets/extra"
        (addendum / "templates").mkdir(parents=True)
        (addendum / "preset.yml").write_text(
            'provides:\n  templates:\n    - type: "template"\n'
            '      name: "constitution-template"\n      file: "templates/addendum.md"\n')
        (addendum / "templates/addendum.md").write_text("Agents MUST respect local decisions.\n")
        _, reject = self.run_engine("update", *args)
        self.assertIn("MUST rules from extra", reject["issues"][0])

    def test_adoption_rejects_mismatched_pair_uncommitted_source_and_replayed_preview(self):
        args = self.prepare_legacy()
        _, preview = self.run_engine("update", *args)
        changed = self.legacy + b"\nNew line\n"
        (self.repo / "constitution.md").write_bytes(changed)
        self.assertIn("mirrors differ", self.run_engine("update", *args)[1]["issues"][0])
        (self.repo / ".specify/memory/constitution.md").write_bytes(changed)
        _, result = self.run_engine("update", *args[:2], hashlib.sha256(changed).hexdigest(), *args[3:])
        self.assertIn("committed source", result["issues"][0])
        self.commit_pair(changed)
        self.commit_pair(self.legacy)
        _, result = self.run_engine("update", *args, "--apply", "--approved-sha256", preview["candidateSha256"],
                                    "--approved-preview-sha256", preview["approvalSha256"])
        self.assertIn("preview binding", result["issues"][0])
        self.assertEqual((self.repo / "constitution.md").read_bytes(), self.legacy)


    def test_create_preview_is_read_only_then_creates_pair(self):
        args = ("--candidate", str(self.candidate))
        before = sorted(str(p.relative_to(self.repo)) for p in self.repo.rglob("*"))
        p, j = self.run_engine("create", *args)
        self.assertEqual((p.returncode, j["result"]), (0, "Pass"), j)
        self.assertEqual(before, sorted(str(p.relative_to(self.repo)) for p in self.repo.rglob("*")))
        sha = hashlib.sha256(self.candidate.read_bytes()).hexdigest()
        p, j = self.run_engine("create", *args, "--apply", "--approved-sha256", sha)
        self.assertEqual((p.returncode, j["result"]), (0, "Pass"), p.stderr)
        self.assertEqual((self.repo / "constitution.md").read_bytes(),
                         (self.repo / ".specify/memory/constitution.md").read_bytes())
        p, j = self.run_engine("status")
        self.assertEqual((p.returncode, j["result"]), (0, "Pass"), p.stderr)

    def test_existing_one_or_two_files_blocks_create(self):
        (self.repo / "constitution.md").write_bytes(self.candidate.read_bytes())
        p, j = self.run_engine("create", "--candidate", str(self.candidate))
        self.assertEqual(j["result"], "Blocked")
        p, j = self.run_engine("status")
        self.assertEqual(j["result"], "NeedsClarification", j)

    def test_different_mirrors_and_interrupted_operation_are_detected(self):
        (self.repo / "constitution.md").write_bytes(self.candidate.read_bytes())
        (self.repo / ".specify/memory/constitution.md").write_text("different")
        _, j = self.run_engine("review")
        self.assertEqual(j["result"], "NeedsClarification")
        (self.repo / "constitution.md").unlink()
        (self.repo / ".specify/memory/constitution.md").unlink()
        (self.repo / ".specify/.constitution-governance.lock").mkdir()
        sha = hashlib.sha256(self.candidate.read_bytes()).hexdigest()
        _, j = self.run_engine("create", "--candidate", str(self.candidate),
                               "--apply", "--approved-sha256", sha)
        self.assertEqual(j["result"], "NeedsClarification")
        self.assertFalse((self.repo / "constitution.md").exists())

    def test_second_replace_failure_rolls_back_first_file(self):
        spec = importlib.util.spec_from_file_location("constitution_governance", ENGINE)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        replace = module.os.replace
        stage_replacements = 0

        def fail_second(source, target, **kwargs):
            nonlocal stage_replacements
            if ".constitution-governance-" in str(source):
                stage_replacements += 1
                if stage_replacements == 2:
                    raise OSError("simulated second replacement failure")
            return replace(source, target, **kwargs)

        with mock.patch.object(module.os, "replace", side_effect=fail_second):
            with self.assertRaises(OSError):
                module.apply_pair(self.repo, b"complete\n", (None, None),
                                  expected_identity=module._repository_identity(self.repo))
        self.assertFalse((self.repo / "constitution.md").exists())
        self.assertFalse((self.repo / ".specify/memory/constitution.md").exists())
        self.assertFalse((self.repo / ".specify/.constitution-governance.lock").exists())

    @unittest.skipIf(os.name == "nt", "POSIX directory-descriptor race fixture")
    def test_memory_directory_swap_cannot_write_outside_repository(self):
        spec = importlib.util.spec_from_file_location("constitution_governance", ENGINE)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        external = Path(self.temp.name) / "external"
        external.mkdir()
        (external / "constitution.md").write_text("external remains")
        memory = self.repo / ".specify/memory"
        moved = self.repo / ".specify/moved-memory"
        replace = module.os.replace
        stage_replacements = 0

        def swap_before_second(source, target, **kwargs):
            nonlocal stage_replacements
            if ".constitution-governance-" in str(source):
                stage_replacements += 1
                if stage_replacements == 2:
                    memory.rename(moved)
                    memory.symlink_to(external, target_is_directory=True)
            return replace(source, target, **kwargs)

        with mock.patch.object(module.os, "replace", side_effect=swap_before_second):
            with self.assertRaises(module.Rejected):
                module.apply_pair(self.repo, b"complete\n", (None, None))
        self.assertEqual((external / "constitution.md").read_text(), "external remains")
        self.assertFalse((self.repo / "constitution.md").exists())
        self.assertFalse((moved / "constitution.md").exists())

    @unittest.skipIf(os.name == "nt", "POSIX repository identity fixture")
    def test_apply_rejects_another_repository_inode(self):
        spec = importlib.util.spec_from_file_location("constitution_governance", ENGINE)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        approved_identity = module._repository_identity(self.repo)
        other = Path(self.temp.name) / "other"
        (other / ".specify/memory").mkdir(parents=True)
        with self.assertRaises(module.Rejected):
            module.apply_pair(other, b"complete\n", (None, None),
                              expected_identity=approved_identity)
        self.assertFalse((other / "constitution.md").exists())

    def test_charter_blocks_create(self):
        (self.repo / ".specify/charter").mkdir()
        (self.repo / ".specify/charter/config.yml").write_text("registry: .charter\n")
        p, j = self.run_engine("create", "--candidate", str(self.candidate))
        self.assertEqual(j["result"], "NeedsClarification")

    def test_hash_and_symlink_are_rejected(self):
        p, j = self.run_engine("create", "--candidate", str(self.candidate),
            "--apply", "--approved-sha256", "0" * 64)
        self.assertEqual(j["result"], "Blocked")
        outside = Path(self.temp.name) / "outside"
        outside.write_text("untouched")
        (self.repo / "constitution.md").symlink_to(outside)
        p, j = self.run_engine("status")
        self.assertEqual(j["result"], "Blocked")
        self.assertEqual(outside.read_text(), "untouched")

    def test_parent_binding_and_update_precondition(self):
        parent, commit = self.make_parent()
        data = json.loads(self.context.read_text())
        data["level"] = 1
        data["parent"] = {"path": str(parent),
            "sha256": hashlib.sha256(parent.read_bytes()).hexdigest(), "commit": commit}
        self.context.write_text(json.dumps(data))
        p, j = self.run_engine("create", "--candidate", str(self.candidate))
        self.assertEqual(j["result"], "Pass", j)
        data["parent"]["sha256"] = "0" * 64
        self.context.write_text(json.dumps(data))
        p, j = self.run_engine("create", "--candidate", str(self.candidate))
        self.assertEqual(j["result"], "Blocked")

    def test_update_requires_old_hash_and_increasing_version(self):
        old = hashlib.sha256(self.candidate.read_bytes()).hexdigest()
        p, j = self.run_engine("create", "--candidate", str(self.candidate),
            "--apply", "--approved-sha256", old)
        self.assertEqual(j["result"], "Pass", p.stderr)
        current = j["rootSha256"]
        self.candidate.write_text(self.candidate.read_text().replace("0.1.0", "0.1.2"))
        new = hashlib.sha256(self.candidate.read_bytes()).hexdigest()
        p, j = self.run_engine("update", "--candidate", str(self.candidate),
            "--apply", "--approved-sha256", new, "--expected-sha256", "0" * 64)
        self.assertEqual(j["result"], "Blocked")
        p, j = self.run_engine("update", "--candidate", str(self.candidate),
            "--apply", "--approved-sha256", new, "--expected-sha256", current)
        self.assertEqual(j["result"], "Pass", p.stderr)

    def test_parent_must_rule_is_inherited(self):
        parent, commit = self.make_parent()
        data = json.loads(self.context.read_text())
        data["level"] = 1
        data["parent"] = {"path": str(parent),
            "sha256": hashlib.sha256(parent.read_bytes()).hexdigest(), "commit": commit}
        self.context.write_text(json.dumps(data))
        self.candidate.write_text(self.candidate.read_text().replace("MUST", "SHOULD"))
        p, j = self.run_engine("create", "--candidate", str(self.candidate))
        self.assertEqual(j["result"], "NeedsClarification", j)

    def test_candidate_uses_bound_parent_rules_without_rereading_path(self):
        spec = importlib.util.spec_from_file_location("constitution_governance", ENGINE)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        strong = "The project MUST preserve the bound parent rule."
        ctx = {"level": 1, "ratified": "2026-12-12", "_parentMustRules": [strong], "addenda": []}
        with mock.patch.object(module, "safe_file", side_effect=AssertionError("parent reread")):
            with self.assertRaises(module.Rejected) as rejected:
                module.validate_candidate(self.candidate.read_bytes(), ctx)
        self.assertIn("omits inherited MUST", str(rejected.exception))

    def test_inactive_markdown_cannot_satisfy_structure_or_required_rules(self):
        original = self.candidate.read_text()
        version = "**Version**: 0.1.0 | **Ratified**: 2026-12-12 | **Last Amended**: 2026-12-12"
        self.candidate.write_text(original.replace(version, "<!-- " + version + " -->"))
        _, result = self.run_engine("create", "--candidate", str(self.candidate))
        self.assertEqual(result["result"], "Blocked", result)
        self.candidate.write_text(original)
        rule = "The project MUST preserve the installed rule."
        preset = self.repo / ".specify/presets/example"
        (preset / "templates").mkdir(parents=True)
        (preset / "preset.yml").write_text(
            'provides:\n  templates:\n    - type: "template"\n'
            '      name: "constitution-template"\n      file: "templates/addendum.md"\n')
        (preset / "templates/addendum.md").write_text("## Rules\n\n" + rule + "\n")
        for wrapper in ("~~~\n" + rule + "\n~~~\n", "    " + rule + "\n", "> " + rule + "\n",
                        "> A quote\n" + rule + "\n", "<script\n" + rule + "\n</script>\n",
                        "`\n" + rule + "\n`\n"):
            self.candidate.write_text(original + "\n" + wrapper)
            _, result = self.run_engine("create", "--candidate", str(self.candidate))
            self.assertEqual(result["result"], "NeedsClarification", result)

    def test_indented_list_continuation_must_is_not_silently_dropped(self):
        spec = importlib.util.spec_from_file_location("constitution_governance", ENGINE)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        with self.assertRaises(module.Rejected):
            module.normative_must_rules(b"1. Requirement\n    The project MUST preserve it.\n")

    def test_encoded_or_nested_inherited_rule_requires_clarification(self):
        spec = importlib.util.spec_from_file_location("constitution_governance", ENGINE)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        for source in (b"M&#85;ST retain approvals\n", b"M**U**ST retain approvals\n",
                       b"- ~~~\n  MUST retain approvals\n  ~~~\n",
                       b"1. ```\n   MUST retain approvals\n   ```\n"):
            with self.subTest(source=source), self.assertRaises(module.Rejected):
                module.normative_must_rules(source)

    def test_reference_and_inline_code_cannot_supply_required_rules_or_structure(self):
        spec = importlib.util.spec_from_file_location("constitution_governance", ENGINE)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        for source in (b"[rule]: /reference\n  \"The project MUST retain approvals.\"\n",
                       b"The project M[U](/glossary)ST retain approvals.\n",
                       b"The project M`U`ST retain approvals.\n",
                       b"[label](/reference \"\nThe project MUST retain approvals.\n\")\n",
                       b" \tThe project MUST retain approvals.\n",
                       b"Policy <!--> The project MUST retain approvals. -->\n",
                       b"Policy <!---> The project MUST retain approvals. -->\n",
                       b"- <script\n  The project MUST retain approvals.\n",
                       b"`## Governance`\n", b"`### I. Integrity`\n"):
            with self.subTest(source=source), self.assertRaises(module.Rejected):
                module.active_markdown_lines(source)

    @unittest.skipIf(os.name == "nt", "POSIX trusted-root fixture")
    def test_selected_trust_root_rejects_replaceable_ancestor(self):
        spec = importlib.util.spec_from_file_location("constitution_governance", ENGINE)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        trusted = module.trusted_root_identity(self.repo)
        self.assertEqual(len(trusted), 2)
        shared = Path(self.temp.name) / "shared"
        shared.mkdir(mode=0o777)
        shared.chmod(0o777)
        child = shared / "selected"
        child.mkdir()
        with self.assertRaises(module.Rejected):
            module.trusted_root_identity(child)

    def test_strikethrough_and_oversized_lines_fail_closed(self):
        spec = importlib.util.spec_from_file_location("constitution_governance", ENGINE)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        for source in (b"~~ The project MUST verify signatures. ~~\n",
                       b"~~The project MUST verify signatures.~~\n",
                       b"`" * 8193 + b"MUST\n"):
            with self.subTest(source=source[:60]), self.assertRaises(module.Rejected):
                module.normative_must_rules(source)

    def test_invalid_backtick_fence_cannot_hide_inherited_rule(self):
        spec = importlib.util.spec_from_file_location("constitution_governance", ENGINE)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        rule = b"The project MUST verify signatures.\n"
        with self.assertRaises(module.Rejected):
            module.normative_must_rules(b"```a```\n" + rule + b"```\n")
        self.assertEqual(module.normative_must_rules(b"```python\n" + rule + b"```\n"), [])
        self.assertEqual(module.normative_must_rules(b"~~~python\n" + rule + b"~~~\n"), [])

    @unittest.skipUnless(os.name == "nt", "Windows executable search fixture")
    def test_repository_git_executable_is_never_searched(self):
        spec = importlib.util.spec_from_file_location("constitution_governance", ENGINE)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        subprocess.run(["git", "init", "-q", "-b", "main", str(self.repo)], check=True)
        (self.repo / "git.exe").write_bytes(b"not an executable")
        with mock.patch.dict(os.environ, {"PATH": str(self.repo) + os.pathsep + os.environ["PATH"]}):
            self.assertEqual(module.git_value(self.repo, "rev-parse", "--is-inside-work-tree"), "true")

    @unittest.skipIf(os.name == "nt", "POSIX executable search fixture")
    def test_posix_git_ignores_repository_path_entry(self):
        spec = importlib.util.spec_from_file_location("constitution_governance", ENGINE)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        subprocess.run(["/usr/bin/git", "init", "-q", "-b", "main", str(self.repo)], check=True)
        probe = self.repo / "git"
        probe.write_text("#!/bin/sh\nexit 99\n")
        probe.chmod(0o755)
        with mock.patch.dict(os.environ, {"PATH": str(self.repo) + os.pathsep + os.environ["PATH"]}):
            self.assertEqual(module.git_value(self.repo, "rev-parse", "--is-inside-work-tree"), "true")

    @unittest.skipUnless(os.name == "nt", "Windows pinned-root fixture")
    def test_windows_validation_holds_repository_against_rename(self):
        spec = importlib.util.spec_from_file_location("constitution_governance", ENGINE)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        handles = module._pin_windows_validation_roots(self.repo, self.context, None, None)
        try:
            with self.assertRaises(OSError):
                self.repo.rename(Path(self.temp.name) / "moved-repo")
        finally:
            for handle in reversed(handles):
                module._close_windows_handle(handle)

    @unittest.skipIf(os.name == "nt", "POSIX directory-descriptor output fixture")
    def test_release_sbom_writer_rejects_symlink_and_existing_file(self):
        builder_path = ENGINE.parent / "build_release_evidence.py"
        spec = importlib.util.spec_from_file_location("release_builder", builder_path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        outside = Path(self.temp.name) / "outside"
        outside.mkdir()
        (self.repo / "dist").symlink_to(outside, target_is_directory=True)
        with mock.patch.object(module, "ROOT", self.repo), self.assertRaises(OSError):
            module.write_sbom(b"safe\n")
        self.assertEqual(list(outside.iterdir()), [])
        (self.repo / "dist").unlink()
        with mock.patch.object(module, "ROOT", self.repo):
            module.write_sbom(b"safe\n")
            with self.assertRaises(FileExistsError):
                module.write_sbom(b"replacement\n")
        output = self.repo / "dist/constitution-governance-v0.2.2.spdx.json"
        self.assertEqual(output.read_bytes(), b"safe\n")
        self.assertEqual(output.stat().st_mode & 0o777, 0o600)

    def test_indented_manifest_root_cannot_hide_addendum(self):
        spec = importlib.util.spec_from_file_location("constitution_governance", ENGINE)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        manifest = (b"  provides:\n    templates:\n      - type: template\n"
                    b"        name: constitution-template\n        file: templates/addendum.md\n")
        with self.assertRaises(module.Rejected):
            module.manifest_templates(manifest)

    @unittest.skipUnless(os.name == "nt", "Windows file identity fixture")
    def test_windows_approval_binds_repository_object(self):
        spec = importlib.util.spec_from_file_location("constitution_governance", ENGINE)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        original = module._repository_identity(self.repo)
        replacement = Path(self.temp.name) / "replacement"
        shutil.copytree(self.repo, replacement)
        self.assertNotEqual(original, module._repository_identity(replacement))

    def test_external_level_two_requires_facts_and_parent(self):
        parent, commit = self.make_parent(level=2)
        data = json.loads(self.context.read_text())
        data.update(level=2, repositoryMode="ExternalRegistered", externalKind="Manual", parent={
            "path": str(parent), "sha256": hashlib.sha256(parent.read_bytes()).hexdigest(),
            "commit": commit})
        self.context.write_text(json.dumps(data))
        _, j = self.run_engine("create", "--candidate", str(self.candidate))
        self.assertEqual(j["result"], "NeedsClarification", j)
        data["projectFacts"] = {key: "Explicit project evidence" for key in (
            "runtime", "build", "test", "documentationAndA11y", "security", "agentSurfaces")}
        self.context.write_text(json.dumps(data))
        _, j = self.run_engine("create", "--candidate", str(self.candidate))
        self.assertEqual(j["result"], "Pass", j)

    def local_fixture(self, level=2):
        parent, commit = self.make_parent(level)
        for repo in [self.repo] + ([parent.parent] if level == 2 else []):
            subprocess.run(["git", "-C", str(repo), "remote", "remove", "origin"], check=True)
        self.registry = self.level0_root / "scripts/config/agentic-workspace-fleet.json"
        data = json.loads(self.context.read_text())
        data.update(level=level, repositoryMode="LocalRegistered", repositoryId="child",
                    parent={"path": str(parent), "sha256": hashlib.sha256(parent.read_bytes()).hexdigest(),
                            "commit": commit}, projectFacts={key: "Evidence" for key in (
                        "runtime", "build", "test", "documentationAndA11y", "security", "agentSurfaces")})
        self.context.write_text(json.dumps(data))
        rows = json.loads(self.registry.read_text())["targets"]
        for row in rows:
            del row["remote"]
            row["registrationMode"] = "LocalRegistered"
        self.record_local(rows)
        return rows

    def record_local(self, rows):
        self.registry.write_text(json.dumps({"targets": rows}))
        git = ["git", "-C", str(self.level0_root)]
        subprocess.run(git + ["-c", "user.name=Test", "-c", "user.email=test@example.invalid",
                              "commit", "-qam", "register"], check=True)
        data = json.loads(self.context.read_text())
        data["registryCommit"] = subprocess.check_output(git + ["rev-parse", "HEAD"], text=True).strip()
        if data["level"] == 1:
            data["parent"]["commit"] = data["registryCommit"]
        self.context.write_text(json.dumps(data))

    def test_local_prepared_level_one(self):
        self.local_fixture(1)
        args = ["--candidate", str(self.candidate)]
        self.assertEqual(self.run_engine("create", *args)[1]["result"], "NeedsClarification")
        result = self.run_engine("create", "--local-registered", *args)[1]
        self.assertEqual(result["result"], "Pass", result)
        self.assertIsNone(result["registration"]["validatedOrigin"])

    def test_local_manual_create_review_both_shells(self):
        self.local_fixture()
        args = ["--candidate", str(self.candidate), "--local-registered"]
        preview = self.run_engine("create", *args)[1]
        self.assertEqual(preview["result"], "Pass", preview)
        applied = self.run_engine("create", *args, "--apply", "--approved-sha256", preview["candidateSha256"],
                                  "--approved-preview-sha256", preview["approvalSha256"])[1]
        self.assertEqual(applied["result"], "Pass", applied)
        for command, suffix in [(["bash"], "sh"), (["pwsh", "-NoProfile", "-File"], "ps1")]:
            if not shutil.which(command[0]) or (os.name == "nt" and suffix == "sh"):
                continue
            result = subprocess.run([*command, str(ENGINE.with_name("constitution-governance." + suffix)),
                "status", "--repo", str(self.repo), "--context", str(self.context), "--level0-root",
                str(self.level0_root), "--workspace-root", str(self.workspace_root), "--local-registered"],
                text=True, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_local_ambiguous_missing_or_mixed_registration(self):
        parent, child = self.local_fixture()
        for rows in ([parent], [parent, child, dict(child, id="other")],
                     [parent, child, dict(child, path="elsewhere")], [parent, dict(child, id="other")],
                     [parent, dict(child, remote="https://example.invalid/origin")],
                     [dict(parent, path="somewhere"), child], [dict(parent, registrationMode=""), child]):
            with self.subTest(rows=rows):
                self.record_local(rows)
                result = self.run_engine("create", "--local-registered", "--candidate", str(self.candidate))[1]
                self.assertEqual(result["result"], "NeedsClarification", result)

    def test_local_registry_pin_and_parent_changes_before_apply(self):
        rows = self.local_fixture()
        args = ["--candidate", str(self.candidate), "--local-registered"]
        preview = self.run_engine("create", *args)[1]
        self.assertEqual(preview["result"], "Pass", preview)
        apply = [*args, "--apply", "--approved-sha256", preview["candidateSha256"],
                 "--approved-preview-sha256", preview["approvalSha256"]]
        parent = self.repo.parent / "constitution.md"
        original = parent.read_bytes()
        parent.write_bytes(original + b"\n")
        self.assertNotEqual(self.run_engine("create", *apply)[1]["result"], "Pass")
        parent.write_bytes(original)
        prior = self.context.read_bytes()
        rows[-1]["revision"] = "new"
        self.record_local(rows)
        updated = self.context.read_bytes()
        self.context.write_bytes(prior)
        self.assertEqual(self.run_engine("create", *args)[1]["result"], "NeedsClarification")
        self.context.write_bytes(updated)
        self.assertNotEqual(self.run_engine("create", *apply)[1]["result"], "Pass")
        self.assertFalse((self.repo / "constitution.md").exists())

    def test_local_rejects_fork_or_any_remote(self):
        self.local_fixture()
        args = ["--local-registered", "--candidate", str(self.candidate)]
        data = json.loads(self.context.read_text())
        self.context.write_text(json.dumps(dict(data, externalKind="Fork")))
        self.assertEqual(self.run_engine("create", *args)[1]["result"], "NeedsClarification")
        self.context.write_text(json.dumps(data))
        subprocess.run(["git", "-C", str(self.repo), "remote", "add", "other",
                        "https://example.invalid/local.git"], check=True)
        self.assertEqual(self.run_engine("create", *args)[1]["result"], "NeedsClarification")

    def test_external_fork_requires_registered_origin_and_upstream(self):
        parent, commit = self.make_parent(level=2)
        data = json.loads(self.context.read_text())
        data.update(level=2, repositoryMode="ExternalRegistered", externalKind="Fork",
                    upstreamUrl="https://example.invalid/upstream.git", parent={
                        "path": str(parent), "sha256": hashlib.sha256(parent.read_bytes()).hexdigest(),
                        "commit": commit}, projectFacts={key: "Evidence" for key in (
                        "runtime", "build", "test", "documentationAndA11y", "security", "agentSurfaces")})
        self.context.write_text(json.dumps(data))
        _, j = self.run_engine("create", "--candidate", str(self.candidate))
        self.assertEqual(j["result"], "NeedsClarification", j)
        subprocess.run(["git", "-C", str(self.repo), "remote", "add", "upstream",
                        data["upstreamUrl"]], check=True)
        _, j = self.run_engine("create", "--candidate", str(self.candidate))
        self.assertEqual(j["result"], "Pass", j)
        subprocess.run(["git", "-C", str(self.repo), "remote", "set-url", "origin",
                        "https://example.invalid/attacker.git"], check=True)
        _, j = self.run_engine("create", "--candidate", str(self.candidate))
        self.assertEqual(j["result"], "NeedsClarification", j)

    def test_invalid_context_returns_structured_result(self):
        self.context.write_text("[]")
        _, j = self.run_engine("create", "--candidate", str(self.candidate))
        self.assertEqual(j["result"], "NeedsClarification")

    def test_apply_requires_exact_approved_preview_context(self):
        _, preview = self.run_engine("create", "--candidate", str(self.candidate))
        original_approval = preview["approvalSha256"]
        data = json.loads(self.context.read_text())
        data["audience"] = "Different audience"
        self.context.write_text(json.dumps(data))
        sha = hashlib.sha256(self.candidate.read_bytes()).hexdigest()
        _, result = self.run_engine("create", "--candidate", str(self.candidate), "--apply",
                                    "--approved-sha256", sha,
                                    "--approved-preview-sha256", original_approval)
        self.assertEqual(result["result"], "Blocked", result)
        self.assertFalse((self.repo / "constitution.md").exists())

    def test_level_two_registry_state_is_bound_to_preview(self):
        parent, commit = self.make_parent(level=2)
        context = json.loads(self.context.read_text())
        context.update(level=2, parent={"path": str(parent),
                       "sha256": hashlib.sha256(parent.read_bytes()).hexdigest(), "commit": commit},
                       projectFacts={key: "Evidence" for key in (
                           "runtime", "build", "test", "documentationAndA11y", "security", "agentSurfaces")})
        self.context.write_text(json.dumps(context))
        _, preview = self.run_engine("create", "--candidate", str(self.candidate))
        self.assertEqual(preview["result"], "Pass", preview)
        registry = self.level0_root / "scripts/config/agentic-workspace-fleet.json"
        rows = json.loads(registry.read_text())
        rows["targets"][0]["description"] = "Changed parent registration"
        registry.write_text(json.dumps(rows))
        subprocess.run(["git", "-C", str(self.level0_root), "add", str(registry)], check=True)
        subprocess.run(["git", "-C", str(self.level0_root), "-c", "user.name=Test",
                        "-c", "user.email=test@example.invalid", "commit", "-qm", "registry update"], check=True)
        _, result = self.run_engine("create", "--candidate", str(self.candidate), "--apply",
                                    "--approved-sha256", preview["candidateSha256"],
                                    "--approved-preview-sha256", preview["approvalSha256"])
        self.assertEqual(result["result"], "Blocked", result)
        self.assertFalse((self.repo / "constitution.md").exists())

    def test_level_zero_approval_cannot_be_replayed_in_another_repo(self):
        _, preview = self.run_engine("create", "--candidate", str(self.candidate))
        other = Path(self.temp.name) / "other-repo"
        (other / ".specify/memory").mkdir(parents=True)
        proc = subprocess.run([sys.executable, str(ENGINE), "create", "--repo", str(other),
                               "--context", str(self.context), "--candidate", str(self.candidate),
                               "--apply", "--approved-sha256", preview["candidateSha256"],
                               "--approved-preview-sha256", preview["approvalSha256"]],
                              text=True, capture_output=True)
        self.assertEqual(json.loads(proc.stdout)["result"], "Blocked")
        self.assertFalse((other / "constitution.md").exists())

    def test_context_drift_is_detected_after_apply(self):
        sha = hashlib.sha256(self.candidate.read_bytes()).hexdigest()
        _, applied = self.run_engine("create", "--candidate", str(self.candidate),
                                     "--apply", "--approved-sha256", sha)
        self.assertEqual(applied["result"], "Pass", applied)
        context = json.loads(self.context.read_text())
        context["purpose"] = "Changed after approval"
        self.context.write_text(json.dumps(context))
        _, status = self.run_engine("status")
        self.assertEqual(status["result"], "NeedsClarification", status)

    def test_installed_addendum_rules_are_required_and_bound(self):
        preset = self.repo / ".specify/presets/example"
        (preset / "templates").mkdir(parents=True)
        (preset / "preset.yml").write_text(
            'provides:\n  templates:\n    - type: "template"\n'
            '      name: "constitution-template"\n'
            '      file: "templates/constitution-addendum.md"\n', encoding="utf-8")
        addendum = preset / "templates/constitution-addendum.md"
        rule = "The project MUST verify releases because integrity matters."
        addendum.write_text("## Release\n\n" + rule + "\n", encoding="utf-8")
        _, j = self.run_engine("create", "--candidate", str(self.candidate))
        self.assertEqual(j["result"], "NeedsClarification", j)
        self.candidate.write_text(self.candidate.read_text() + "\n" + rule + "\n")
        sha = hashlib.sha256(self.candidate.read_bytes()).hexdigest()
        _, j = self.run_engine("create", "--candidate", str(self.candidate),
                               "--apply", "--approved-sha256", sha)
        self.assertEqual(j["result"], "Pass", j)
        addendum.write_text(addendum.read_text() + "New guidance.\n")
        _, j = self.run_engine("status")
        self.assertEqual(j["result"], "NeedsClarification", j)

    def test_read_only_modes_leave_repo_and_index_unchanged(self):
        sha = hashlib.sha256(self.candidate.read_bytes()).hexdigest()
        self.run_engine("create", "--candidate", str(self.candidate),
                        "--apply", "--approved-sha256", sha)
        subprocess.run(["git", "init", "-q", "-b", "main", str(self.repo)], check=True)
        before = {str(p.relative_to(self.repo)): p.read_bytes() for p in self.repo.rglob("*") if p.is_file()}
        for operation in ("status", "review"):
            _, j = self.run_engine(operation)
            self.assertEqual(j["result"], "Pass", j)
        after = {str(p.relative_to(self.repo)): p.read_bytes() for p in self.repo.rglob("*") if p.is_file()}
        self.assertEqual(before, after)
        index = subprocess.run(["git", "-C", str(self.repo), "diff", "--cached", "--name-only"],
                               check=True, capture_output=True, text=True).stdout
        self.assertEqual(index, "")

    def test_native_wrappers_return_same_status_decision(self):
        _, expected = self.run_engine("status")
        scripts = ENGINE.parent
        wrappers = [["pwsh", "-NoProfile", "-File", str(scripts / "constitution-governance.ps1")]]
        if os.name != "nt":
            wrappers.append(["bash", str(scripts / "constitution-governance.sh")])
        for wrapper in wrappers:
            if not shutil.which(wrapper[0]):
                continue
            proc = subprocess.run(wrapper + ["status", "--repo", str(self.repo),
                                            "--context", str(self.context)],
                                  text=True, capture_output=True)
            self.assertTrue(proc.stdout, proc.stderr)
            self.assertEqual(json.loads(proc.stdout)["result"], expected["result"])

    def test_registered_target_requires_exact_trusted_workspace_path(self):
        parent, commit = self.make_parent()
        data = json.loads(self.context.read_text())
        data["level"] = 1
        data["parent"] = {"path": str(parent),
                          "sha256": hashlib.sha256(parent.read_bytes()).hexdigest(),
                          "commit": commit}
        self.context.write_text(json.dumps(data))
        # A registered suffix and self-asserted origin are not proof that this
        # repository belongs to the separately selected trusted workspace.
        untrusted_root = Path(self.temp.name) / "untrusted"
        untrusted_root.mkdir()
        _, result = self.run_engine("create", "--candidate", str(self.candidate),
                                    "--workspace-root", str(untrusted_root))
        self.assertEqual(result["result"], "NeedsClarification", result)

    def test_environment_cannot_supply_an_arbitrary_git_binary(self):
        spec = importlib.util.spec_from_file_location("constitution_governance", ENGINE)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        override = self.repo / "custom-git"
        override.write_bytes(b"fixture")
        with mock.patch.dict(os.environ, {"CONSTITUTION_GIT": str(override)}), \
                mock.patch.object(module, "fail", side_effect=ValueError("rejected")):
            with self.assertRaisesRegex(ValueError, "rejected"):
                module.git_executable()

    def test_validation_pins_only_trusted_ancestors(self):
        spec = importlib.util.spec_from_file_location("constitution_governance", ENGINE)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        with mock.patch.object(module, "safe_file", side_effect=AssertionError("context read")), \
                mock.patch.object(module, "_pin_windows_directory", side_effect=lambda path: path):
            handles = module._pin_windows_validation_roots(self.repo, self.context, None, None)
        self.assertIn(self.repo.parent, handles)
        self.assertIn(self.repo, handles)

    def test_unregistered_parent_is_rejected_before_file_read(self):
        parent, commit = self.make_parent()
        data = json.loads(self.context.read_text())
        data["level"] = 1
        data["parent"] = {"path": str(Path(self.temp.name) / "other/constitution.md"),
                          "sha256": hashlib.sha256(parent.read_bytes()).hexdigest(),
                          "commit": commit}
        self.context.write_text(json.dumps(data))
        _, result = self.run_engine("create", "--candidate", str(self.candidate))
        self.assertEqual(result["result"], "NeedsClarification", result)
        self.assertIn("Level-1 parent must", result["issues"][0])

    def test_provenance_marker_cannot_activate_unapproved_text(self):
        malicious = "evil--> INJECTED <!--"
        name = malicious if os.name != "nt" else "safe-preset-name"
        context = json.loads(self.context.read_text())
        context["projectName"] = malicious
        self.context.write_text(json.dumps(context))
        preset = self.repo / ".specify/presets" / name
        (preset / "templates").mkdir(parents=True)
        (preset / "preset.yml").write_text(
            'provides:\n  templates:\n    - type: "template"\n'
            '      name: "constitution-template"\n      file: "templates/addendum.md"\n')
        (preset / "templates/addendum.md").write_text("## Extra\n")
        sha = hashlib.sha256(self.candidate.read_bytes()).hexdigest()
        _, result = self.run_engine("create", "--candidate", str(self.candidate),
                                    "--apply", "--approved-sha256", sha)
        self.assertEqual(result["result"], "Pass", result)
        payload = (self.repo / "constitution.md").read_text()
        self.assertNotIn(malicious, payload)
        self.assertEqual(payload.count("<!--"), 1)
        self.assertEqual(payload.count("-->"), 1)

    def test_yaml_scalar_variants_cannot_hide_constitution_addendum(self):
        preset = self.repo / ".specify/presets/example"
        (preset / "templates").mkdir(parents=True)
        (preset / "preset.yml").write_text(
            "provides:\n  templates:\n    - name: 'constitution-template'\n"
            "      file: templates/addendum.md\n      type: template\n")
        rule = "The project MUST preserve the installed rule."
        (preset / "templates/addendum.md").write_text(rule + "\n")
        _, result = self.run_engine("create", "--candidate", str(self.candidate))
        self.assertEqual(result["result"], "NeedsClarification", result)
        (preset / "preset.yml").write_text(
            'provides:\n  templates:\n'
            '    - {file: "templates/addendum.md", name: "constitution-template", type: "template"}\n')
        _, result = self.run_engine("create", "--candidate", str(self.candidate))
        self.assertEqual(result["result"], "NeedsClarification", result)
        (preset / "preset.yml").write_text(
            'provides:\n    templates:\n        - type: "template"\n'
            '          name: "constitution-template"\n          file: "templates/addendum.md"\n')
        _, result = self.run_engine("create", "--candidate", str(self.candidate))
        self.assertEqual(result["result"], "NeedsClarification", result)
        self.assertIn("unsupported provides indentation", result["issues"][0])

    def test_addendum_path_cannot_escape_its_installed_preset(self):
        preset = self.repo / ".specify/presets/example"
        preset.mkdir(parents=True)
        (self.repo / ".specify/presets/outside.md").write_text("MUST escape")
        (preset / "preset.yml").write_text(
            'provides:\n  templates:\n    - type: "template"\n'
            '      name: "constitution-template"\n      file: "../outside.md"\n')
        _, result = self.run_engine("create", "--candidate", str(self.candidate))
        self.assertEqual(result["result"], "Blocked", result)
        self.assertIn("unsafe constitution addendum path", result["issues"][0])

    def test_oversized_candidate_is_rejected_before_full_read(self):
        with self.candidate.open("wb") as stream:
            stream.truncate(2 * 1024 * 1024)
        spec = importlib.util.spec_from_file_location("constitution_governance", ENGINE)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        original_fdopen = module.os.fdopen
        reads = []

        class GuardedStream:
            def __init__(self, wrapped):
                self.wrapped = wrapped
            def __enter__(self):
                return self
            def __exit__(self, *args):
                return self.wrapped.__exit__(*args)
            def fileno(self):
                return self.wrapped.fileno()
            def read(self, size=-1):
                reads.append(size)
                if size < 0 or size > 1024 * 1024 + 1:
                    raise AssertionError("unbounded read attempted")
                return self.wrapped.read(size)

        with mock.patch.object(module.os, "fdopen", side_effect=lambda *a, **k:
                               GuardedStream(original_fdopen(*a, **k))):
            with self.assertRaises(module.Rejected):
                module.safe_file(self.candidate, module.MIB)
        self.assertEqual(reads, [])

    def test_candidate_path_with_symlink_ancestor_is_rejected(self):
        outside = Path(self.temp.name) / "outside"
        outside.mkdir()
        (outside / "candidate.md").write_bytes(self.candidate.read_bytes())
        linked = self.repo / "linked-input"
        try:
            linked.symlink_to(outside, target_is_directory=True)
        except (OSError, NotImplementedError):
            self.skipTest("directory symlink unavailable on this host")
        _, result = self.run_engine("create", "--candidate", str(linked / "candidate.md"))
        self.assertEqual(result["result"], "Blocked", result)
        self.assertIn("symlink", result["issues"][0])

    @unittest.skipIf(os.name == "nt", "POSIX descriptor walk fixture")
    def test_file_read_stays_on_opened_directory_during_ancestor_swap(self):
        spec = importlib.util.spec_from_file_location("constitution_governance", ENGINE)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        selected = Path(self.temp.name) / "selected"
        selected.mkdir()
        (selected / "candidate.md").write_bytes(b"selected bytes")
        other = Path(self.temp.name) / "other"
        other.mkdir()
        (other / "candidate.md").write_bytes(b"other bytes")
        held = Path(self.temp.name) / "held"
        original_open = os.open
        swapped = False

        def swap_before_final_open(name, flags, *args, **kwargs):
            nonlocal swapped
            if name == "candidate.md" and not swapped:
                swapped = True
                selected.rename(held)
                selected.symlink_to(other, target_is_directory=True)
            return original_open(name, flags, *args, **kwargs)

        with mock.patch.object(module.os, "open", side_effect=swap_before_final_open):
            data = module.safe_file(selected / "candidate.md")
        self.assertTrue(swapped)
        self.assertEqual(data, b"selected bytes")

    @unittest.skipUnless(os.name == "nt", "Windows ACL fixture")
    def test_windows_lower_trust_write_acl_blocks_apply(self):
        subprocess.run(["icacls", str(self.repo), "/grant", "*S-1-5-32-545:(OI)(CI)M"],
                       check=True, capture_output=True, text=True)
        _, result = self.run_engine("create", "--candidate", str(self.candidate))
        self.assertEqual(result["result"], "NeedsClarification", result)
        self.assertIn("lower-trust write", result["issues"][0])

    def test_release_actions_are_pinned_and_publish_is_separate(self):
        workflow = (ENGINE.parents[1] / ".github/workflows/release.yml").read_text()
        for line in workflow.splitlines():
            if "- uses:" in line:
                self.assertRegex(line, r"@(?:[0-9a-f]{40})(?:\s|$)")
        self.assertIn("  build:", workflow)
        self.assertIn("  publish:", workflow)
        self.assertIn("needs: build", workflow)
        self.assertIn("git archive --format=zip", workflow)
        self.assertIn('cmp "$RUNNER_TEMP/constitution-governance-v0.2.2.zip"', workflow)
        publish = workflow.split("  publish:\n", 1)[1]
        self.assertNotIn("python scripts/build_release_evidence.py", publish)
        self.assertIn("python -I -", publish)
        self.assertIn('cd "$RUNNER_TEMP"', publish)
        self.assertNotIn("dist/*", publish)
        self.assertIn("tags: ['v0.2.2']", workflow)
        self.assertIn("assert sbom ==", publish)
        self.assertIn('read_bytes() == checksums', publish)
        self.assertIn('test "$actual_files" = "$expected_files"', publish)
        self.assertIn('path: ${{ runner.temp }}/constitution-governance-release', publish)
        self.assertIn('test ! -e "$DIST_DIR"', publish)
        self.assertNotIn('path: dist', publish)
        self.assertIn("remote_ref=", publish)
        self.assertIn("EXPECTED_TAG_OBJECT", publish)


if __name__ == "__main__":
    unittest.main()
