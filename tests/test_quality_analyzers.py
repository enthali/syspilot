import json
import importlib.util
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
SCRIPT = PROJECT_ROOT / ".github" / "skills" / "syspilot.mece" / "scripts" / "analyze_mece.py"
TRACE_SCRIPT = PROJECT_ROOT / ".github" / "skills" / "syspilot.trace" / "scripts" / "analyze_trace.py"
mece_spec = importlib.util.spec_from_file_location("analyze_mece", SCRIPT)
mece = importlib.util.module_from_spec(mece_spec)
mece_spec.loader.exec_module(mece)
trace_spec = importlib.util.spec_from_file_location("analyze_trace", TRACE_SCRIPT)
trace = importlib.util.module_from_spec(trace_spec)
trace_spec.loader.exec_module(trace)


class MeceCliTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.root = Path(self.temp_dir.name)
        self.needs_dir = self.root / "needs_id"
        self.needs_dir.mkdir()
        self.ontology = self.root / "ontology.toml"
        self.ontology.write_text(
            '[[needs.types]]\ndirective = "capability"\ntitle = "Capability"\nprefix = "CAP_"\ncolor = "#fff"\nstyle = "node"\n',
            encoding="utf-8",
        )
        self.write_need(
            "A",
            docname="one",
            quality_claims={"shared": True, "conflict": "allow"},
            expected_coverage=["shared", "conflict", "missing"],
            responsibility="owner",
        )
        self.write_need(
            "B",
            docname="one",
            quality_claims={"shared": True, "conflict": "deny"},
            responsibility="owner",
        )
        self.write_need("C", docname="two", quality_claims={"other": True})
        self.write_need("OTHER", need_type="different", docname="one")

    def tearDown(self):
        self.temp_dir.cleanup()

    def write_need(self, need_id, need_type="capability", **fields):
        need = {"id": need_id, "type": need_type, "title": need_id, **fields}
        payload = {"versions": {"": {"needs": {need_id: need}}}}
        (self.needs_dir / f"{need_id}.json").write_text(json.dumps(payload), encoding="utf-8")

    def run_cli(self, need_id, scope):
        return subprocess.run(
            [sys.executable, str(SCRIPT), need_id, "--scope", scope, "--ontology", str(self.ontology), "--needs-dir", str(self.needs_dir)],
            capture_output=True,
            text=True,
        )

    def test_peer_scopes_are_exact_and_deterministic(self):
        needs = mece.load_needs(self.needs_dir)
        types = mece.load_types(self.ontology)
        same_file = mece.analyze("A", "same-document", types, needs)
        repeated = mece.analyze("A", "same-document", types, needs)
        all_type = mece.analyze("A", "all-type", types, needs)
        self.assertEqual(same_file, repeated)
        self.assertEqual(same_file["peers"], ["B"])
        self.assertEqual(all_type["peers"], ["B", "C"])

    def test_structured_negative_findings_are_reported(self):
        payload = mece.analyze(
            "A",
            "same-document",
            mece.load_types(self.ontology),
            mece.load_needs(self.needs_dir),
        )
        kinds = {finding["kind"] for finding in payload["findings"]}
        self.assertEqual(kinds, {"overlap", "contradiction", "missing-coverage", "responsibility-collision"})
        self.assertIn("semantic-content-review-required", payload["limitations"])

    def test_missing_peer_data_is_an_explicit_limitation(self):
        payload = mece.analyze(
            "C",
            "same-document",
            mece.load_types(self.ontology),
            mece.load_needs(self.needs_dir),
        )
        self.assertIn("no-comparable-peers-discovered", payload["limitations"])

    def test_missing_or_undeclared_inputs_fail(self):
        missing = self.run_cli("UNKNOWN", "all-type")
        undeclared = self.run_cli("OTHER", "all-type")
        self.assertNotEqual(missing.returncode, 0)
        self.assertNotEqual(undeclared.returncode, 0)

    def test_current_data_discovers_requirement_peers(self):
        project_root = PROJECT_ROOT
        needs_dir = project_root / "docs" / "_build" / "html" / "needs_id"
        if not needs_dir.exists():
            self.skipTest("strict documentation build not present")
        result = subprocess.run(
            [sys.executable, str(SCRIPT), "REQ_TD_QUALITY", "--scope", "same-document", "--ontology", str(project_root / "docs" / "Syspilot Ontology" / "ontology.toml"), "--needs-dir", str(needs_dir)],
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout)["type"], "req")


class TraceCliTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.root = Path(self.temp_dir.name)
        self.needs_dir = self.root / "needs_id"
        self.needs_dir.mkdir()
        self.ontology = self.root / "ontology.toml"
        self.ontology.write_text(
            """
[needs]
[[needs.extra_links]]
option = "flows_to"
incoming = "flows from"
outgoing = "flows to"
""".strip(),
            encoding="utf-8",
        )
        for index in range(5):
            self.write_need(f"N{index}", flows_to=[f"N{index + 1}"] if index < 4 else [])

    def tearDown(self):
        self.temp_dir.cleanup()

    def write_need(self, need_id, **fields):
        need = {
            "id": need_id,
            "type": "capability",
            "title": need_id,
            "links": [],
            "links_back": [],
            "flows_to": [],
            "flows_to_back": [],
            **fields,
        }
        (self.needs_dir / f"{need_id}.json").write_text(
            json.dumps({"versions": {"": {"needs": {need_id: need}}}}),
            encoding="utf-8",
        )

    def run_cli(self, need_id="N0", depth=1, direction="out"):
        return subprocess.run(
            [
                sys.executable,
                str(TRACE_SCRIPT),
                need_id,
                "--depth",
                str(depth),
                "--direction",
                direction,
                "--ontology",
                str(self.ontology),
                "--needs-dir",
                str(self.needs_dir),
            ],
            capture_output=True,
            text=True,
        )

    def test_depth_and_typed_edges_are_exact(self):
        payload = trace.analyze("N0", 3, "out", self.ontology, self.needs_dir)
        self.assertEqual(payload["neighborhood"], ["N0", "N1", "N2", "N3"])
        self.assertEqual({edge["option"] for edge in payload["edges"]}, {"flows_to"})
        self.assertTrue(all(edge["resolved"] for edge in payload["edges"]))
        self.assertIn("semantic-content-review-required", payload["limitations"])

    def test_unresolved_target_is_reported_and_incoming_preserves_orientation(self):
        self.write_need("BAD", flows_to=["MISSING"])
        payload = trace.analyze("BAD", 1, "out", self.ontology, self.needs_dir)
        self.assertEqual([item["kind"] for item in payload["findings"]], ["unresolved-target"])
        self.write_need("IN", flows_to_back=["N0"])
        payload = trace.analyze("IN", 1, "in", self.ontology, self.needs_dir)
        self.assertTrue(
            any(edge["source"] == "N0" and edge["target"] == "IN" for edge in payload["edges"])
        )


NEEDS_CHECK_SKILL = PROJECT_ROOT / "profiles" / "tool-dev" / "skills" / "syspilot.needs-check"
NEEDS_CHECK_SCRIPT = NEEDS_CHECK_SKILL / "scripts" / "check_contract_needs.py"


def _make_needs_snapshot(needs_map: dict[str, dict]) -> dict:
    return {"current_version": "", "versions": {"": {"needs": needs_map}}}


def _write_contract(
    path: Path,
    *,
    goals_status: str = "checked @ abcdef1",
    impact_rows: list[tuple[str, str, str]] | None = None,
    verification_rows: list[tuple[str, str, str]] | None = None,
    include_goals: bool = True,
    include_status_col: bool = True,
) -> Path:
    parts = ["# Change Contract: Demo", ""]
    if include_goals:
        parts.append("## Goals")
        parts.append("")
        if include_status_col:
            parts.extend([
                "| Goal | Owner | Oracle | Checked by | Status |",
                "|---|---|---|---|---|",
                f"| **User Validation** | Quality | Demo | User | {goals_status} |",
            ])
        else:
            parts.extend([
                "| Goal | Owner |",
                "|---|---|",
                "| **User Validation** | Quality |",
            ])
        parts.append("")
    parts.extend(["## Records", "", "### Impact", "", "| Artifact or Need | Disposition | Rationale | Commit |", "|---|---|---|---|"])
    for art, disp, rat in (impact_rows or []):
        parts.append(f"| {art} | {disp} | {rat} | abcdef1 |")
    parts.extend(["", "### Verification", "", "| Owner | Command, walkthrough, or review | Outcome | Commit |", "|---|---|---|---|"])
    for owner, cmd, outcome in (verification_rows or []):
        parts.append(f"| {owner} | {cmd} | {outcome} | abcdef1 |")
    path.write_text("\n".join(parts) + "\n", encoding="utf-8")
    return path


class NeedsCheckCliTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.root = Path(self.temp_dir.name)
        self.installed_skill = self.root / "external-actors" / "skills" / "syspilot.needs-check"
        shutil.copytree(NEEDS_CHECK_SKILL, self.installed_skill)
        self.script = self.installed_skill / "scripts" / "check_contract_needs.py"

        self.project = self.root / "target-project"
        (self.project / "docs").mkdir(parents=True)
        self.ontology = self.project / "docs" / "custom-ontology.toml"
        self.ontology.write_text(
            """
[needs]
[[needs.types]]
directive = "story"
title = "Story"
prefix = "APP_US_"

[[needs.types]]
directive = "req"
title = "Requirement"
prefix = "APP_REQ_"

[[needs.types]]
directive = "design"
title = "Design"
prefix = "APP_DES_"

[[needs.types]]
directive = "spec"
title = "Spec"
prefix = "APP_SPEC_"

[[needs.types]]
directive = "ac"
title = "AC"
prefix = "APP_AC_"

[[needs.types]]
directive = "vc"
title = "VC"
prefix = "APP_VC_"

[[needs.types]]
directive = "doc"
title = "Doc"
prefix = "APP_DOC_"

[[needs.types]]
directive = "widget"
title = "Custom"
prefix = "APP_WDG_"

[[needs.statuses]]
name = "draft"
[[needs.statuses]]
name = "approved"
[[needs.statuses]]
name = "implemented"
[[needs.statuses]]
name = "verified"
""".strip(),
            encoding="utf-8",
        )
        (self.project / "docs" / "conf.py").write_text(
            'needs_from_toml = "custom-ontology.toml"\n',
            encoding="utf-8",
        )

    def tearDown(self):
        self.temp_dir.cleanup()

    def write_snapshot(self, name: str, needs_map: dict[str, dict]) -> Path:
        path = self.root / name
        path.write_text(json.dumps(_make_needs_snapshot(needs_map)), encoding="utf-8")
        return path

    def run_cli(self, *args: str, cwd: Path | None = None) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, str(self.script), *args],
            cwd=cwd or self.project,
            capture_output=True,
            text=True,
        )

    def test_skill_frontmatter_and_no_hardcoded_jarvis_prefixes(self):
        skill_md = (self.installed_skill / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("name: syspilot.needs-check", skill_md)
        self.assertIn("group: verification", skill_md)
        self.assertIn("REQ_TD_PROFILE_TOOL_DEV_NEEDS_CHECK", skill_md)
        script_source = self.script.read_text(encoding="utf-8")
        self.assertNotIn("SYSP_", script_source)
        self.assertNotIn("SYSPILOT_", script_source)
        self.assertNotIn("jarvis", script_source.lower())

    def test_dynamic_ontology_wildcards_and_link_only_edit_pass(self):
        base = {
            "APP_US_1": {"id": "APP_US_1", "type": "story", "status": "implemented", "content": "Story", "links": []},
            "APP_REQ_1": {"id": "APP_REQ_1", "type": "req", "status": "implemented", "content": "Req", "links": []},
            "APP_DOC_1": {"id": "APP_DOC_1", "type": "doc", "status": "draft", "content": "Doc", "links": []},
            "APP_WDG_1": {"id": "APP_WDG_1", "type": "widget", "status": "draft", "content": "Widget", "links": []},
        }
        head = {
            **base,
            "APP_REQ_1": {**base["APP_REQ_1"], "links": ["APP_US_1"]},
            "APP_DOC_1": {**base["APP_DOC_1"], "content": "Doc updated"},
            "APP_WDG_1": {**base["APP_WDG_1"], "content": "Widget updated"},
            "APP_AC_1": {"id": "APP_AC_1", "type": "ac", "status": "approved", "content": "New AC"},
            "APP_VC_1": {"id": "APP_VC_1", "type": "vc", "status": "verified", "content": "New VC"},
        }
        base_path = self.write_snapshot("base.json", base)
        head_path = self.write_snapshot("head.json", head)
        contract = _write_contract(
            self.root / "contract.md",
            impact_rows=[
                ("`APP_REQ_*`", "unchanged", "Link-only edit ignored"),
                ("`APP_DOC_1`", "updated", "Structural type checked for existence only"),
                ("`APP_WDG_1`", "updated", "Custom type checked for existence only"),
                ("`APP_AC_1`", "created", "Approved AC not in Verification"),
                ("`APP_VC_1`", "created", "Verified VC named in Verification"),
            ],
            verification_rows=[
                ("Tester", "Verified `APP_VC_1`", "passed"),
            ],
        )
        # Uses Path.cwd() (self.project) to resolve docs/conf.py needs_from_toml
        result = self.run_cli(
            "--contract", str(contract),
            "--base-needs", str(base_path),
            "--head-needs", str(head_path),
            "--mode", "after-validation",
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertEqual(result.stdout, "")

    def test_impact_unknown_prefix_missing_id_and_wildcard_errors(self):
        base = {"APP_REQ_1": {"id": "APP_REQ_1", "type": "req", "status": "implemented", "content": "Req"}}
        base_path = self.write_snapshot("base.json", base)
        head_path = self.write_snapshot("head.json", base)
        contract = _write_contract(
            self.root / "contract.md",
            impact_rows=[
                ("`APP_REQ_999`", "updated", "Missing ID with declared prefix"),
                ("`NOPE_ITEM_1`", "updated", "Unknown prefix"),
                ("`APP_DES_*`", "updated", "Declared prefix wildcard with zero matches"),
                ("`NOPE_*`", "updated", "Unknown prefix wildcard"),
            ],
        )
        result = self.run_cli(
            "--project-root", str(self.project),
            "--contract", str(contract),
            "--base-needs", str(base_path),
            "--head-needs", str(head_path),
            cwd=self.root,
        )
        self.assertEqual(result.returncode, 1)
        lines = result.stdout.strip().splitlines()
        self.assertEqual(lines, sorted(lines))
        self.assertTrue(any("APP_DES_*: impact-wildcard-no-match:" in line for line in lines))
        self.assertTrue(any("APP_REQ_999: impact-missing-id:" in line for line in lines))
        self.assertTrue(any("NOPE_*: impact-wildcard-unknown-prefix:" in line for line in lines))
        self.assertTrue(any("NOPE_ITEM_1: impact-unknown-prefix:" in line for line in lines))

    def test_modes_status_mapping_and_waiver(self):
        base = {
            "APP_US_1": {"id": "APP_US_1", "type": "story", "status": "approved", "content": "Old"},
        }
        head = {
            "APP_US_1": {"id": "APP_US_1", "type": "story", "status": "implemented", "content": "New"},
            "APP_REQ_1": {"id": "APP_REQ_1", "type": "req", "status": "approved", "content": "Bad req"},
            "APP_DES_1": {"id": "APP_DES_1", "type": "design", "status": "implemented", "content": "Good design"},
            "APP_SPEC_1": {"id": "APP_SPEC_1", "type": "spec", "status": "draft", "content": "Bad spec"},
            "APP_AC_1": {"id": "APP_AC_1", "type": "ac", "status": "approved", "content": "AC in User row"},
            "APP_VC_1": {"id": "APP_VC_1", "type": "vc", "status": "verified", "content": "VC not in Verification"},
        }
        base_path = self.write_snapshot("base.json", base)
        head_path = self.write_snapshot("head.json", head)
        contract = _write_contract(
            self.root / "contract.md",
            goals_status="open",
            impact_rows=[
                ("`APP_US_1`", "updated", "Story"),
                ("`APP_REQ_1`", "created", "Req"),
                ("`APP_DES_1`", "created", "Design"),
                ("`APP_SPEC_1`", "created", "Spec"),
                ("`APP_AC_1`", "created", "AC"),
                ("`APP_VC_1`", "created", "VC"),
            ],
            verification_rows=[
                ("User", "Walkthrough `APP_AC_1`", "pending review"),
            ],
        )

        after = self.run_cli(
            "--contract", str(contract),
            "--base-needs", str(base_path),
            "--head-needs", str(head_path),
            "--mode", "after-validation",
        )
        self.assertEqual(after.returncode, 1)
        self.assertIn("APP_US_1: missing-user-verification:", after.stdout)
        self.assertIn("APP_AC_1: user-outcome-not-accepted:", after.stdout)
        self.assertIn("APP_AC_1: user-validation-not-checked:", after.stdout)
        self.assertIn("APP_AC_1: status-mismatch:", after.stdout)
        self.assertIn("APP_REQ_1: status-mismatch:", after.stdout)
        self.assertIn("APP_SPEC_1: status-mismatch:", after.stdout)
        self.assertIn("APP_VC_1: status-mismatch:", after.stdout)
        self.assertNotIn("APP_DES_1:", after.stdout)

        ver_only = self.run_cli(
            "--contract", str(contract),
            "--base-needs", str(base_path),
            "--head-needs", str(head_path),
            "--mode", "verification-only",
        )
        self.assertEqual(ver_only.returncode, 1)
        self.assertNotIn("missing-user-verification:", ver_only.stdout)
        self.assertNotIn("user-outcome-not-accepted:", ver_only.stdout)
        self.assertNotIn("user-validation-not-checked:", ver_only.stdout)
        self.assertIn("APP_REQ_1: status-mismatch:", ver_only.stdout)
        self.assertIn("APP_AC_1: status-mismatch:", ver_only.stdout)

        # Waiver (n/a with reason) skips User Validation checks in after-validation mode
        clean_head = {
            "APP_US_1": {"id": "APP_US_1", "type": "story", "status": "implemented", "content": "New"},
        }
        clean_head_path = self.write_snapshot("clean-head.json", clean_head)
        waived_contract = _write_contract(
            self.root / "waived.md",
            goals_status="n/a (internal refactor)",
            impact_rows=[("`APP_US_1`", "updated", "Waived story")],
        )
        waived = self.run_cli(
            "--contract", str(waived_contract),
            "--base-needs", str(base_path),
            "--head-needs", str(clean_head_path),
            "--mode", "after-validation",
        )
        self.assertEqual(waived.returncode, 0, waived.stdout + waived.stderr)

        # Invalid waivers (bare, empty, whitespace-only, nested parens) must be rejected
        for invalid_waiver in ("n/a", "n/a ()", "n/a (   )", "n/a (outer (inner))"):
            with self.subTest(waiver=invalid_waiver):
                bad_contract = _write_contract(
                    self.root / "bad-waiver.md",
                    goals_status=invalid_waiver,
                    impact_rows=[("`APP_US_1`", "updated", "Invalid waiver")],
                )
                res = self.run_cli(
                    "--contract", str(bad_contract),
                    "--base-needs", str(base_path),
                    "--head-needs", str(clean_head_path),
                    "--mode", "after-validation",
                )
                self.assertEqual(res.returncode, 1, res.stdout + res.stderr)
                self.assertIn("APP_US_1: missing-user-verification:", res.stdout)

        # checked @ <sha> requires 7 to 40 lowercase hex characters
        for sha, expected_rc in (
            ("abcdef0", 0),
            ("0123456789abcdef0123456789abcdef01234567", 0),
            ("abcde1", 1),
            ("0123456789abcdef0123456789abcdef012345678", 1),
            ("ABCDEF0", 1),
        ):
            with self.subTest(sha=sha):
                sha_contract = _write_contract(
                    self.root / "sha-check.md",
                    goals_status=f"checked @ {sha}",
                    impact_rows=[("`APP_US_1`", "updated", "SHA check")],
                    verification_rows=[("User", "Walkthrough `APP_US_1`", "accepted")],
                )
                res = self.run_cli(
                    "--contract", str(sha_contract),
                    "--base-needs", str(base_path),
                    "--head-needs", str(clean_head_path),
                    "--mode", "after-validation",
                )
                self.assertEqual(res.returncode, expected_rc, res.stdout + res.stderr)
                if expected_rc == 1:
                    self.assertIn("APP_US_1: user-validation-not-checked:", res.stdout)

    def test_operational_errors_exit_2_with_stderr_diagnostics(self):
        base_path = self.write_snapshot("base.json", {})
        head_path = self.write_snapshot("head.json", {})
        contract = _write_contract(self.root / "ok.md")

        # Only one snapshot flag
        res = self.run_cli("--contract", str(contract), "--base-needs", str(base_path))
        self.assertEqual(res.returncode, 2)
        self.assertTrue(res.stderr.strip())

        # Snapshots without --contract
        res = self.run_cli("--base-needs", str(base_path), "--head-needs", str(head_path))
        self.assertEqual(res.returncode, 2)
        self.assertTrue(res.stderr.strip())

        # Missing ## Goals
        no_goals = _write_contract(self.root / "no-goals.md", include_goals=False)
        res = self.run_cli("--contract", str(no_goals), "--base-needs", str(base_path), "--head-needs", str(head_path))
        self.assertEqual(res.returncode, 2)
        self.assertIn("Goals", res.stderr)

        # Missing Status column in ## Goals
        no_status = _write_contract(self.root / "no-status.md", include_status_col=False)
        res = self.run_cli("--contract", str(no_status), "--base-needs", str(base_path), "--head-needs", str(head_path))
        self.assertEqual(res.returncode, 2)
        self.assertIn("Status", res.stderr)

        # Computed needs_from_toml without --ontology
        computed_project = self.root / "computed-project"
        (computed_project / "docs").mkdir(parents=True)
        (computed_project / "docs" / "conf.py").write_text(
            'from pathlib import Path\nneeds_from_toml = str(Path("x") / "y.toml")\n',
            encoding="utf-8",
        )
        res = self.run_cli(
            "--project-root", str(computed_project),
            "--contract", str(contract),
            "--base-needs", str(base_path),
            "--head-needs", str(head_path),
        )
        self.assertEqual(res.returncode, 2)
        self.assertIn("--ontology", res.stderr)

    def test_adversarial_ast_no_exec_stem_wildcards_accepted_and_branch_guard(self):
        # 1. docs/conf.py side effects must never execute during AST resolution
        ast_project = self.root / "ast-project"
        (ast_project / "docs").mkdir(parents=True)
        marker = ast_project / "executed.txt"
        (ast_project / "docs" / "conf.py").write_text(
            f'open(r"{marker}", "w").write("pwned")\nneeds_from_toml = "ont.toml"\n',
            encoding="utf-8",
        )
        (ast_project / "docs" / "ont.toml").write_text(
            self.ontology.read_text(encoding="utf-8"),
            encoding="utf-8",
        )

        base = {
            "APP_REQ_AUTH_1": {"id": "APP_REQ_AUTH_1", "type": "req", "status": "approved", "content": "old"},
        }
        head = {
            "APP_REQ_AUTH_1": {"id": "APP_REQ_AUTH_1", "type": "req", "status": "approved", "content": "new"},
            "APP_US_1": {"id": "APP_US_1", "type": "story", "status": "verified", "content": "Story"},
            "APP_AC_1": {"id": "APP_AC_1", "type": "ac", "status": "verified", "content": "AC"},
        }
        base_path = self.write_snapshot("adv-base.json", base)
        head_path = self.write_snapshot("adv-head.json", head)

        # 2. PREFIX_STEM_* matching vs zero-match + content-only change on approved req
        contract = _write_contract(
            self.root / "adv-stem.md",
            goals_status="checked @ deadbeef",
            impact_rows=[
                ("`APP_REQ_AUTH_*`", "updated", "Matching stem wildcard"),
                ("`APP_REQ_BILL_*`", "updated", "Unmatched stem wildcard"),
                ("`APP_US_1`", "created", "Story"),
                ("`APP_AC_1`", "created", "AC"),
            ],
            verification_rows=[
                ("User", "Validated `APP_US_1` and `APP_AC_1`", "Accepted — looks good"),
            ],
        )
        res = self.run_cli(
            "--project-root", str(ast_project),
            "--contract", str(contract),
            "--base-needs", str(base_path),
            "--head-needs", str(head_path),
            "--mode", "after-validation",
        )
        self.assertFalse(marker.exists(), "docs/conf.py must not be executed")
        self.assertEqual(res.returncode, 1)
        self.assertIn("APP_REQ_AUTH_1: status-mismatch:", res.stdout)
        self.assertIn("APP_REQ_BILL_*: impact-wildcard-no-match:", res.stdout)
        self.assertNotIn("APP_REQ_AUTH_*:", res.stdout)
        self.assertNotIn("APP_US_1:", res.stdout)
        self.assertNotIn("APP_AC_1:", res.stdout)

        # 3. Positive after-validation pass (Accepted + checked @ <sha>) and Rejected separation
        clean_head = {
            "APP_US_1": {"id": "APP_US_1", "type": "story", "status": "verified", "content": "Story"},
            "APP_AC_1": {"id": "APP_AC_1", "type": "ac", "status": "verified", "content": "AC"},
        }
        clean_base_path = self.write_snapshot("adv-clean-base.json", {})
        clean_head_path = self.write_snapshot("adv-clean-head.json", clean_head)
        accepted_contract = _write_contract(
            self.root / "adv-accepted.md",
            goals_status="checked @ deadbeef",
            impact_rows=[("`APP_US_1`", "created", "Story"), ("`APP_AC_1`", "created", "AC")],
            verification_rows=[("User", "Validated `APP_US_1` and `APP_AC_1`", "Accepted — looks good")],
        )
        res_ok = self.run_cli(
            "--project-root", str(self.project),
            "--contract", str(accepted_contract),
            "--base-needs", str(clean_base_path),
            "--head-needs", str(clean_head_path),
            "--mode", "after-validation",
        )
        self.assertEqual(res_ok.returncode, 0, res_ok.stdout + res_ok.stderr)

        rejected_contract = _write_contract(
            self.root / "adv-rejected.md",
            goals_status="checked @ deadbeef",
            impact_rows=[("`APP_US_1`", "created", "Story"), ("`APP_AC_1`", "created", "AC")],
            verification_rows=[("User", "Validated `APP_US_1` and `APP_AC_1`", "Rejected — defect")],
        )
        res_rej_after = self.run_cli(
            "--project-root", str(self.project),
            "--contract", str(rejected_contract),
            "--base-needs", str(clean_base_path),
            "--head-needs", str(clean_head_path),
            "--mode", "after-validation",
        )
        self.assertEqual(res_rej_after.returncode, 1)
        self.assertIn("APP_US_1: user-outcome-not-accepted:", res_rej_after.stdout)
        self.assertIn("APP_AC_1: user-outcome-not-accepted:", res_rej_after.stdout)
        res_rej_ver = self.run_cli(
            "--project-root", str(self.project),
            "--contract", str(rejected_contract),
            "--base-needs", str(clean_base_path),
            "--head-needs", str(clean_head_path),
            "--mode", "verification-only",
        )
        self.assertEqual(res_rej_ver.returncode, 0, res_rej_ver.stdout + res_rej_ver.stderr)

        # 4. Non-feature/* branch without --contract exits 2 naming feature/<name>
        git_project = self.root / "git-project"
        (git_project / "docs").mkdir(parents=True)
        (git_project / "docs" / "conf.py").write_text('needs_from_toml = "ont.toml"\n', encoding="utf-8")
        (git_project / "docs" / "ont.toml").write_text(self.ontology.read_text(encoding="utf-8"), encoding="utf-8")
        subprocess.run(["git", "init", "-b", "main"], cwd=git_project, check=True, capture_output=True)
        subprocess.run(["git", "config", "user.email", "t@example.com"], cwd=git_project, check=True, capture_output=True)
        subprocess.run(["git", "config", "user.name", "Tester"], cwd=git_project, check=True, capture_output=True)
        (git_project / "README.md").write_text("init\n", encoding="utf-8")
        subprocess.run(["git", "add", "README.md"], cwd=git_project, check=True, capture_output=True)
        subprocess.run(["git", "commit", "-m", "init"], cwd=git_project, check=True, capture_output=True)
        res_branch = self.run_cli("--project-root", str(git_project), cwd=self.root)
        self.assertEqual(res_branch.returncode, 2)
        self.assertIn("feature/<name>", res_branch.stderr)

    def test_namespaced_ids_table_only_impact_punctuation_omission_and_malformed_record(self):
        # Ontology declares unprefixed type prefixes (REQ_, US_, AC_, VC_) while IDs are namespaced (NS_REQ_1, ...)
        ns_project = self.root / "ns-project"
        (ns_project / "docs").mkdir(parents=True)
        (ns_project / "docs" / "conf.py").write_text('needs_from_toml = "ont.toml"\n', encoding="utf-8")
        (ns_project / "docs" / "ont.toml").write_text(
            "\n".join(
                [
                    "[needs]",
                    '[[needs.types]]\ndirective = "story"\ntitle = "Story"\nprefix = "US_"',
                    '[[needs.types]]\ndirective = "req"\ntitle = "Requirement"\nprefix = "REQ_"',
                    '[[needs.types]]\ndirective = "ac"\ntitle = "AC"\nprefix = "AC_"',
                    '[[needs.types]]\ndirective = "vc"\ntitle = "VC"\nprefix = "VC_"',
                    '[[needs.statuses]]\nname = "approved"',
                    '[[needs.statuses]]\nname = "implemented"',
                    '[[needs.statuses]]\nname = "verified"',
                ]
            ),
            encoding="utf-8",
        )
        base = {
            "NS_REQ_EXISTING": {"id": "NS_REQ_EXISTING", "type": "req", "status": "implemented", "content": "old"},
        }
        head = {
            **base,
            "NS_US_1": {"id": "NS_US_1", "type": "story", "status": "verified", "content": "Story"},
            "NS_REQ_1": {"id": "NS_REQ_1", "type": "req", "status": "implemented", "content": "Req"},
            "NS_AC_1": {"id": "NS_AC_1", "type": "ac", "status": "verified", "content": "AC"},
            "NS_VC_1": {"id": "NS_VC_1", "type": "vc", "status": "verified", "content": "VC"},
        }
        base_path = self.write_snapshot("ns-base.json", base)
        head_path = self.write_snapshot("ns-head.json", head)

        # Prose outside table with literal PREFIX_* and Rationale examples must be ignored;
        # namespaced IDs in Impact and Verification must pass.
        ok_contract = self.root / "ns-ok.md"
        ok_contract.write_text(
            "\n".join(
                [
                    "# Change Contract: Namespaced",
                    "",
                    "## Goals",
                    "",
                    "| Goal | Owner | Oracle | Checked by | Status |",
                    "|---|---|---|---|---|",
                    "| **User Validation** | Quality | Demo | User | checked @ deadbeef |",
                    "",
                    "## Records",
                    "",
                    "### Impact",
                    "",
                    "Prose example `PREFIX_*` and `NOPE_EXAMPLE` outside the table must be ignored.",
                    "",
                    "| Artifact or Need | Disposition | Rationale | Commit |",
                    "|---|---|---|---|",
                    "| `NS_US_1`. | created | Rationale mentions `PREFIX_*` | deadbeef |",
                    "| `NS_REQ_*` | created | Matches `NS_REQ_1` | deadbeef |",
                    "| `NS_AC_1`, `NS_VC_1`; | created | Trailing punctuation handled | deadbeef |",
                    "",
                    "### Verification",
                    "",
                    "| Owner | Command, walkthrough, or review | Outcome | Commit |",
                    "|---|---|---|---|",
                    "| User | Validated `NS_US_1` and `NS_AC_1` | Accepted | deadbeef |",
                    "| Tester | Verified `NS_VC_1` | Passed | deadbeef |",
                ]
            )
            + "\n",
            encoding="utf-8",
        )
        res_ok = self.run_cli(
            "--project-root", str(ns_project),
            "--contract", str(ok_contract),
            "--base-needs", str(base_path),
            "--head-needs", str(head_path),
            "--mode", "after-validation",
        )
        self.assertEqual(res_ok.returncode, 0, res_ok.stdout + res_ok.stderr)

        # Missing exact/wildcard refs before sentence punctuation MUST be caught,
        # and omitted changed Needs MUST be caught.
        bad_contract = _write_contract(
            self.root / "ns-bad.md",
            goals_status="checked @ deadbeef",
            impact_rows=[
                ("`NS_REQ_MISSING`.", "updated", "Missing exact ID before period"),
                ("`NS_ZZZ_*`)", "updated", "Unknown prefix wildcard before paren"),
            ],
            verification_rows=[
                ("User", "Validated `NS_US_1` and `NS_AC_1`", "Accepted"),
                ("Tester", "Verified `NS_VC_1`", "Passed"),
            ],
        )
        res_bad = self.run_cli(
            "--project-root", str(ns_project),
            "--contract", str(bad_contract),
            "--base-needs", str(base_path),
            "--head-needs", str(head_path),
            "--mode", "verification-only",
        )
        self.assertEqual(res_bad.returncode, 1)
        self.assertIn("NS_REQ_MISSING: impact-missing-id:", res_bad.stdout)
        self.assertIn("NS_ZZZ_*: impact-wildcard-unknown-prefix:", res_bad.stdout)
        self.assertIn("NS_REQ_1: impact-omitted-changed-need:", res_bad.stdout)

        # Malformed non-object Need record in needs.json must exit 2
        malformed = self.root / "malformed-head.json"
        malformed.write_text(
            json.dumps({"current_version": "", "versions": {"": {"needs": {"NS_REQ_BAD": "not-an-object"}}}}),
            encoding="utf-8",
        )
        res_malformed = self.run_cli(
            "--project-root", str(ns_project),
            "--contract", str(ok_contract),
            "--base-needs", str(base_path),
            "--head-needs", str(malformed),
            "--mode", "verification-only",
        )
        self.assertEqual(res_malformed.returncode, 2)
        self.assertIn("NS_REQ_BAD", res_malformed.stderr)

    def test_current_project_ontology_accepts_real_ids_and_catches_omission(self):
        needs_json = PROJECT_ROOT / "docs" / "_build" / "html" / "needs.json"
        if not needs_json.exists():
            self.skipTest("strict documentation build not present")
        ok_contract = self.root / "real-ok.md"
        ok_contract.write_text(
            "\n".join(
                [
                    "# Change Contract: Real Ontology",
                    "",
                    "## Goals",
                    "",
                    "| Goal | Owner | Oracle | Checked by | Status |",
                    "|---|---|---|---|---|",
                    "| **User Validation** | Quality | Demo | User | open |",
                    "",
                    "## Records",
                    "",
                    "### Impact",
                    "",
                    "Prose `PREFIX_*` example ignored.",
                    "",
                    "| Artifact or Need | Disposition | Rationale | Commit |",
                    "|---|---|---|---|",
                    "| `REQ_TD_PROFILE_TOOL_DEV_NEEDS_CHECK` | updated | Real req | abcdef1 |",
                    "| `AREA_TOOL_DEV` | unchanged | Leading-prefix area | abcdef1 |",
                    "| `VC_TD_PROFILE_TOOL_DEV_NEEDS_CHECK_*` | updated | Real wildcard | abcdef1 |",
                    "",
                    "### Verification",
                    "",
                    "| Owner | Command, walkthrough, or review | Outcome | Commit |",
                    "|---|---|---|---|",
                ]
            )
            + "\n",
            encoding="utf-8",
        )
        res_ok = self.run_cli(
            "--project-root", str(PROJECT_ROOT),
            "--contract", str(ok_contract),
            "--base-needs", str(needs_json),
            "--head-needs", str(needs_json),
            "--mode", "verification-only",
            cwd=self.root,
        )
        self.assertEqual(res_ok.returncode, 0, res_ok.stdout + res_ok.stderr)

        payload = json.loads(needs_json.read_text(encoding="utf-8"))
        version = payload.get("current_version", "")
        target = payload["versions"][version]["needs"]["REQ_TD_PROFILE_TOOL_DEV_NEEDS_CHECK"]
        target["status"] = "implemented"
        target["content"] = str(target.get("content", "")) + "\nUpdated for omission check."
        modified_head = self.root / "real-modified-head.json"
        modified_head.write_text(json.dumps(payload), encoding="utf-8")

        omitting_contract = _write_contract(
            self.root / "real-omit.md",
            goals_status="open",
            impact_rows=[("`AREA_TOOL_DEV`", "unchanged", "Omits changed req")],
        )
        res_omit = self.run_cli(
            "--project-root", str(PROJECT_ROOT),
            "--contract", str(omitting_contract),
            "--base-needs", str(needs_json),
            "--head-needs", str(modified_head),
            "--mode", "verification-only",
            cwd=self.root,
        )
        self.assertEqual(res_omit.returncode, 1)
        self.assertIn("REQ_TD_PROFILE_TOOL_DEV_NEEDS_CHECK: impact-omitted-changed-need:", res_omit.stdout)

        # Bare graph root ID (ROOT, ontology prefix ROOT_) is recognized in Impact when present
        # in base | head, and still reported when changed and omitted.
        root_payload = json.loads(needs_json.read_text(encoding="utf-8"))
        root_entry = root_payload["versions"][version]["needs"]["ROOT"]
        root_entry["content"] = str(root_entry.get("content", "")) + "\nUpdated root."
        modified_root_head = self.root / "real-modified-root-head.json"
        modified_root_head.write_text(json.dumps(root_payload), encoding="utf-8")

        root_ok_contract = _write_contract(
            self.root / "real-root-ok.md",
            goals_status="open",
            impact_rows=[("`ROOT`", "updated", "Changed bare root ID")],
        )
        res_root_ok = self.run_cli(
            "--project-root", str(PROJECT_ROOT),
            "--contract", str(root_ok_contract),
            "--base-needs", str(needs_json),
            "--head-needs", str(modified_root_head),
            "--mode", "verification-only",
            cwd=self.root,
        )
        self.assertEqual(res_root_ok.returncode, 0, res_root_ok.stdout + res_root_ok.stderr)

        res_root_omit = self.run_cli(
            "--project-root", str(PROJECT_ROOT),
            "--contract", str(omitting_contract),
            "--base-needs", str(needs_json),
            "--head-needs", str(modified_root_head),
            "--mode", "verification-only",
            cwd=self.root,
        )
        self.assertEqual(res_root_omit.returncode, 1)
        self.assertIn("ROOT: impact-omitted-changed-need:", res_root_omit.stdout)

        # Attached lowercase text on either side must NOT count as exact ROOT coverage.
        for label, bad_cell in (("leading-lower", "`projectROOT`"), ("trailing-lower", "`ROOTcause`")):
            with self.subTest(boundary=label):
                substr_contract = _write_contract(
                    self.root / f"real-root-{label}.md",
                    goals_status="open",
                    impact_rows=[(bad_cell, "updated", "Mixed-case non-ID word")],
                )
                res_substr = self.run_cli(
                    "--project-root", str(PROJECT_ROOT),
                    "--contract", str(substr_contract),
                    "--base-needs", str(needs_json),
                    "--head-needs", str(modified_root_head),
                    "--mode", "verification-only",
                    cwd=self.root,
                )
                self.assertEqual(res_substr.returncode, 1)
                self.assertIn("ROOT: impact-omitted-changed-need:", res_substr.stdout)

    def test_underscore_free_prefix_backtick_punctuation_and_missing_current_version(self):
        # 1. Valid ID with no underscore when declared prefix has no underscore (prefix = "REQ", "VC")
        flat_project = self.root / "flat-project"
        (flat_project / "docs").mkdir(parents=True)
        (flat_project / "docs" / "conf.py").write_text('needs_from_toml = "ont.toml"\n', encoding="utf-8")
        (flat_project / "docs" / "ont.toml").write_text(
            "\n".join(
                [
                    "[needs]",
                    '[[needs.types]]\ndirective = "req"\ntitle = "Requirement"\nprefix = "REQ"',
                    '[[needs.types]]\ndirective = "vc"\ntitle = "VC"\nprefix = "VC"',
                    '[[needs.statuses]]\nname = "approved"',
                    '[[needs.statuses]]\nname = "implemented"',
                    '[[needs.statuses]]\nname = "verified"',
                ]
            ),
            encoding="utf-8",
        )
        base_path = self.write_snapshot("flat-base.json", {})
        head_path = self.write_snapshot(
            "flat-head.json",
            {
                "REQ001": {"id": "REQ001", "type": "req", "status": "implemented", "content": "New"},
                "VC001": {"id": "VC001", "type": "vc", "status": "verified", "content": "VC"},
            },
        )
        ok_contract = _write_contract(
            self.root / "flat-ok.md",
            goals_status="open",
            impact_rows=[("`REQ001`", "created", "Underscore-free ID"), ("`VC001`", "created", "Underscore-free VC")],
            verification_rows=[("Tester", "Verified `VC001`", "Passed")],
        )
        res_ok = self.run_cli(
            "--project-root", str(flat_project),
            "--contract", str(ok_contract),
            "--base-needs", str(base_path),
            "--head-needs", str(head_path),
            "--mode", "verification-only",
        )
        self.assertEqual(res_ok.returncode, 0, res_ok.stdout + res_ok.stderr)

        # 2. Trailing period INSIDE inline code spans must not hide missing exact/wildcard refs
        punct_contract = _write_contract(
            self.root / "flat-punct.md",
            goals_status="open",
            impact_rows=[
                ("`REQ001`", "created", "Valid"),
                ("`VC001`", "created", "Valid"),
                ("`REQ_MISSING.`", "updated", "Missing ID with period inside backticks"),
                ("`REQ_OTHER_*.`", "updated", "Missing wildcard with period inside backticks"),
            ],
            verification_rows=[("Tester", "Verified `VC001`", "Passed")],
        )
        res_punct = self.run_cli(
            "--project-root", str(flat_project),
            "--contract", str(punct_contract),
            "--base-needs", str(base_path),
            "--head-needs", str(head_path),
            "--mode", "verification-only",
        )
        self.assertEqual(res_punct.returncode, 1)
        self.assertIn("REQ_MISSING: impact-missing-id:", res_punct.stdout)
        self.assertIn("REQ_OTHER_*: impact-wildcard-no-match:", res_punct.stdout)

        # 3. Unavailable declared current_version must exit 2 instead of falling back
        bad_ver_head = self.root / "bad-version-head.json"
        bad_ver_head.write_text(
            json.dumps(
                {
                    "current_version": "missing",
                    "versions": {
                        "": {"needs": {}},
                        "new": {"needs": {"REQ001": {"id": "REQ001", "type": "req", "status": "implemented", "content": "New"}}},
                    },
                }
            ),
            encoding="utf-8",
        )
        res_ver = self.run_cli(
            "--project-root", str(flat_project),
            "--contract", str(ok_contract),
            "--base-needs", str(base_path),
            "--head-needs", str(bad_ver_head),
            "--mode", "verification-only",
        )
        self.assertEqual(res_ver.returncode, 2)
        self.assertIn("current_version", res_ver.stderr)

        # Explicit JSON null current_version must also exit 2 instead of falling back
        null_ver_head = self.root / "null-version-head.json"
        null_ver_head.write_text(
            json.dumps(
                {
                    "current_version": None,
                    "versions": {
                        "": {"needs": {}},
                        "new": {"needs": {"REQ001": {"id": "REQ001", "type": "req", "status": "implemented", "content": "New"}}},
                    },
                }
            ),
            encoding="utf-8",
        )
        res_null_ver = self.run_cli(
            "--project-root", str(flat_project),
            "--contract", str(ok_contract),
            "--base-needs", str(base_path),
            "--head-needs", str(null_ver_head),
            "--mode", "verification-only",
        )
        self.assertEqual(res_null_ver.returncode, 2)
        self.assertIn("current_version", res_null_ver.stderr)

        # Omitted current_version key selects the "" entry when present
        omitted_ver_head = self.root / "omitted-version-head.json"
        omitted_ver_head.write_text(
            json.dumps(
                {
                    "versions": {
                        "": {
                            "needs": {
                                "REQ001": {"id": "REQ001", "type": "req", "status": "implemented", "content": "New"},
                                "VC001": {"id": "VC001", "type": "vc", "status": "verified", "content": "VC"},
                            }
                        }
                    }
                }
            ),
            encoding="utf-8",
        )
        res_omitted_ver = self.run_cli(
            "--project-root", str(flat_project),
            "--contract", str(ok_contract),
            "--base-needs", str(base_path),
            "--head-needs", str(omitted_ver_head),
            "--mode", "verification-only",
        )
        self.assertEqual(res_omitted_ver.returncode, 0, res_omitted_ver.stdout + res_omitted_ver.stderr)


if __name__ == "__main__":
    unittest.main()