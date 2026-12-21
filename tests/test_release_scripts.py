import re
import runpy
import tempfile
import unittest
from pathlib import Path

import yaml


ROOT = Path(__file__).resolve().parents[1]
VERSION = runpy.run_path(str(ROOT / "scripts" / "check_release_version.py"))
SHA_PINNED_ACTION = re.compile(r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+@[0-9a-f]{40}$")


def load_workflow(filename):
    return yaml.load(
        (ROOT / ".github" / "workflows" / filename).read_text(encoding="utf-8"),
        Loader=yaml.BaseLoader,
    )


class ReleaseWorkflowTests(unittest.TestCase):
    def test_release_is_tag_only_and_gated_by_successful_validation(self):
        workflow = load_workflow("release.yml")
        self.assertEqual(set(workflow["on"]), {"push", "workflow_dispatch"})
        self.assertEqual(workflow["on"]["push"], {"tags": ["v*.*.*"]})
        jobs = workflow["jobs"]
        self.assertEqual(set(jobs), {"validate", "build-docs", "create-release"})
        self.assertNotIn("if", jobs["validate"])
        self.assertNotIn("if", jobs["build-docs"])
        self.assertNotIn("continue-on-error", jobs["validate"])
        self.assertNotIn("continue-on-error", jobs["build-docs"])
        self.assertEqual(jobs["build-docs"]["needs"], "validate")
        release = jobs["create-release"]
        self.assertEqual(release["if"], "github.event_name == 'push'")
        self.assertEqual(set(release["needs"]), {"validate", "build-docs"})
        self.assertEqual(release["permissions"], {"contents": "write"})

        validate_steps = jobs["validate"]["steps"]
        docs_test = next(
            step for step in validate_steps
            if step.get("run") == "uv run python docs/test_docs_build.py -v"
        )
        self.assertNotIn("if", docs_test)
        self.assertNotIn("continue-on-error", docs_test)
        version_check = next(
            step for step in validate_steps
            if 'python scripts/check_release_version.py "$GITHUB_REF_NAME"'
            in step.get("run", "")
        )
        self.assertEqual(version_check.get("if"), "github.event_name == 'push'")
        self.assertNotIn("continue-on-error", version_check)
        notes_upload = next(
            step for step in validate_steps
            if step.get("uses", "").startswith("actions/upload-artifact@")
            and step.get("with", {}).get("name") == "release-notes"
        )
        self.assertEqual(notes_upload.get("if"), "github.event_name == 'push'")
        self.assertNotIn("continue-on-error", notes_upload)
        self.assertEqual(notes_upload["with"]["path"], "release-notes-current.md")
        self.assertIn("--write-notes release-notes-current.md", version_check["run"])

        build_steps = jobs["build-docs"]["steps"]
        for command in (
            "uv run python docs/docs-build.py clean",
            "uv run python -m unittest discover -s tests -v",
        ):
            step = next(step for step in build_steps if step.get("run") == command)
            self.assertNotIn("if", step)
            self.assertNotIn("continue-on-error", step)
        docs_upload = next(
            step for step in build_steps
            if step.get("uses", "").startswith("actions/upload-artifact@")
            and step.get("with", {}).get("name") == "documentation"
        )
        self.assertEqual(docs_upload["with"]["path"], "docs/_build/html")
        release_steps = release["steps"]
        notes_download = next(
            step for step in release_steps
            if step.get("uses", "").startswith("actions/download-artifact@")
            and step.get("with", {}).get("name") == "release-notes"
        )
        publication = next(
            step for step in release_steps
            if step.get("uses", "").startswith("softprops/action-gh-release@")
        )
        self.assertLess(release_steps.index(notes_download), release_steps.index(publication))
        self.assertEqual(publication["with"]["body_path"], "release-notes-current.md")
        for step in (notes_download, publication):
            self.assertNotIn("if", step)
            self.assertNotIn("continue-on-error", step)
        self.assertNotIn("pages", str(workflow).lower())
        self.assertNotIn("id-token", str(workflow).lower())

    def test_all_workflow_actions_are_pinned_to_full_commit_shas(self):
        for filename in ("release.yml", "pages.yml"):
            workflow = load_workflow(filename)
            uses = [
                step["uses"]
                for job in workflow["jobs"].values()
                for step in job["steps"]
                if "uses" in step
            ]
            self.assertTrue(uses, filename)
            for target in uses:
                with self.subTest(workflow=filename, target=target):
                    self.assertRegex(target, SHA_PINNED_ACTION)

    def test_pages_workflow_is_manual_tag_dispatch_decoupled_from_release(self):
        workflow = load_workflow("pages.yml")
        self.assertEqual(set(workflow["on"]), {"workflow_dispatch"})
        tag_input = workflow["on"]["workflow_dispatch"]["inputs"]["tag"]
        self.assertEqual(tag_input["required"], "true")
        self.assertEqual(tag_input["type"], "string")
        self.assertEqual(workflow["permissions"], {"contents": "read"})
        self.assertEqual(
            workflow["concurrency"],
            {"group": "pages", "cancel-in-progress": "false"},
        )

        jobs = workflow["jobs"]
        self.assertEqual(set(jobs), {"build", "deploy"})
        build = jobs["build"]
        self.assertNotIn("permissions", build)
        build_steps = build["steps"]
        validate_step = next(
            step for step in build_steps
            if step.get("env", {}).get("TAG") == "${{ inputs.tag }}"
        )
        self.assertIn("^v[0-9]+\\.[0-9]+\\.[0-9]+$", validate_step["run"])
        checkout_step = next(
            step for step in build_steps
            if step.get("uses", "").startswith("actions/checkout@")
        )
        self.assertLess(build_steps.index(validate_step), build_steps.index(checkout_step))
        self.assertEqual(
            checkout_step["with"]["ref"], "refs/tags/${{ inputs.tag }}"
        )
        docs_build = next(
            step for step in build_steps
            if step.get("run") == "uv run python docs/docs-build.py clean"
        )
        self.assertNotIn("if", docs_build)
        self.assertNotIn("continue-on-error", docs_build)
        configure = next(
            step for step in build_steps
            if step.get("uses", "").startswith("actions/configure-pages@")
        )
        upload = next(
            step for step in build_steps
            if step.get("uses", "").startswith("actions/upload-pages-artifact@")
        )
        self.assertLess(build_steps.index(docs_build), build_steps.index(upload))
        self.assertEqual(upload["with"]["path"], "docs/_build/html")
        self.assertIsNotNone(configure)

        deploy = jobs["deploy"]
        self.assertEqual(deploy["needs"], "build")
        self.assertEqual(
            deploy["permissions"], {"pages": "write", "id-token": "write"}
        )
        self.assertEqual(
            deploy["environment"],
            {
                "name": "github-pages",
                "url": "${{ steps.deployment.outputs.page_url }}",
            },
        )
        deploy_step = next(
            step for step in deploy["steps"]
            if step.get("uses", "").startswith("actions/deploy-pages@")
        )
        self.assertEqual(deploy_step["id"], "deployment")
        rendered = str(workflow).lower()
        self.assertNotIn("softprops/action-gh-release", rendered)
        self.assertNotIn("check_release_version.py", rendered)


class ReleaseVersionTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.notes = self.root / "releasenotes.md"
        self.conf = self.root / "conf.py"

    def test_extracts_one_bounded_newest_heading(self):
        self.notes.write_text(
            "# Notes\n\n## v2.0.0 - New\nNew body\n\n### Detail\nMore\n\n## v1.9.0 - Old\nOld\n",
            encoding="utf-8",
        )
        self.assertEqual(
            VERSION["extract_release_notes"]("v2.0.0", self.notes),
            "## v2.0.0 - New\nNew body\n\n### Detail\nMore\n",
        )
        self.assertEqual(VERSION["newest_release"](self.notes), "v2.0.0")

    def test_check_release_rejects_stale_or_mismatched_documentation(self):
        self.notes.write_text(
            "## v2.0.0 - New\nNew\n\n## v1.9.0 - Old\nOld\n",
            encoding="utf-8",
        )
        self.conf.write_text("release = '2.0.0'\n", encoding="utf-8")
        self.assertTrue(VERSION["check_release"]("v2.0.0", self.notes, self.conf))
        self.conf.write_text("release = '1.9.0'\n", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "differs"):
            VERSION["check_release"]("v2.0.0", self.notes, self.conf)
        with self.assertRaisesRegex(ValueError, "not the newest"):
            VERSION["check_release"]("v1.9.0", self.notes, self.conf)

    def test_malformed_or_duplicate_tag_fails(self):
        self.notes.write_text(
            "## v1.2.3\nA\n## v1.2.3 - Again\nB\n",
            encoding="utf-8",
        )
        for tag in ("1.2.3", "v01.2.3", "v1.2.3-rc.1"):
            with self.subTest(tag=tag), self.assertRaisesRegex(
                ValueError, "Invalid release tag"
            ):
                VERSION["extract_release_notes"](tag, self.notes)
        with self.assertRaisesRegex(ValueError, "found 2"):
            VERSION["extract_release_notes"]("v1.2.3", self.notes)


if __name__ == "__main__":
    unittest.main()
