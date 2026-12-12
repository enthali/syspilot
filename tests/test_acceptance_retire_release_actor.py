"""Acceptance tests for the Change retire-release-actor.

They pin the eight-Actor roster, the absence of the Release Actor from cards, seeds, registries, Setup and
specification, and the reassigned Release Contract ownership in the canonical and the Example template.
"""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
CARD_DIRS = (DOCS / "Syspilot Actors", ROOT / "profiles" / "tool-dev" / "actors")
SEEDS = ROOT / "profiles" / "tool-dev" / "seeds"
ROSTER = {"Admin", "Architect", "Developer", "Project Manager", "Quality", "Research", "Technical Writer", "Tester"}
RELEASE_CONTRACTS = (DOCS / "Syspilot Contracts" / "release.md", ROOT / "profiles" / "tool-dev" / "contracts" / "release.md")
OWNERS = {
    "Objective and scope": "Project Manager", "Release start": "User", "Change inventory": "Project Manager",
    "Version": "Project Manager", "Preflight": "Admin", "Release notes": "Technical Writer",
    "Release verification": "Quality", "Publication": "Admin", "Closure": "Project Manager",
}
SETUP = ROOT / "profiles" / "tool-dev" / "setup-admin.md"
SPEC = DOCS / "syspilot"


def read(path):
    return Path(path).read_text(encoding="utf-8").replace("\r\n", "\n")


def flat(text):
    return " ".join(text.split())


def names(folder):
    return {p.stem for p in folder.glob("*.md") if p.stem != "index"}


class RosterTests(unittest.TestCase):
    def test_each_card_folder_and_the_seed_folder_hold_exactly_the_eight_actors(self):
        for folder in (*CARD_DIRS, SEEDS):
            self.assertEqual(names(folder), ROSTER, folder.name)

    def test_no_release_card_or_seed_exists_anywhere_in_the_docs(self):
        self.assertEqual([p for p in DOCS.rglob("*.md") if p.name == "Release.md"], [])

    def test_the_registries_link_the_eight_actors_and_no_release(self):
        for folder in CARD_DIRS:
            index = read(folder / "index.md")
            self.assertNotRegex(index, r"Release\.md|\[Release\]", folder.name)
            for actor in ROSTER:
                self.assertIn(f"[{actor}]({actor.replace(' ', '%20')}.md)", index, folder.name)

    def test_the_specification_no_longer_carries_the_release_actor(self):
        self.assertFalse((SPEC / "userstories" / "us_release.rst").exists())
        self.assertFalse((SPEC / "requirements" / "req_release.rst").exists())
        for rst in SPEC.rglob("*.rst"):
            text = read(rst)
            self.assertNotRegex(text, r"SYSP_(REQ|US)_RELEASE\b", rst.name)
            self.assertNotRegex(text, r"Actors/Release\.md", rst.name)


class SetupTests(unittest.TestCase):
    def test_setup_installs_eight_cards_and_creates_seven_crew_actors(self):
        text = flat(read(SETUP))
        self.assertIn("copy eight files", text)
        self.assertIn("creates eight Actors through Jarvis and the ninth, the root Admin, exists from Bootstrap", text)
        self.assertNotRegex(text, r"\b[Nn]ine\b")
        self.assertNotRegex(text, r"\| Release \|")

    def test_the_guides_no_longer_state_a_nine_actor_roster(self):
        for guide in ("README.md",):
            self.assertNotRegex(read(ROOT / guide), r"\bnine\b|\b9 [Aa]ctors")
        for guide in DOCS.glob("*.md"):
            if guide.name == "releasenotes.md":
                continue
            for line in read(guide).splitlines():
                if re.search(r"nine[- ]Actor|nine (persistent )?(actors|role cards)", line, re.I):
                    self.assertIn("then-nine", line, guide.name)


class ReleaseOwnershipTests(unittest.TestCase):
    def rows(self, path):
        rows = {}
        for line in read(path).splitlines():
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if line.startswith("|") and len(cells) >= 3 and cells[0] in OWNERS and cells[1] in ("yes", "no"):
                rows[cells[0]] = cells[2]
        return rows

    def test_every_template_row_has_its_reassigned_owner(self):
        for path in RELEASE_CONTRACTS:
            self.assertEqual(self.rows(path), OWNERS, path.parent.name)

    def test_the_process_owner_first_receiver_and_closure_owner(self):
        text = read(RELEASE_CONTRACTS[0])
        self.assertIn("**Process owner:** Project Manager", text)
        self.assertIn("- **First handoff:** `Admin@<crew>`, the Admin of the assigned crew.", text)
        self.assertIn("- **Closure responsibility:** Project Manager.", text)
        self.assertIn("6. Transfer current responsibility to `Admin@<crew>`.", text)
        self.assertIn("Transfer current responsibility to the Project Manager, who completes Closure in order", text)

    def test_workflow_and_gate_changes_split_decision_wiring_and_review(self):
        for path in RELEASE_CONTRACTS:
            text = flat(read(path))
            self.assertIn("The Project Manager owns what the release gate checks and publishes and is the mandatory consultee who decides whether a change to a release workflow definition or gate is acceptable; Admin owns the workflow wiring and Quality independently reviews the change", text, path.parent.name)

    def test_no_release_actor_remains_in_either_template(self):
        for path in RELEASE_CONTRACTS:
            text = read(path)
            self.assertNotRegex(text, r"Release (sent|publishes|verifies|moves|decides)|to Release\b|Release is (the|mandatory)", path.parent.name)
            self.assertNotRegex(text, r"\| Release \|", path.parent.name)
        text = flat(read(RELEASE_CONTRACTS[0]))
        self.assertIn("The Technical Writer is the only writer of `docs/releasenotes.md`", text)
        self.assertIn("`Admin@<crew>` moves the Change Contract of every Change in the inventory", text)
        self.assertIn("Quality and Admin reviewed the complete difference from P to R", text)
        self.assertIn("The Project Manager recorded the closure outcome", text)
        example = flat(read(RELEASE_CONTRACTS[1]))
        self.assertIn("Quality and Admin reviewed the complete P-to-R diff", example)
        self.assertIn("The Project Manager recorded the closure outcome", example)


class RoleCardTests(unittest.TestCase):
    def test_the_cards_carry_the_moved_release_duties_in_both_folders(self):
        for folder in CARD_DIRS:
            admin = flat(read(folder / "Admin.md"))
            self.assertIn("first receiver of a Release Contract after the User approves `Release start`", admin, folder.name)
            self.assertIn("The Project Manager, as Release process owner, is the mandatory consultee on every change to a release workflow definition or gate and decides whether it is acceptable; Quality independently reviews every such change", admin, folder.name)
            self.assertIn("release-gate content, workflow-gate acceptance decisions", admin, folder.name)
            self.assertNotIn("Release is the mandatory consultee", admin, folder.name)
            self.assertRegex(flat(read(folder / "Technical Writer.md")), r"release notes (in `docs/releasenotes.md` )?under a Release Contract", folder.name)
            pm = flat(read(folder / "Project Manager.md"))
            self.assertIn("Owns the Release process", pm, folder.name)
            self.assertIn("`Admin@<crew>` as first receiver", pm, folder.name)
            self.assertIn("Owns what the release gate checks and publishes", pm, folder.name)
            self.assertIn("as mandatory consultee, decides whether a change to a release workflow definition or gate is acceptable; workflow wiring stays with Admin and independent review with Quality", pm, folder.name)
            for card in folder.glob("*.md"):
                self.assertNotRegex(read(card), r"\bthe Release Actor\b|\bRelease is\b", card.name)


if __name__ == "__main__":
    unittest.main()
