import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CHANGE = (ROOT / "docs" / "Syspilot Contracts" / "change.md").read_text(encoding="utf-8")
SPEC = (ROOT / "docs" / "syspilot" / "requirements" / "req_change_contract.rst").read_text(encoding="utf-8")


def closure_items():
    closure = CHANGE.split("\n## Closure", 1)[1]
    return [line for line in closure.splitlines() if line.startswith("- [ ]")]


class ClosurePushTests(unittest.TestCase):
    def test_push_item_follows_integration_item(self):
        items = closure_items()
        integ = next(i for i, l in enumerate(items) if "squash-integrated into `development`" in l)
        push = items[integ + 1]
        self.assertIn("After the closure commit, `development` is pushed to its configured remote", push)

    def test_push_item_covers_local_only_and_failed_push(self):
        push = next(l for l in closure_items() if "pushed to its configured remote" in l)
        self.assertIn("records that no remote is configured", push)
        self.assertIn("a failed push leaves this item open", push)

    def test_version_control_row_names_the_push(self):
        row = next(l for l in CHANGE.splitlines() if l.startswith("| Version control |"))
        self.assertIn("pushed to its configured remote after the closure commit", row)

    def test_specification_verification_criterion_exists(self):
        self.assertIn("SYSP_VC_CHANGE_INTEGRATION_2", SPEC)


if __name__ == "__main__":
    unittest.main()
