#!/usr/bin/env python3
"""Plan a language migration from a file dependency graph.

Four subcommands exist: order, manifest, mark and status. Only the standard
library is used. A command validates everything it reads before it writes, so
a refused run leaves no files behind.
"""

import argparse
import heapq
import sys
from pathlib import Path, PureWindowsPath

ORDER_BANNER = "# migration order, a batch on each line, prerequisites before dependents"
FILE_CYCLE_BANNER = "# strongly connected components > 1 file: {}"
GROUP_CYCLE_BANNER = "# strongly connected components > 1 group: {}"
MANIFEST_HEAD = ("source", "target")
EDGE_HEAD = ("from", "to")
SCAFFOLD, SUPPORT, NONE_TARGET = "scaffold", "support", "none"
RESERVED_SOURCES = (SCAFFOLD, SUPPORT)


class Refusal(Exception):
    """An input problem that ends the run with exit status 1."""


def slurp_lines(path):
    try:
        text = Path(path).read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as problem:
        raise Refusal(f"cannot read {path}: {problem}")
    return [piece.rstrip("\r") for piece in text.split("\n")]


def split_pairs(path, header):
    """Rows of a two-column tab file; the header row is required when `header` is given."""
    lines = slurp_lines(path)
    if header is not None:
        if not lines or tuple(lines[0].split("\t")) != header:
            raise Refusal(f"{path}: missing header '{chr(9).join(header)}'")
        lines = lines[1:]
    pairs = []
    for raw in lines:
        if raw == "":
            continue
        cells = raw.split("\t")
        if len(cells) != 2:
            raise Refusal(f"{path}: every row needs two tab-separated columns, got '{raw}'")
        pairs.append((cells[0], cells[1]))
    return pairs


def split_singles(path):
    return [raw for raw in slurp_lines(path) if raw != ""]


def components_of(vertices, points_to):
    """Strongly connected components, each as a sorted list (iterative Tarjan)."""
    rank, reach, open_set, walk_stack, found = {}, {}, set(), [], []
    tick = 0
    for root in sorted(vertices):
        if root in rank:
            continue
        rank[root] = reach[root] = tick
        tick += 1
        walk_stack.append(root)
        open_set.add(root)
        frames = [(root, iter(sorted(points_to.get(root, ()))))]
        while frames:
            vertex, pending = frames[-1]
            descended = False
            for nxt in pending:
                if nxt not in rank:
                    rank[nxt] = reach[nxt] = tick
                    tick += 1
                    walk_stack.append(nxt)
                    open_set.add(nxt)
                    frames.append((nxt, iter(sorted(points_to.get(nxt, ())))))
                    descended = True
                    break
                if nxt in open_set:
                    reach[vertex] = min(reach[vertex], rank[nxt])
            if descended:
                continue
            frames.pop()
            if frames:
                parent = frames[-1][0]
                reach[parent] = min(reach[parent], reach[vertex])
            if reach[vertex] == rank[vertex]:
                cluster = []
                while True:
                    item = walk_stack.pop()
                    open_set.discard(item)
                    cluster.append(item)
                    if item == vertex:
                        break
                found.append(sorted(cluster))
    return found


def batches_in_order(vertices, points_to):
    """Components, every one after the components it points to; ties go to the smallest first member."""
    parts = components_of(vertices, points_to)
    owner = {item: index for index, part in enumerate(parts) for item in part}
    waiting_on = [set() for _ in parts]
    blocks = [set() for _ in parts]
    for vertex in vertices:
        for target in points_to.get(vertex, ()):
            a, b = owner[vertex], owner[target]
            if a != b:
                waiting_on[a].add(b)
                blocks[b].add(a)
    ready = [(parts[i][0], i) for i in range(len(parts)) if not waiting_on[i]]
    heapq.heapify(ready)
    placed = []
    while ready:
        _, index = heapq.heappop(ready)
        placed.append(parts[index])
        for follower in blocks[index]:
            waiting_on[follower].discard(index)
            if not waiting_on[follower]:
                heapq.heappush(ready, (parts[follower][0], follower))
    return placed


def tab_lines(layers):
    return ["\t".join(batch) for batch in layers]


def cmd_order(opts):
    points_to = {}
    seen = set()
    for source, target in split_pairs(opts.edges, EDGE_HEAD):
        seen.update((source, target))
        if source != target:
            points_to.setdefault(source, set()).add(target)
    if opts.nodes:
        listed = set(split_singles(opts.nodes))
        stray = sorted(seen - listed)
        if stray:
            raise Refusal(f"edge path not listed in {opts.nodes}: {stray[0]}")
        seen |= listed
    layers = batches_in_order(seen, points_to)
    loops = [batch for batch in layers if len(batch) > 1]
    files_out = {
        "order.txt": [ORDER_BANNER] + tab_lines(layers),
        "cycles.txt": [FILE_CYCLE_BANNER.format(len(loops))] + tab_lines(loops),
    }
    if opts.groups:
        group_of = dict(split_pairs(opts.groups, None))
        lost = sorted(seen - set(group_of))
        if lost:
            raise Refusal(f"path missing from {opts.groups}: {lost[0]}")
        group_links = {}
        for source, heads in points_to.items():
            for target in heads:
                if group_of[source] != group_of[target]:
                    group_links.setdefault(group_of[source], set()).add(group_of[target])
        group_names = {group_of[path] for path in seen}
        group_loops = [b for b in batches_in_order(group_names, group_links) if len(b) > 1]
        files_out["group-cycles.txt"] = [GROUP_CYCLE_BANNER.format(len(group_loops))] + tab_lines(group_loops)
    folder = Path(opts.out)
    try:
        folder.mkdir(parents=True, exist_ok=True)
        for name, lines in files_out.items():
            (folder / name).write_text("\n".join(lines) + "\n", encoding="utf-8")
    except OSError as problem:
        raise Refusal(f"cannot write {folder}: {problem}")
    print(f"wrote {opts.out}: {len(layers)} batches")


def parse_substitution(text):
    if "=" not in text:
        raise Refusal(f"--sub must look like OLD=NEW with a non-empty OLD, got '{text}'")
    old, new = text.split("=", 1)
    if not old:
        raise Refusal(f"--sub must look like OLD=NEW with a non-empty OLD, got '{text}'")
    return old, new


def cmd_manifest(opts):
    rules = [parse_substitution(text) for text in opts.sub]
    paths = []
    for raw in slurp_lines(opts.order):
        if raw.strip() == "" or raw.startswith("#"):
            continue
        paths.extend(piece for piece in raw.split("\t") if piece)
    rows = []
    for path in paths:
        derived = path
        for old, new in rules:
            derived = derived.replace(old, new)
        if derived == path:
            raise Refusal(f"derived target equals source: {path}")
        rows.append((path, derived))
    write_manifest(opts.out, rows)
    print(f"wrote {opts.out}: {len(rows)} units")


def write_manifest(path, rows):
    body = ["\t".join(MANIFEST_HEAD)] + ["\t".join(row) for row in rows]
    try:
        Path(path).write_text("\n".join(body) + "\n", encoding="utf-8")
    except OSError as problem:
        raise Refusal(f"cannot write {path}: {problem}")


def vet_target(target):
    if target.strip() == "":
        raise Refusal("a manifest path must not be empty")
    win = PureWindowsPath(target)
    if target.startswith("/") or win.drive or win.root:
        raise Refusal(f"a manifest path must be relative: {target}")
    if ".." in target.replace("\\", "/").split("/"):
        raise Refusal(f"a manifest path must not contain '..': {target}")
    return target


def cmd_status(opts):
    rows = split_pairs(opts.manifest, MANIFEST_HEAD)
    base = Path(opts.root)
    absent = []
    empty = []
    for _, target in rows:
        if target == NONE_TARGET:
            continue
        vet_target(target)
        path = base / target
        if not path.is_file():
            absent.append(target)
        elif path.stat().st_size == 0:
            empty.append(target)
    print(f"done {len(rows) - len(absent) - len(empty)}")
    print(f"missing {len(absent)}")
    for target in absent:
        print(f"missing\t{target}")
    if empty:
        print(f"empty {len(empty)}")
        for target in empty:
            print(f"empty\t{target}")


def cmd_mark(opts):
    option_values = {"none": opts.none, "scaffold": opts.scaffold, "support": opts.support}
    supplied = {key: value for key, value in option_values.items() if value is not None}
    if not supplied:
        raise Refusal("mark needs at least one of --none, --scaffold, --support")
    for key, value in supplied.items():
        if len(value) != 1:
            raise Refusal(f"--{key} may be supplied only once")
    rows = split_pairs(opts.manifest, MANIFEST_HEAD)
    none_sources = supplied.get("none", [[]])[0]
    for source in none_sources:
        hits = [i for i, (src, _) in enumerate(rows) if src == source and src not in RESERVED_SOURCES]
        if len(hits) != 1:
            raise Refusal(f"--none source must name exactly one unit row: {source}")
        rows[hits[0]] = (source, NONE_TARGET)
    taken = {target for _, target in rows}
    added = 0
    for role in (SCAFFOLD, SUPPORT):
        for target in supplied.get(role, [[]])[0]:
            vet_target(target)
            if target in taken:
                raise Refusal(f"target already in the manifest: {target}")
            taken.add(target)
            rows.append((role, target))
            added += 1
    write_manifest(opts.manifest, rows)
    print(f"wrote {opts.manifest}: {len(none_sources)} none, {added} appended")


def make_cli():
    parser = argparse.ArgumentParser(prog="migration_map", description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)

    order = commands.add_parser("order", help="sort files into batches, prerequisites first")
    order.add_argument("--edges", required=True)
    order.add_argument("--out", required=True)
    order.add_argument("--nodes")
    order.add_argument("--groups")
    order.set_defaults(run=cmd_order)

    manifest = commands.add_parser("manifest", help="derive the work manifest from an order file")
    manifest.add_argument("--order", required=True)
    manifest.add_argument("--out", required=True)
    manifest.add_argument("--sub", action="append", default=[], metavar="OLD=NEW", help="text replacement for the target path")
    manifest.set_defaults(run=cmd_manifest)

    mark = commands.add_parser("mark", help="flag rows as none, or append scaffold and support rows")
    mark.add_argument("--manifest", required=True)
    for flag in ("none", "scaffold", "support"):
        mark.add_argument(f"--{flag}", action="append", nargs="+")
    mark.set_defaults(run=cmd_mark)

    status = commands.add_parser("status", help="report which manifest targets exist on disk")
    status.add_argument("--manifest", required=True)
    status.add_argument("--root", required=True)
    status.set_defaults(run=cmd_status)
    return parser


def entry(argv=None):
    opts = make_cli().parse_args(argv)
    try:
        opts.run(opts)
    except Refusal as problem:
        print(f"migration_map: {problem}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(entry())
