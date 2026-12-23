"""Compute deterministic migration dependency waves and target completion."""

import argparse
import heapq
import json
import sys
from collections import Counter
from pathlib import Path


class MigrationMapError(Exception):
    """An input or filesystem condition that prevents map generation."""


def _path_list(unit, field):
    value = unit.get(field)
    if isinstance(value, str) and value:
        values = [value]
    elif isinstance(value, list) and value and all(isinstance(item, str) and item for item in value):
        values = value
    else:
        raise MigrationMapError(f"unit {unit.get('id')!r}: {field} must be a non-empty string or string list")
    if any("\x00" in item for item in values):
        raise MigrationMapError(f"unit {unit.get('id')!r}: {field} paths cannot contain NUL")
    return values


def _optional_path_list(unit, field):
    if field not in unit:
        return []
    value = unit[field]
    if isinstance(value, str) and value:
        values = [value]
    elif isinstance(value, list) and all(isinstance(item, str) and item for item in value):
        values = value
    else:
        raise MigrationMapError(f"unit {unit.get('id')!r}: {field} must be a string or string list")
    if any("\x00" in item for item in values):
        raise MigrationMapError(f"unit {unit.get('id')!r}: {field} paths cannot contain NUL")
    if len(set(values)) != len(values):
        raise MigrationMapError(f"unit {unit.get('id')!r}: duplicate path in {field}")
    return values


def _resolve_paths(root, unit_id, values):
    resolved = []
    for value in values:
        candidate = Path(value)
        if candidate.is_absolute():
            raise MigrationMapError(f"unit {unit_id!r}: absolute path is not allowed: {value}")
        path = (root / candidate).resolve()
        try:
            path.relative_to(root)
        except ValueError as exc:
            raise MigrationMapError(f"unit {unit_id!r}: path escapes project root: {value}") from exc
        resolved.append(path)
    return resolved


def load_units(root, map_path):
    path = map_path if map_path.is_absolute() else root / map_path
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError as exc:
        raise MigrationMapError(f"map file does not exist: {map_path}") from exc
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise MigrationMapError(f"cannot parse JSON map {map_path}: {exc}") from exc

    if not isinstance(data, dict):
        raise MigrationMapError("map JSON must be an object")
    raw_units = data.get("units")
    if not isinstance(raw_units, list) or not raw_units:
        raise MigrationMapError("map JSON must contain a non-empty 'units' list")

    units = {}
    for raw in raw_units:
        if not isinstance(raw, dict):
            raise MigrationMapError("every unit must be an object")
        unit_id = raw.get("id")
        if not isinstance(unit_id, str) or not unit_id.strip():
            raise MigrationMapError("every unit id must be a non-empty string")
        if unit_id in units:
            raise MigrationMapError(f"duplicate unit id: {unit_id}")
        deps = raw.get("deps", [])
        if not isinstance(deps, list) or not all(isinstance(dep, str) and dep for dep in deps):
            raise MigrationMapError(f"unit {unit_id!r}: deps must be a string list")
        if unit_id in deps:
            raise MigrationMapError(f"unit {unit_id!r}: dependency on itself is not allowed")
        if len(set(deps)) != len(deps):
            raise MigrationMapError(f"unit {unit_id!r}: duplicate dependency")

        source = _path_list(raw, "source")
        target = _path_list(raw, "target")
        allow_empty = _optional_path_list(raw, "allow_empty")
        source_paths = _resolve_paths(root, unit_id, source)
        target_paths = _resolve_paths(root, unit_id, target)
        allow_empty_paths = _resolve_paths(root, unit_id, allow_empty)
        target_set = set(target_paths)
        if len(set(allow_empty_paths)) != len(allow_empty_paths):
            raise MigrationMapError(f"unit {unit_id!r}: duplicate resolved path in allow_empty")
        for empty_raw, empty_path in zip(allow_empty, allow_empty_paths):
            if empty_path not in target_set:
                raise MigrationMapError(
                    f"unit {unit_id!r}: allow_empty path is not a declared target of this unit: {empty_raw}"
                )
        for source_path in source_paths:
            if not source_path.is_file():
                raise MigrationMapError(f"unit {unit_id!r}: source file does not exist: {source_path}")

        units[unit_id] = {
            "id": unit_id,
            "source": source,
            "target": target,
            "allow_empty": sorted(allow_empty),
            "deps": deps,
            "_source_paths": source_paths,
            "_target_paths": target_paths,
            "_allow_empty_paths": set(allow_empty_paths),
        }

    for unit_id, unit in units.items():
        for dep in unit["deps"]:
            if dep not in units:
                raise MigrationMapError(f"unit {unit_id!r}: unknown dependency: {dep}")
    return units


def strongly_connected_components(units):
    index = 0
    indices = {}
    lowlinks = {}
    stack = []
    on_stack = set()
    components = []

    for unit_id in sorted(units):
        if unit_id in indices:
            continue
        indices[unit_id] = index
        lowlinks[unit_id] = index
        index += 1
        stack.append(unit_id)
        on_stack.add(unit_id)
        frames = [(unit_id, iter(sorted(units[unit_id]["deps"])))]

        while frames:
            node, dependencies = frames[-1]
            try:
                dependency = next(dependencies)
            except StopIteration:
                frames.pop()
                if lowlinks[node] == indices[node]:
                    component = []
                    while True:
                        member = stack.pop()
                        on_stack.remove(member)
                        component.append(member)
                        if member == node:
                            break
                    components.append(sorted(component))
                elif frames:
                    parent = frames[-1][0]
                    if node in on_stack:
                        lowlinks[parent] = min(lowlinks[parent], lowlinks[node])
                continue

            if dependency not in indices:
                indices[dependency] = index
                lowlinks[dependency] = index
                index += 1
                stack.append(dependency)
                on_stack.add(dependency)
                frames.append((dependency, iter(sorted(units[dependency]["deps"]))))
            elif dependency in on_stack:
                lowlinks[node] = min(lowlinks[node], indices[dependency])
    return components


def classify_status(paths, allow_empty_paths=frozenset()):
    if any(not path.is_file() for path in paths):
        return "missing"
    for path in paths:
        if path in allow_empty_paths:
            continue
        if not path.read_bytes().strip():
            return "empty"
    return "done"


def build_report(root, units):
    components = strongly_connected_components(units)
    component_for = {
        unit_id: component_index
        for component_index, component in enumerate(components)
        for unit_id in component
    }
    component_deps = {index: set() for index in range(len(components))}
    for unit_id, unit in units.items():
        own = component_for[unit_id]
        component_deps[own].update(
            component_for[dependency]
            for dependency in unit["deps"]
            if component_for[dependency] != own
        )

    dependents = {index: set() for index in component_deps}
    for component, dependencies in component_deps.items():
        for dependency in dependencies:
            dependents[dependency].add(component)
    remaining = {component: len(dependencies) for component, dependencies in component_deps.items()}
    waves = {component: 0 for component, count in remaining.items() if count == 0}
    ready_components = [(components[component], component) for component in waves]
    heapq.heapify(ready_components)
    while ready_components:
        _, dependency = heapq.heappop(ready_components)
        for dependent in dependents[dependency]:
            waves[dependent] = max(waves.get(dependent, 0), waves[dependency] + 1)
            remaining[dependent] -= 1
            if remaining[dependent] == 0:
                heapq.heappush(ready_components, (components[dependent], dependent))

    statuses = {
        unit_id: classify_status(unit["_target_paths"], unit["_allow_empty_paths"])
        for unit_id, unit in units.items()
    }
    manifest = []
    for unit_id in sorted(units):
        unit = units[unit_id]
        own = component_for[unit_id]
        external_deps = component_deps[own]
        external_unit_ids = {
            member
            for component in external_deps
            for member in components[component]
        }
        manifest.append({
            "id": unit_id,
            "source": unit["source"],
            "target": unit["target"],
            "allow_empty": unit["allow_empty"],
            "deps": sorted(unit["deps"]),
            "wave": waves[own],
            "cyclic": len(components[own]) >= 2,
            "status": statuses[unit_id],
            "ready": statuses[unit_id] != "done" and all(
                statuses[dependency] == "done" for dependency in external_unit_ids
            ),
        })

    batches = []
    for wave in sorted(set(waves.values())):
        for component in sorted(
            (index for index, value in waves.items() if value == wave),
            key=lambda index: components[index],
        ):
            members = components[component]
            batches.append({
                "wave": wave,
                "cyclic": len(members) >= 2,
                "units": members,
            })

    counts = Counter(statuses.values())
    return {
        "project_root": str(root),
        "summary": {
            "units": len(units),
            "batches": len(batches),
            "cyclic": sum(len(component) >= 2 for component in components),
            "missing": counts["missing"],
            "empty": counts["empty"],
            "done": counts["done"],
            "ready": sum(entry["ready"] for entry in manifest),
        },
        "batches": batches,
        "manifest": manifest,
    }


def render_markdown(report):
    def cell(value):
        return str(value).replace("\\", "\\\\").replace("|", "\\|").replace("\r", "<br>").replace("\n", "<br>")

    summary = report["summary"]
    lines = [
        f"# Migration Map: {report['project_root']}",
        "",
        (
            f"Units: {summary['units']} | Batches: {summary['batches']} | "
            f"Missing: {summary['missing']} | Empty: {summary['empty']} | "
            f"Done: {summary['done']} | Ready: {summary['ready']} | "
            f"Cyclic SCCs: {summary['cyclic']}"
        ),
        "",
        "| Wave | Units | Cyclic |",
        "|---|---|---|",
    ]
    for batch in report["batches"]:
        lines.append(
            f"| {batch['wave']} | {cell(', '.join(batch['units']))} | "
            f"{'yes' if batch['cyclic'] else 'no'} |"
        )
    lines.extend(["", "| Unit | Source | Target | Dependencies | Wave | Status | Ready |", "|---|---|---|---|---:|---|---|"])
    for unit in report["manifest"]:
        source = unit["source"] if isinstance(unit["source"], str) else ", ".join(unit["source"])
        target = unit["target"] if isinstance(unit["target"], str) else ", ".join(unit["target"])
        lines.append(
            f"| {cell(unit['id'])} | {cell(source)} | {cell(target)} | "
            f"{cell(', '.join(unit['deps']) or '-')} | "
            f"{unit['wave']} | {unit['status']} | {'yes' if unit['ready'] else 'no'} |"
        )
    return "\n".join(lines) + "\n"


def parse_args(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("map_json", type=Path)
    parser.add_argument("--project-root", type=Path)
    parser.add_argument("--format", choices=("markdown", "json"), default="markdown")
    parser.add_argument("--require-done", action="store_true")
    return parser.parse_args(argv)


def run(argv=None):
    args = parse_args(argv)
    root = (args.project_root or Path.cwd()).resolve()
    if not root.is_dir():
        raise MigrationMapError(f"project root is not a directory: {root}")
    units = load_units(root, args.map_json)
    report = build_report(root, units)
    if args.format == "json":
        print(json.dumps(report, indent=2, sort_keys=True))
    else:
        print(render_markdown(report), end="")
    return 1 if args.require_done and report["summary"]["done"] != report["summary"]["units"] else 0


def main():
    try:
        return run()
    except (MigrationMapError, OSError) as exc:
        print(f"migration-map: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
