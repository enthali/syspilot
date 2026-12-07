import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


SCRIPT = (
    Path(__file__).resolve().parents[1]
    / ".github" / "skills" / "syspilot.migration-map" / "scripts" / "migration_map.py"
)
ORDER_HEADER = "# migration order, a batch on each line, prerequisites before dependents\n"


class MigrationMapTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp_dir.cleanup)
        self.root = Path(self.temp_dir.name)

    def write(self, name, text):
        path = self.root / name
        path.write_text(text, encoding="utf-8")
        return path

    def edges(self, *pairs):
        return self.write("edges.tsv", "from\tto\n" + "".join(f"{a}\t{b}\n" for a, b in pairs))

    def run_cli(self, *args):
        return subprocess.run([sys.executable, str(SCRIPT), *args], capture_output=True, text=True)

    def order(self, edges, *extra):
        out = self.root / "out"
        result = self.run_cli("order", "--edges", str(edges), "--out", str(out), *extra)
        self.assertEqual(result.returncode, 0, result.stderr)
        return out

    def assert_fails_without_output(self, result, target, message):
        self.assertEqual(result.returncode, 1)
        self.assertIn(message, result.stderr)
        self.assertFalse(target.exists())

    def test_order_puts_dependencies_first_and_is_deterministic(self):
        edges = self.edges(("a", "b"), ("b", "c"), ("a", "b"), ("x", "y"))
        nodes = self.write("nodes.txt", "a\nb\nc\nx\ny\nlone\n")
        first = (self.order(edges, "--nodes", str(nodes)) / "order.txt").read_bytes()
        second = (self.order(edges, "--nodes", str(nodes)) / "order.txt").read_bytes()
        self.assertEqual(first, second)
        self.assertEqual(first.decode(), ORDER_HEADER + "c\nb\na\nlone\ny\nx\n")

    def test_cycle_is_one_batch_and_self_edge_is_ignored(self):
        out = self.order(self.edges(("a", "b"), ("b", "c"), ("c", "a"), ("d", "d"), ("d", "a")))
        self.assertEqual((out / "order.txt").read_text(), ORDER_HEADER + "a\tb\tc\nd\n")
        self.assertEqual(
            (out / "cycles.txt").read_text(), "# strongly connected components > 1 file: 1\na\tb\tc\n"
        )

    def test_group_cycles_are_reported_apart_from_file_cycles(self):
        edges = self.edges(("a1", "b1"), ("b2", "a2"), ("a1", "a2"))
        groups = self.write("groups.tsv", "a1\tA\na2\tA\nb1\tB\nb2\tB\n")
        out = self.order(edges, "--groups", str(groups))
        self.assertEqual((out / "cycles.txt").read_text(), "# strongly connected components > 1 file: 0\n")
        self.assertEqual(
            (out / "group-cycles.txt").read_text(), "# strongly connected components > 1 group: 1\nA\tB\n"
        )

    def test_manifest_follows_the_order_and_refuses_unchanged_targets(self):
        order = self.write("order.txt", ORDER_HEADER + "pkg/b.py\npkg/a.py\tpkg/c.py\n\n")
        out = self.root / "manifest.tsv"
        result = self.run_cli("manifest", "--order", str(order), "--out", str(out),
                              "--sub", "pkg/=ts/", "--sub", ".py=.ts")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(
            out.read_text(),
            "source\ttarget\npkg/b.py\tts/b.ts\npkg/a.py\tts/a.ts\npkg/c.py\tts/c.ts\n",
        )
        refused = self.root / "refused.tsv"
        result = self.run_cli("manifest", "--order", str(order), "--out", str(refused), "--sub", "zzz=y")
        self.assert_fails_without_output(result, refused, "derived target equals source")

    def test_order_failures_are_explicit_and_leave_no_output(self):
        out = self.root / "out"
        cases = {
            "missing file": (self.root / "none.tsv", "cannot read"),
            "missing header": (self.write("h.tsv", "a\tb\n"), "missing header"),
            "one column": (self.write("c.tsv", "from\tto\na\n"), "two tab-separated columns"),
        }
        for name, (edges, message) in cases.items():
            with self.subTest(case=name):
                result = self.run_cli("order", "--edges", str(edges), "--out", str(out))
                self.assert_fails_without_output(result, out, message)
        edges = self.edges(("a", "b"))
        nodes = self.write("nodes.txt", "a\n")
        result = self.run_cli("order", "--edges", str(edges), "--out", str(out), "--nodes", str(nodes))
        self.assert_fails_without_output(result, out, "not listed")
        groups = self.write("groups.tsv", "a\tA\n")
        result = self.run_cli("order", "--edges", str(edges), "--out", str(out), "--groups", str(groups))
        self.assert_fails_without_output(result, out, "missing from")

    def test_manifest_rejects_bad_substitutions(self):
        order = self.write("order.txt", "a.py\n")
        out = self.root / "manifest.tsv"
        for bad in ("no-equals", "=x"):
            with self.subTest(sub=bad):
                result = self.run_cli("manifest", "--order", str(order), "--out", str(out), "--sub", bad)
                self.assert_fails_without_output(result, out, "--sub must look like")
        result = self.run_cli("manifest", "--order", str(self.root / "none"), "--out", str(out))
        self.assert_fails_without_output(result, out, "cannot read")


    def manifest(self, *rows):
        return self.write("manifest.tsv", "source\ttarget\n" + "".join(f"{s}\t{t}\n" for s, t in rows))

    def test_status_counts_files_on_disk_and_lists_missing_in_order(self):
        manifest = self.manifest(("a.py", "a.go"), ("b.py", "b.go"), ("c.py", "none"), ("scaffold", "go.mod"))
        (self.root / "a.go").write_text("x")
        result = self.run_cli("status", "--manifest", str(manifest), "--root", str(self.root))
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, "done 2\nmissing 2\nmissing\tb.go\nmissing\tgo.mod\n")

    def test_status_reports_an_empty_target_apart_and_does_not_count_it_done(self):
        manifest = self.manifest(("a.py", "a.go"), ("b.py", "b.go"))
        (self.root / "a.go").write_text("")
        (self.root / "b.go").write_text("x")
        result = self.run_cli("status", "--manifest", str(manifest), "--root", str(self.root))
        self.assertEqual(result.stdout, "done 1\nmissing 0\nempty 1\nempty\ta.go\n")

    def test_status_fails_on_missing_manifest(self):
        result = self.run_cli("status", "--manifest", str(self.root / "none.tsv"), "--root", str(self.root))
        self.assertEqual(result.returncode, 1)
        self.assertIn("cannot read", result.stderr)

    def test_mark_sets_none_and_appends_rows_keeping_the_rest(self):
        manifest = self.manifest(("a.py", "a.go"), ("b.py", "b.go"))
        result = self.run_cli("mark", "--manifest", str(manifest), "--none", "a.py", "--scaffold", "go.mod", "--support", "io.go")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(
            manifest.read_text(),
            "source\ttarget\na.py\tnone\nb.py\tb.go\nscaffold\tgo.mod\nsupport\tio.go\n",
        )

    def test_mark_option_given_twice_is_an_error(self):
        manifest = self.manifest(("a.py", "a.go"))
        before = manifest.read_text()
        result = self.run_cli("mark", "--manifest", str(manifest), "--scaffold", "x.go", "--scaffold", "y.go")
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(manifest.read_text(), before)

    def test_none_source_must_match_exactly_one_unit_row(self):
        manifest = self.manifest(("a.py", "a.go"), ("a.py", "b.go"))
        result = self.run_cli("mark", "--manifest", str(manifest), "--none", "a.py")
        self.assertEqual(result.returncode, 1)

    def test_status_rejects_bad_paths_and_ignores_directories(self):
        manifest = self.manifest(("a.py", "pkg"))
        (self.root / "out" / "pkg").mkdir(parents=True)
        result = self.run_cli("status", "--manifest", str(manifest), "--root", str(self.root / "out"))
        self.assertEqual((result.returncode, result.stdout.splitlines()[:2]), (0, ["done 0", "missing 1"]))
        for target in ("/x.go", "../x.go", " ", "a\\..\\x.go", "C:x.go"):
            bad = self.manifest(("a.py", target))
            result = self.run_cli("status", "--manifest", str(bad), "--root", str(self.root / "out"))
            self.assertEqual(result.returncode, 1, target)

    def test_mark_errors_leave_the_manifest_unchanged(self):
        manifest = self.manifest(("a.py", "a.go"), ("scaffold", "go.mod"))
        before = manifest.read_text()
        cases = [
            ("--none", "x.py"),
            ("--none", "scaffold"),
            ("--scaffold", "go.mod"),
            ("--support", "a.go"),
            ("--scaffold", "/abs/x.go"),
            ("--scaffold", "../x.go"),
            ("--scaffold", "a/../x.go"),
            ("--scaffold", "a\\..\\x.go"),
            ("--scaffold", "C:x.go"),
            ("--scaffold", "\\\\host\\share\\x.go"),
            ("--scaffold", "new.go", "--support", " "),
            ("--none", "a.py", "--support", "io.go", "io.go"),
        ]
        for case in cases:
            with self.subTest(case=case):
                result = self.run_cli("mark", "--manifest", str(manifest), *case)
                self.assertEqual(result.returncode, 1)
                self.assertTrue(result.stderr)
                self.assertEqual(manifest.read_text(), before)
        result = self.run_cli("mark", "--manifest", str(manifest))
        self.assertEqual(result.returncode, 1)
        self.assertEqual(manifest.read_text(), before)


if __name__ == "__main__":
    unittest.main()
