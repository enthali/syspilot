#!/usr/bin/env python3
"""Read-only oracle checking changed Sphinx-Needs against a Change Contract.

Exit codes:
    0  No rule violated.
    1  One or more rule violations (sorted "<ID>: <rule>: <detail>" on stdout).
    2  Check could not run (diagnostic on stderr).
"""

from __future__ import annotations

import argparse
import ast
import json
import re
import subprocess
import sys
import tempfile
import tomllib
from pathlib import Path
from typing import Any


class CheckError(Exception):
    """Operational error preventing the check from running (exit code 2)."""


def resolve_ontology_path(conf_path: Path) -> Path:
    """Resolve needs_from_toml from docs/conf.py using AST without executing it."""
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
        raise CheckError(
            f"Cannot resolve needs_from_toml in {conf_path}: {error}. "
            "Pass --ontology explicitly for computed configuration."
        ) from error
    return (conf_path.parent / value).resolve()


def load_ontology(ontology_path: Path) -> tuple[dict[str, str], list[str], set[str]]:
    """Return (directive_by_prefix, sorted_prefixes_longest_first, status_names)."""
    try:
        with ontology_path.open("rb") as ontology_file:
            data = tomllib.load(ontology_file)
    except (OSError, tomllib.TOMLDecodeError) as error:
        raise CheckError(f"Cannot read ontology {ontology_path}: {error}") from error

    needs = data.get("needs")
    if not isinstance(needs, dict):
        raise CheckError(f"Invalid ontology {ontology_path}: [needs] table is missing")

    raw_types = needs.get("types")
    if not isinstance(raw_types, list) or not raw_types:
        raise CheckError(f"Invalid ontology {ontology_path}: [[needs.types]] is missing or empty")

    directive_by_prefix: dict[str, str] = {}
    for entry in raw_types:
        if not isinstance(entry, dict):
            raise CheckError(f"Invalid ontology {ontology_path}: each [[needs.types]] entry must be a table")
        directive = entry.get("directive")
        prefix = entry.get("prefix")
        if not isinstance(directive, str) or not directive.strip():
            raise CheckError(f"Invalid ontology {ontology_path}: every type requires a directive")
        if isinstance(prefix, str) and prefix:
            directive_by_prefix[prefix] = directive.strip()

    if not directive_by_prefix:
        raise CheckError(f"Invalid ontology {ontology_path}: no type defines a non-empty prefix")

    sorted_prefixes = sorted(directive_by_prefix.keys(), key=len, reverse=True)

    if "extra_options" in needs:
        print(
            f"DEPRECATION WARNING: {ontology_path} uses deprecated 'extra_options'; "
            "use '[needs.fields.<name>]' instead.",
            file=sys.stderr,
        )
    if "extra_links" in needs:
        print(
            f"DEPRECATION WARNING: {ontology_path} uses deprecated '[[needs.extra_links]]'; "
            "use '[needs.links.<name>]' instead.",
            file=sys.stderr,
        )

    status_names: set[str] = set()
    fields = needs.get("fields")
    if isinstance(fields, dict):
        status_field = fields.get("status")
        if isinstance(status_field, dict):
            status_schema = status_field.get("schema")
            if isinstance(status_schema, dict) and "enum" in status_schema:
                raw_enum = status_schema["enum"]
                if not isinstance(raw_enum, list):
                    raise CheckError(
                        f"Invalid ontology {ontology_path}: [needs.fields.status.schema].enum must be a list"
                    )
                for name in raw_enum:
                    if isinstance(name, str) and name.strip():
                        status_names.add(name.strip())

    if "statuses" in needs:
        print(
            f"DEPRECATION WARNING: {ontology_path} uses deprecated '[[needs.statuses]]'; "
            "use '[needs.fields.status.schema]' enum instead.",
            file=sys.stderr,
        )
        raw_statuses = needs["statuses"]
        if not isinstance(raw_statuses, list):
            raise CheckError(f"Invalid ontology {ontology_path}: [[needs.statuses]] must be a list")
        for entry in raw_statuses:
            if isinstance(entry, dict) and isinstance(entry.get("name"), str) and entry["name"].strip():
                status_names.add(entry["name"].strip())

    return directive_by_prefix, sorted_prefixes, status_names


def load_needs_json(path: Path) -> dict[str, dict[str, Any]]:
    """Load a Sphinx-Needs needs.json snapshot as {need_id: need_dict}."""
    try:
        raw = json.loads(path.read_text(encoding="utf-8-sig"))
    except (OSError, json.JSONDecodeError) as error:
        raise CheckError(f"Cannot read needs JSON {path}: {error}") from error

    if not isinstance(raw, dict):
        raise CheckError(f"Invalid needs JSON {path}: expected top-level object")

    versions = raw.get("versions")
    if not isinstance(versions, dict) or not versions:
        raise CheckError(f"Invalid needs JSON {path}: missing or empty 'versions' object")

    if "current_version" in raw:
        current_version = raw["current_version"]
        if not isinstance(current_version, str) or current_version not in versions:
            raise CheckError(
                f"Invalid needs JSON {path}: declared current_version "
                f"{current_version!r} is not present in 'versions'"
            )
        version_data = versions[current_version]
    elif "" in versions:
        version_data = versions[""]
    else:
        version_data = next(iter(versions.values()))

    if not isinstance(version_data, dict):
        raise CheckError(f"Invalid needs JSON {path}: version entry must be an object")

    needs = version_data.get("needs")
    if not isinstance(needs, dict):
        raise CheckError(f"Invalid needs JSON {path}: missing 'needs' object")

    result: dict[str, dict[str, Any]] = {}
    for need_id, entry in needs.items():
        if not isinstance(need_id, str) or not need_id:
            raise CheckError(f"Invalid needs JSON {path}: Need ID key must be a non-empty string")
        if not isinstance(entry, dict):
            raise CheckError(
                f"Invalid needs JSON {path}: Need record '{need_id}' must be a JSON object"
            )
        result[need_id] = entry
    return result


def run_git(project_root: Path, args: list[str]) -> str:
    """Run a git command and return stripped stdout, raising CheckError on failure."""
    try:
        result = subprocess.run(
            ["git", *args],
            cwd=project_root,
            capture_output=True,
            text=True,
        )
    except OSError as error:
        raise CheckError(f"Failed to invoke git: {error}") from error
    if result.returncode != 0:
        detail = (result.stderr or result.stdout).strip()
        raise CheckError(f"git {' '.join(args)} failed: {detail}")
    return result.stdout.strip()


def build_needs_snapshot(docs_dir: Path, output_dir: Path) -> Path:
    """Build Sphinx HTML docs into output_dir via uv and return the generated needs.json path."""
    if not docs_dir.is_dir():
        raise CheckError(f"Documentation directory not found: {docs_dir}")

    cmd = ["uv", "run", "sphinx-build", "-b", "html", ".", str(output_dir)]
    try:
        result = subprocess.run(
            cmd,
            cwd=docs_dir,
            capture_output=True,
            text=True,
        )
    except FileNotFoundError as error:
        raise CheckError(
            f"Sphinx build failed in {docs_dir}: 'uv' not found on PATH; cannot run 'uv run sphinx-build'."
        ) from error

    if result.returncode == 0:
        needs_json = output_dir / "needs.json"
        if needs_json.is_file():
            return needs_json
        raise CheckError(
            f"Sphinx build succeeded in {docs_dir} but did not produce {needs_json}"
        )

    detail = "\n".join(
        part for part in (result.stderr.strip(), result.stdout.strip()) if part
    )
    raise CheckError(
        f"Sphinx build failed in {docs_dir} (exit code {result.returncode}): {detail}"
    )


def build_base_and_head_needs(
    project_root: Path, base_ref: str
) -> tuple[dict[str, dict[str, Any]], dict[str, dict[str, Any]]]:
    """Build needs.json for base_ref (temporary worktree) and current HEAD working tree."""
    with tempfile.TemporaryDirectory(prefix="needs-check-") as temp_root:
        temp_path = Path(temp_root)
        head_out = temp_path / "head-html"
        base_wt = temp_path / "base-wt"
        base_out = temp_path / "base-html"

        head_json = build_needs_snapshot(project_root / "docs", head_out)
        head_needs = load_needs_json(head_json)

        run_git(project_root, ["worktree", "add", "--detach", str(base_wt), base_ref])
        try:
            base_json = build_needs_snapshot(base_wt / "docs", base_out)
            base_needs = load_needs_json(base_json)
        finally:
            subprocess.run(
                ["git", "worktree", "remove", "--force", str(base_wt)],
                cwd=project_root,
                capture_output=True,
                text=True,
            )
        return base_needs, head_needs


def split_sections(markdown: str) -> dict[str, str]:
    """Split a Markdown document into sections keyed by heading text (without '#' prefix)."""
    sections: dict[str, str] = {}
    current_heading: str | None = None
    buffer: list[str] = []
    in_fence = False

    for line in markdown.splitlines():
        stripped = line.strip()
        if stripped.startswith("```"):
            in_fence = not in_fence
        if not in_fence:
            match = re.match(r"^(#{2,3})\s+(.*?)\s*$", line)
            if match:
                if current_heading is not None:
                    sections[current_heading] = "\n".join(buffer)
                current_heading = match.group(2).strip()
                buffer = []
                continue
        if current_heading is not None:
            buffer.append(line)

    if current_heading is not None:
        sections[current_heading] = "\n".join(buffer)
    return sections


def split_table_row(line: str) -> list[str]:
    """Split a Markdown table row on unescaped '|' characters."""
    text = line.strip()
    if text.startswith("|"):
        text = text[1:]
    if text.endswith("|") and not text.endswith(r"\|"):
        text = text[:-1]

    cells: list[str] = []
    current: list[str] = []
    i = 0
    while i < len(text):
        ch = text[i]
        if ch == "\\" and i + 1 < len(text) and text[i + 1] == "|":
            current.append("|")
            i += 2
            continue
        if ch == "|":
            cells.append("".join(current).strip())
            current = []
        else:
            current.append(ch)
        i += 1
    cells.append("".join(current).strip())
    return cells


def parse_markdown_table(section_text: str) -> tuple[list[str], list[dict[str, str]]] | None:
    """Parse the first Markdown table in section_text as (headers, list_of_row_dicts)."""
    lines = section_text.splitlines()
    for idx in range(len(lines) - 1):
        header_line = lines[idx].strip()
        sep_line = lines[idx + 1].strip()
        if not header_line.startswith("|") or not sep_line.startswith("|"):
            continue
        sep_cells = split_table_row(sep_line)
        if not sep_cells or not all(re.match(r"^:?-{2,}:?$", cell.strip()) for cell in sep_cells):
            continue

        headers = split_table_row(header_line)
        rows: list[dict[str, str]] = []
        for row_line in lines[idx + 2 :]:
            stripped = row_line.strip()
            if not stripped.startswith("|"):
                break
            values = split_table_row(stripped)
            row = {
                headers[col]: (values[col] if col < len(values) else "")
                for col in range(len(headers))
            }
            rows.append(row)
        return headers, rows
    return None


def strip_md_inline(value: str) -> str:
    """Remove simple Markdown emphasis/code wrappers for field comparison."""
    cleaned = value.strip()
    cleaned = re.sub(r"^\*\*(.*)\*\*$", r"\1", cleaned)
    cleaned = re.sub(r"^`(.*)`$", r"\1", cleaned)
    return cleaned.strip()


def find_section(sections: dict[str, str], title: str) -> str | None:
    """Find a section by exact case-insensitive heading match."""
    target = title.strip().lower()
    for heading, body in sections.items():
        if heading.strip().lower() == target:
            return body
    return None


def find_column(headers: list[str], name: str) -> str | None:
    """Find a table header matching name case-insensitively."""
    target = name.strip().lower()
    for header in headers:
        if header.strip().lower() == target:
            return header
    return None


def has_declared_prefix(token: str, sorted_prefixes: list[str]) -> bool:
    """Return True if token starts with or has a segment-bounded _<prefix> from the ontology."""
    return any(
        token.startswith(prefix) or f"_{prefix}" in token
        for prefix in sorted_prefixes
    )


def _strip_path_code_spans(text: str) -> str:
    """Remove inline code spans that look like paths or filenames with extensions.

    Keeps spans whose only period is trailing sentence punctuation (for example
    ``REQ_MISSING.`` or ``REQ_OTHER_*.``).
    """

    def _replace(match: re.Match[str]) -> str:
        span = match.group(1)
        if "/" in span or "\\" in span or re.search(r"\.[A-Za-z]", span):
            return " "
        return f" {span} "

    return re.sub(r"`([^`]+)`", _replace, text)


def _build_token_patterns(sorted_prefixes: list[str]) -> tuple[re.Pattern[str], re.Pattern[str]]:
    """Build (exact_id_re, wildcard_re) supporting underscore-free declared prefixes."""
    prefix_union = "|".join(re.escape(p) for p in sorted_prefixes)
    exact_id_re = re.compile(
        rf"(?<![A-Z0-9_/\\])("
        rf"(?:[A-Z0-9_]*_)?(?:{prefix_union})[A-Z0-9_]+"
        rf"|[A-Z][A-Z0-9_]*_[A-Z0-9_]+"
        rf")(?![A-Z0-9_*])"
    )
    wildcard_re = re.compile(
        rf"(?<![A-Z0-9_/\\])("
        rf"(?:[A-Z0-9_]*_)?(?:{prefix_union})[A-Z0-9_]*\*"
        rf"|[A-Z][A-Z0-9_]*_\*"
        rf")(?![A-Z0-9_])"
    )
    return exact_id_re, wildcard_re


def _iter_id_tokens(text: str, pattern: re.Pattern[str]):
    """Yield matched tokens, skipping path segments and filename extensions like FOO_BAR.py."""
    for match in pattern.finditer(text):
        after = text[match.end() :]
        if re.match(r"^(?:\.[A-Za-z]|[/\\])", after):
            continue
        yield match.group(1)


def _iter_exact_known_ids(text: str, all_ids: set[str]):
    """Yield exact standalone tokens present in all_ids (handles bare IDs like ROOT)."""
    for match in re.finditer(r"(?<![A-Za-z0-9_/\\*])([A-Z][A-Z0-9_]*)(?![A-Za-z0-9_*])", text):
        after = text[match.end() :]
        if re.match(r"^(?:\.[A-Za-z]|[/\\])", after):
            continue
        token = match.group(1)
        if token in all_ids:
            yield token


def extract_impact_references(
    impact_text: str,
    sorted_prefixes: list[str],
    all_ids: set[str] | None = None,
) -> tuple[set[str], set[str]]:
    """Extract (exact_ids, wildcard_tokens) from the first column of the ### Impact table.

    Prose outside the table and non-first columns are ignored so literal examples
    such as ``PREFIX_*`` do not trigger false violations. Exact IDs present in
    ``all_ids`` are recognized even without a trailing suffix after a declared
    ontology prefix.
    """
    exact_ids: set[str] = set()
    wildcards: set[str] = set()

    table = parse_markdown_table(impact_text)
    if table is None:
        return exact_ids, wildcards

    headers, rows = table
    first_col = headers[0]

    exact_id_re, wildcard_re = _build_token_patterns(sorted_prefixes)

    for row in rows:
        cell = row.get(first_col, "")
        cleaned = _strip_path_code_spans(cell)
        for wildcard in _iter_id_tokens(cleaned, wildcard_re):
            wildcards.add(wildcard)
        for token in _iter_id_tokens(cleaned, exact_id_re):
            if not token.endswith("_"):
                exact_ids.add(token)
        if all_ids:
            for token in _iter_exact_known_ids(cleaned, all_ids):
                exact_ids.add(token)

    return exact_ids, wildcards


def detect_changed_needs(
    base_needs: dict[str, dict[str, Any]],
    head_needs: dict[str, dict[str, Any]],
) -> list[str]:
    """Return sorted IDs new in head or whose status or content differs from base."""
    changed: list[str] = []
    for need_id, head_entry in head_needs.items():
        base_entry = base_needs.get(need_id)
        if base_entry is None:
            changed.append(need_id)
            continue
        if (
            base_entry.get("status") != head_entry.get("status")
            or base_entry.get("content") != head_entry.get("content")
        ):
            changed.append(need_id)
    return sorted(changed)


def check_contract(
    contract_text: str,
    base_needs: dict[str, dict[str, Any]],
    head_needs: dict[str, dict[str, Any]],
    sorted_prefixes: list[str],
    mode: str,
) -> list[str]:
    """Validate Contract against base/head Needs and return sorted violation lines."""
    sections = split_sections(contract_text)

    goals_text = find_section(sections, "Goals")
    if goals_text is None:
        raise CheckError("Contract is missing required '## Goals' section")
    goals_table = parse_markdown_table(goals_text)
    if goals_table is None:
        raise CheckError("Contract '## Goals' section is missing a Markdown table")
    goals_headers, goals_rows = goals_table
    status_col = find_column(goals_headers, "Status")
    if status_col is None:
        raise CheckError("Contract '## Goals' table is missing required 'Status' column")
    goal_col = find_column(goals_headers, "Goal")

    user_validation_status = ""
    if goal_col is not None:
        for row in goals_rows:
            if strip_md_inline(row.get(goal_col, "")).lower() == "user validation":
                user_validation_status = strip_md_inline(row.get(status_col, ""))
                break

    all_ids = set(base_needs.keys()) | set(head_needs.keys())
    changed_ids = detect_changed_needs(base_needs, head_needs)
    violations: list[str] = []

    token_id_re, _wildcard_re = _build_token_patterns(sorted_prefixes)

    # 1. Impact references and coverage (both modes)
    exact_ids: set[str] = set()
    wildcards: set[str] = set()
    impact_text = find_section(sections, "Impact")
    if impact_text is not None:
        exact_ids, wildcards = extract_impact_references(impact_text, sorted_prefixes, all_ids)
        for token in sorted(exact_ids):
            if token not in all_ids:
                if not has_declared_prefix(token, sorted_prefixes):
                    violations.append(
                        f"{token}: impact-unknown-prefix: prefix is not declared in the active ontology"
                    )
                else:
                    violations.append(
                        f"{token}: impact-missing-id: Need ID not found in base or head snapshots"
                    )
        for wildcard in sorted(wildcards):
            stem = wildcard[:-1]
            if not has_declared_prefix(stem, sorted_prefixes):
                violations.append(
                    f"{wildcard}: impact-wildcard-unknown-prefix: wildcard prefix is not declared in the active ontology"
                )
            elif not any(need_id.startswith(stem) for need_id in all_ids):
                violations.append(
                    f"{wildcard}: impact-wildcard-no-match: wildcard matches no Need ID in base or head snapshots"
                )

    for need_id in changed_ids:
        covered = need_id in exact_ids or any(
            need_id.startswith(wildcard[:-1]) for wildcard in wildcards
        )
        if not covered:
            violations.append(
                f"{need_id}: impact-omitted-changed-need: changed Need is not covered by an exact ID or matching wildcard in the Impact table"
            )

    # Parse ### Verification rows
    verification_text = find_section(sections, "Verification")
    verification_ids: set[str] = set()
    user_rows_by_id: dict[str, list[str]] = {}
    if verification_text is not None:
        v_table = parse_markdown_table(verification_text)
        if v_table is not None:
            v_headers, v_rows = v_table
            owner_col = find_column(v_headers, "Owner")
            outcome_col = find_column(v_headers, "Outcome")
            for row in v_rows:
                row_text = " ".join(row.values())
                cleaned_row = _strip_path_code_spans(row_text)
                row_ids = {
                    token
                    for token in _iter_id_tokens(cleaned_row, token_id_re)
                    if not token.endswith("_")
                    and (token in all_ids or has_declared_prefix(token, sorted_prefixes))
                }
                verification_ids.update(row_ids)
                owner = strip_md_inline(row.get(owner_col, "")).lower() if owner_col else ""
                if owner == "user":
                    outcome = strip_md_inline(row.get(outcome_col, "")) if outcome_col else ""
                    for need_id in row_ids:
                        user_rows_by_id.setdefault(need_id, []).append(outcome)

    # 2. Type-to-status mapping (both modes)
    impl_types = {"story", "req", "design", "spec"}
    criteria_types = {"ac", "vc"}
    for need_id in changed_ids:
        entry = head_needs[need_id]
        need_type = str(entry.get("type", "")).strip()
        status = str(entry.get("status", "")).strip()

        if need_type in impl_types:
            if status not in {"implemented", "verified"}:
                violations.append(
                    f"{need_id}: status-mismatch: {need_type} must be 'implemented' or 'verified' (got '{status}')"
                )
        elif need_type in criteria_types:
            if need_id in verification_ids:
                if status != "verified":
                    violations.append(
                        f"{need_id}: status-mismatch: {need_type} named in Verification must be 'verified' (got '{status}')"
                    )
            else:
                if status != "approved":
                    violations.append(
                        f"{need_id}: status-mismatch: {need_type} not named in Verification must be 'approved' (got '{status}')"
                    )

    # 3. after-validation target mode checks
    if mode == "after-validation":
        # Require a non-empty reason in parentheses with no nested parens.
        waived = bool(re.match(r"^n/a\s*\([^()]*\S[^()]*\)$", user_validation_status, re.IGNORECASE))
        checked = bool(
            re.match(r"^checked\s*@\s*[0-9a-f]{7,40}$", user_validation_status)
        )
        if not waived:
            for need_id in changed_ids:
                entry = head_needs[need_id]
                need_type = str(entry.get("type", "")).strip()
                if need_type == "story" and need_id not in user_rows_by_id:
                    violations.append(
                        f"{need_id}: missing-user-verification: changed story is not named in a User-owned Verification row"
                    )
                if need_type in {"story", "ac"} and need_id in user_rows_by_id:
                    outcomes = user_rows_by_id[need_id]
                    if not any(o.lower().startswith("accepted") for o in outcomes):
                        violations.append(
                            f"{need_id}: user-outcome-not-accepted: User-owned Verification Outcome must start with 'accepted'"
                        )
                    if not checked:
                        violations.append(
                            f"{need_id}: user-validation-not-checked: User Validation goal status must be 'checked @ <sha>' (got '{user_validation_status}')"
                        )

    return sorted(violations)


def resolve_contract_path(project_root: Path, contract_arg: str | None) -> Path:
    """Resolve Contract path explicitly or from feature/<name> branch."""
    if contract_arg is not None:
        path = Path(contract_arg)
        return path if path.is_absolute() else (project_root / path).resolve()

    branch = run_git(project_root, ["rev-parse", "--abbrev-ref", "HEAD"])
    if not branch.startswith("feature/") or len(branch) <= len("feature/"):
        raise CheckError(
            f"Current branch '{branch}' is not 'feature/<name>'; pass --contract explicitly."
        )
    name = branch[len("feature/") :]
    return (project_root / "docs" / "changes" / f"{name}.md").resolve()


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Check Sphinx-Needs changed on a feature branch against a Change Contract."
    )
    parser.add_argument(
        "--contract",
        default=None,
        help="Path to the Change Contract Markdown file (defaults to docs/changes/<name>.md on feature/<name>).",
    )
    parser.add_argument(
        "--base",
        default="development",
        help="Base Git ref to compare against when prebuilt snapshots are not supplied (default: development).",
    )
    parser.add_argument(
        "--mode",
        choices=("after-validation", "verification-only"),
        default="after-validation",
        help="Validation mode (default: after-validation).",
    )
    parser.add_argument(
        "--project-root",
        default=None,
        help="Target repository root (default: current working directory).",
    )
    parser.add_argument(
        "--ontology",
        default=None,
        help="Path to the active ontology TOML (default: literal needs_from_toml in docs/conf.py).",
    )
    parser.add_argument(
        "--base-needs",
        default=None,
        help="Prebuilt base needs.json path (must be paired with --head-needs and --contract).",
    )
    parser.add_argument(
        "--head-needs",
        default=None,
        help="Prebuilt head needs.json path (must be paired with --base-needs and --contract).",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)

    has_base = args.base_needs is not None
    has_head = args.head_needs is not None
    if has_base != has_head:
        print(
            "ERROR: --base-needs and --head-needs must be provided together.",
            file=sys.stderr,
        )
        return 2
    if (has_base or has_head) and args.contract is None:
        print(
            "ERROR: --contract is required when using --base-needs and --head-needs.",
            file=sys.stderr,
        )
        return 2

    try:
        project_root = Path(args.project_root).resolve() if args.project_root else Path.cwd().resolve()

        if args.ontology is not None:
            ont_path = Path(args.ontology)
            ontology_path = ont_path if ont_path.is_absolute() else (project_root / ont_path).resolve()
        else:
            ontology_path = resolve_ontology_path(project_root / "docs" / "conf.py")

        _directives, sorted_prefixes, _statuses = load_ontology(ontology_path)

        contract_path = resolve_contract_path(project_root, args.contract)
        try:
            contract_text = contract_path.read_text(encoding="utf-8-sig")
        except OSError as error:
            raise CheckError(f"Cannot read Contract {contract_path}: {error}") from error

        if has_base and has_head:
            base_arg = Path(args.base_needs)
            head_arg = Path(args.head_needs)
            base_path = base_arg if base_arg.is_absolute() else (project_root / base_arg).resolve()
            head_path = head_arg if head_arg.is_absolute() else (project_root / head_arg).resolve()
            base_needs = load_needs_json(base_path)
            head_needs = load_needs_json(head_path)
        else:
            base_needs, head_needs = build_base_and_head_needs(project_root, args.base)

        violations = check_contract(
            contract_text=contract_text,
            base_needs=base_needs,
            head_needs=head_needs,
            sorted_prefixes=sorted_prefixes,
            mode=args.mode,
        )
    except CheckError as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 2

    if violations:
        for line in violations:
            print(line)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
