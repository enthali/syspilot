#!/usr/bin/env python3
"""
Sphinx-Needs Link Discovery Script

Simple script to query Sphinx-Needs elements and their links.
Reads from _build/html/needs_id/*.json after sphinx-build.

For commercial/fast solution with live parsing, see ubiTrace from Useblocks.

Usage:
    python .github/skills/syspilot.impact-python/scripts/get_need_links.py <NEED_ID> [--depth N] [--direction in|out|both]
    python .github/skills/syspilot.impact-python/scripts/get_need_links.py SYSPILOT_US_CORE_SPEC_AS_CODE --depth 2
    python .github/skills/syspilot.impact-python/scripts/get_need_links.py SYSPILOT_REQ_CHG_ANALYSIS_AGENT --direction out

Links: SYSPILOT_SPEC_INST_FILE_OWNERSHIP
"""

import argparse
import ast
import json
import subprocess
import sys
import tomllib
from pathlib import Path

# The installed skill location is actor-runtime state; the target is the caller's repository.
PROJECT_ROOT = Path.cwd().resolve()
DOCS_DIR = PROJECT_ROOT / "docs"
NEEDS_ID_DIR = DOCS_DIR / "_build" / "html" / "needs_id"


def resolve_ontology_path(conf_path: Path | None = None) -> Path:
    conf_path = conf_path or DOCS_DIR / "conf.py"
    try:
        configuration = ast.parse(conf_path.read_text(encoding="utf-8-sig"))
        binding = None
        for statement in configuration.body:
            if isinstance(statement, ast.Assign) and any(
                isinstance(target, ast.Name) and target.id == "needs_from_toml"
                for target in statement.targets
            ):
                binding = statement.value
            elif (
                isinstance(statement, ast.AnnAssign)
                and isinstance(statement.target, ast.Name)
                and statement.target.id == "needs_from_toml"
            ):
                binding = statement.value
        value = ast.literal_eval(binding) if binding is not None else None
        if not isinstance(value, str) or not value.strip():
            raise ValueError("needs_from_toml must be a non-empty literal string")
    except (OSError, SyntaxError, ValueError, TypeError) as error:
        raise ValueError(
            f"Cannot resolve needs_from_toml in {conf_path}: {error}. "
            "Pass --ontology explicitly for computed configuration."
        ) from error
    return (conf_path.parent / value).resolve()


def ensure_build(needs_dir: Path, docs_dir: Path = DOCS_DIR) -> bool:
    """Run uv run sphinx-build if needs_id directory is missing or empty.

    Returns True if build was needed and successful.
    """
    if needs_dir.exists() and any(needs_dir.glob("*.json")):
        return True

    print("Building docs (needs_id not found)...", file=sys.stderr)

    cmd = ["uv", "run", "sphinx-build", "-b", "html", ".", "_build/html"]
    try:
        result = subprocess.run(
            cmd,
            cwd=docs_dir,
            capture_output=True,
            text=True,
        )
    except FileNotFoundError:
        print(
            "ERROR: 'uv' not found on PATH; cannot run 'uv run sphinx-build'.",
            file=sys.stderr,
        )
        return False

    if result.returncode == 0:
        print("Build complete.", file=sys.stderr)
        return True

    detail = "\n".join(
        part for part in (result.stderr.strip(), result.stdout.strip()) if part
    )
    print(
        f"ERROR: 'uv run sphinx-build' failed (exit code {result.returncode}): {detail}",
        file=sys.stderr,
    )
    return False


def load_link_options(ontology_path: Path) -> list[str]:
    """Load all configured link option names from the active ontology.

    Supports both modern [needs.links.<name>] and legacy [[needs.extra_links]]
    (unioning distinct link names when both appear) and emits deprecation
    warnings to stderr for legacy keys.
    """
    try:
        with ontology_path.open("rb") as ontology_file:
            ontology = tomllib.load(ontology_file)
    except (OSError, tomllib.TOMLDecodeError) as error:
        raise ValueError(f"Cannot read ontology {ontology_path}: {error}") from error

    needs = ontology.get("needs")
    if not isinstance(needs, dict):
        raise ValueError(f"Invalid ontology {ontology_path}: [needs] table is missing")

    if "extra_options" in needs:
        print(
            f"DEPRECATION WARNING: {ontology_path} uses deprecated 'extra_options'; "
            "use '[needs.fields.<name>]' instead.",
            file=sys.stderr,
        )
    if "statuses" in needs:
        print(
            f"DEPRECATION WARNING: {ontology_path} uses deprecated '[[needs.statuses]]'; "
            "use '[needs.fields.status.schema]' enum instead.",
            file=sys.stderr,
        )

    options: list[str] = []
    seen: set[str] = set()

    if "links" in needs:
        modern_links = needs["links"]
        if not isinstance(modern_links, dict):
            raise ValueError(
                f"Invalid ontology {ontology_path}: [needs.links] must be a table"
            )
        for option, config in modern_links.items():
            if not isinstance(option, str) or not option or not isinstance(config, dict):
                raise ValueError(
                    f"Invalid ontology {ontology_path}: every [needs.links] entry must be a table keyed by option name"
                )
            if option not in seen:
                seen.add(option)
                options.append(option)

    if "extra_links" in needs:
        print(
            f"DEPRECATION WARNING: {ontology_path} uses deprecated '[[needs.extra_links]]'; "
            "use '[needs.links.<name>]' instead.",
            file=sys.stderr,
        )
        extra_links = needs["extra_links"]
        if not isinstance(extra_links, list):
            raise ValueError(
                f"Invalid ontology {ontology_path}: [needs] extra_links must be a list"
            )
        for link in extra_links:
            option = link.get("option") if isinstance(link, dict) else None
            if not isinstance(option, str) or not option:
                raise ValueError(
                    f"Invalid ontology {ontology_path}: every extra link needs an option"
                )
            if option not in seen:
                seen.add(option)
                options.append(option)

    return options


def get_need(need_id: str, needs_dir: Path) -> dict | None:
    """Get a single need by ID from its JSON file."""
    json_file = needs_dir / f"{need_id}.json"

    if not json_file.exists():
        return None

    with open(json_file, encoding="utf-8") as f:
        data = json.load(f)

    # Extract the need from the nested structure
    # Structure: {versions: {"": {needs: {NEED_ID: {...}}}}}
    versions = data.get("versions", {})
    for version_data in versions.values():
        needs = version_data.get("needs", {})
        if need_id in needs:
            return needs[need_id]

    return None


def linked_ids(need: dict, link_options: list[str], direction: str) -> list[str]:
    """Return de-duplicated linked IDs for standard and configured link fields."""
    suffix = "_back" if direction == "in" else ""
    fields = [f"links{suffix}", *(f"{option}{suffix}" for option in link_options)]
    return sorted(
        {
            linked_id
            for field in fields
            for linked_id in need.get(field, [])
            if isinstance(linked_id, str)
        }
    )


def linked_edges(need: dict, link_options: list[str], direction: str) -> list[dict]:
    """Return typed relationship pairs in the requested direction."""
    suffix = "_back" if direction == "in" else ""
    options = ["links", *link_options]
    edges = set()
    for option in options:
        for linked_id in need.get(f"{option}{suffix}", []):
            if not isinstance(linked_id, str):
                continue
            source, target = (
                (linked_id, need["id"])
                if direction == "in"
                else (need["id"], linked_id)
            )
            edges.add((source, target, option, direction))
    return [
        {
            "source": source,
            "target": target,
            "option": option,
            "direction": edge_direction,
        }
        for source, target, option, edge_direction in sorted(edges)
    ]


def get_links(
    need_id: str,
    needs_dir: Path,
    link_options: list[str],
    direction: str = "both",
) -> dict:
    """Get outgoing and/or incoming links for a need.

    Args:
        need_id: The Sphinx-Needs ID (e.g., "SYSPILOT_REQ_EVT_001")
        direction: "in" (incoming), "out" (outgoing), or "both"

    Returns:
        Dict with id, type, title, status, and requested links
    """
    need = get_need(need_id, needs_dir)

    if not need:
        return {"error": f"Need {need_id} not found"}

    result = {
        "id": need_id,
        "type": need.get("type"),
        "type_name": need.get("type_name"),
        "title": need.get("title"),
        "status": need.get("status"),
        "docname": need.get("docname"),
    }

    if direction in ("out", "both"):
        result["links_outgoing"] = linked_ids(need, link_options, "out")

    if direction in ("in", "both"):
        result["links_incoming"] = linked_ids(need, link_options, "in")

    return result


def trace_impact(
    need_id: str,
    needs_dir: Path,
    link_options: list[str],
    depth: int = 2,
    direction: str = "out",
) -> dict:
    """Trace impact to given depth.

    Args:
        need_id: Starting point
        depth: How many levels to traverse (default 2)
        direction: "out" (follow links), "in" (follow links_back), "both"

    Returns:
        Nested dict showing impact tree
    """
    minimum_depth_by_id: dict[str, int] = {}

    def trace(nid: str, current_depth: int) -> dict:
        previous_depth = minimum_depth_by_id.get(nid)
        if current_depth > depth or (
            previous_depth is not None and previous_depth <= current_depth
        ):
            return {"id": nid, "truncated": True}

        minimum_depth_by_id[nid] = current_depth
        need = get_need(nid, needs_dir)

        if not need:
            return {"id": nid, "error": "not found"}

        result = {
            "id": nid,
            "type": need.get("type"),
            "title": need.get("title"),
            "status": need.get("status"),
        }

        if current_depth < depth:
            # Get children based on direction
            if direction in ("out", "both"):
                children_out = linked_ids(need, link_options, "out")
                if children_out:
                    result["links"] = [
                        trace(c, current_depth + 1) for c in children_out
                    ]

            if direction in ("in", "both"):
                children_in = linked_ids(need, link_options, "in")
                if children_in:
                    result["linked_from"] = [
                        trace(c, current_depth + 1) for c in children_in
                    ]

        return result

    return trace(need_id, 0)


def trace_typed_edges(
    need_id: str,
    needs_dir: Path,
    link_options: list[str],
    depth: int = 2,
    direction: str = "out",
) -> list[dict]:
    """Return typed edges using the same minimum-depth traversal semantics."""
    minimum_depth_by_id = {need_id: 0}
    pending = [(need_id, 0)]
    discovered_edges: dict[tuple[str, str, str], dict] = {}

    while pending:
        current_id, current_depth = pending.pop(0)
        if current_depth >= depth:
            continue
        need = get_need(current_id, needs_dir)
        if not need:
            continue

        requested_directions = (
            ("out", "in") if direction == "both" else (direction,)
        )
        for edge_direction in requested_directions:
            for edge in linked_edges(need, link_options, edge_direction):
                edge_key = (edge["source"], edge["target"], edge["option"])
                neighbor_id = (
                    edge["source"] if edge_direction == "in" else edge["target"]
                )
                neighbor_depth = current_depth + 1
                existing_edge = discovered_edges.get(edge_key)
                if existing_edge is None or neighbor_depth < existing_edge["depth"]:
                    discovered_edges[edge_key] = {**edge, "depth": neighbor_depth}
                previous_depth = minimum_depth_by_id.get(neighbor_id)
                if previous_depth is None or neighbor_depth < previous_depth:
                    minimum_depth_by_id[neighbor_id] = neighbor_depth
                    pending.append((neighbor_id, neighbor_depth))

    return [discovered_edges[key] for key in sorted(discovered_edges)]


def get_all_linked_ids(
    need_id: str,
    needs_dir: Path,
    link_options: list[str],
    depth: int = 2,
    direction: str = "out",
) -> list[str]:
    """Get flat list of all linked IDs within depth.

    Useful for quickly getting all impacted elements.
    """
    result = trace_impact(need_id, needs_dir, link_options, depth, direction)

    ids = set()

    def extract_ids(node: dict):
        if "id" in node and not node.get("truncated"):
            ids.add(node["id"])
        for child in node.get("links", []):
            extract_ids(child)
        for child in node.get("linked_from", []):
            extract_ids(child)

    extract_ids(result)
    ids.discard(need_id)  # Remove the starting point

    return sorted(ids)


def main():
    parser = argparse.ArgumentParser(
        description="Query Sphinx-Needs elements and their links"
    )
    parser.add_argument("need_id", help="The Need ID to query (e.g., SYSPILOT_US_CORE_SPEC_AS_CODE)")
    parser.add_argument(
        "--depth", "-d", type=int, default=2,
        help="How many levels to traverse (default: 2)"
    )
    parser.add_argument(
        "--direction", "-r", choices=["in", "out", "both"], default="both",
        help="Link direction: in (incoming), out (outgoing), both (default)"
    )
    parser.add_argument(
        "--flat", "-f", action="store_true",
        help="Return flat list of IDs instead of tree"
    )
    parser.add_argument(
        "--simple", "-s", action="store_true",
        help="Simple output: just links for the given ID"
    )
    parser.add_argument(
        "--typed", action="store_true",
        help="Return typed relationship pairs instead of the default output"
    )
    parser.add_argument(
        "--ontology", type=Path,
        help="Active ontology TOML path (default: needs_from_toml in docs/conf.py)"
    )
    parser.add_argument(
        "--project-root", type=Path,
        help="Target repository root (default: current working directory)"
    )
    parser.add_argument(
        "--needs-dir", type=Path,
        help="Built per-ID Needs JSON directory"
    )
    parser.add_argument(
        "--no-build", action="store_true",
        help="Do not attempt a documentation build when Needs data is missing"
    )

    args = parser.parse_args()
    project_root = (args.project_root or Path.cwd()).resolve()
    docs_dir = project_root / "docs"
    needs_dir = args.needs_dir or docs_dir / "_build" / "html" / "needs_id"

    try:
        ontology_path = args.ontology if args.ontology is not None else resolve_ontology_path(docs_dir / "conf.py")
        link_options = load_link_options(ontology_path)
    except ValueError as error:
        print(f"ERROR: {error}", file=sys.stderr)
        sys.exit(2)

    if not needs_dir.exists() or not any(needs_dir.glob("*.json")):
        build_succeeded = not args.no_build and ensure_build(needs_dir, docs_dir)
        data_available = needs_dir.exists() and any(
            needs_dir.glob("*.json")
        )
        if not build_succeeded or not data_available:
            print(
                f"ERROR: Needs data not available at {needs_dir}",
                file=sys.stderr,
            )
            sys.exit(3)

    if get_need(args.need_id, needs_dir) is None:
        print(f"ERROR: Need {args.need_id} not found", file=sys.stderr)
        sys.exit(4)

    if args.typed:
        result = {
            "id": args.need_id,
            "direction": args.direction,
            "depth": args.depth,
            "edges": trace_typed_edges(
                args.need_id,
                needs_dir,
                link_options,
                args.depth,
                args.direction,
            ),
        }
    elif args.simple:
        result = get_links(
            args.need_id, needs_dir, link_options, args.direction
        )
    elif args.flat:
        result = get_all_linked_ids(
            args.need_id,
            needs_dir,
            link_options,
            args.depth,
            args.direction,
        )
    else:
        result = trace_impact(
            args.need_id,
            needs_dir,
            link_options,
            args.depth,
            args.direction,
        )

    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
