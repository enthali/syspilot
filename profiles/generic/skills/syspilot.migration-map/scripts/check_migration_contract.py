#!/usr/bin/env python3
"""Lightweight mechanical validator for Migration Contract handoffs and Goal transitions.

Exit codes:
    0  All checks passed.
    1  Rule violation(s) reported on stdout with conflicting field and corrective action.
    2  Unreadable or malformed input reported on stderr.
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

SHA_PATTERN = r"[0-9a-f]{7,40}"
VALID_STATUS_RE = re.compile(
    rf"^(?:open|reopened|n/a(?:\s*\(.*\))?|done\s*@\s*{SHA_PATTERN}|checked\s*@\s*{SHA_PATTERN})$",
    re.IGNORECASE,
)
DONE_RE = re.compile(rf"^done\s*@\s*{SHA_PATTERN}$", re.IGNORECASE)
CHECKED_RE = re.compile(rf"^checked\s*@\s*{SHA_PATTERN}$", re.IGNORECASE)
CURRENT_RESP_RE = re.compile(r"(?m)^\*\*Current responsibility:\*\*\s*(.*?)(?:\s*<br\s*/?>)?\s*$")


class ContractCheckError(Exception):
    """Operational or malformed-input error (exit code 2)."""


def split_sections(markdown: str) -> list[tuple[str, str]]:
    """Split Markdown into ordered (heading, body) pairs (ignoring fenced blocks)."""
    sections: list[tuple[str, str]] = []
    current_heading: str | None = None
    buffer: list[str] = []
    in_fence = False

    for line in markdown.splitlines():
        if line.strip().startswith("```"):
            in_fence = not in_fence
        if not in_fence:
            match = re.match(r"^(#{2,3})\s+(.*?)\s*$", line)
            if match:
                if current_heading is not None:
                    sections.append((current_heading, "\n".join(buffer)))
                current_heading = match.group(2).strip()
                buffer = []
                continue
        if current_heading is not None:
            buffer.append(line)

    if current_heading is not None:
        sections.append((current_heading, "\n".join(buffer)))
    return sections


def extract_preamble(markdown: str) -> str:
    """Return non-fenced lines before the first level-2/3 heading."""
    lines: list[str] = []
    in_fence = False
    for line in markdown.splitlines():
        if line.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        if re.match(r"^(#{2,3})\s+", line):
            break
        lines.append(line)
    return "\n".join(lines)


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
    """Parse the first Markdown table in section_text as (headers, rows)."""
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
        seen_headers: set[str] = set()
        for header in headers:
            norm = header.strip().lower()
            if norm in seen_headers:
                raise ContractCheckError(f"Duplicate column header '{header}' in Markdown table")
            seen_headers.add(norm)
        rows: list[dict[str, str]] = []
        for row_line in lines[idx + 2 :]:
            stripped = row_line.strip()
            if not stripped.startswith("|"):
                break
            values = split_table_row(stripped)
            rows.append(
                {
                    headers[col]: (values[col] if col < len(values) else "")
                    for col in range(len(headers))
                }
            )
        return headers, rows
    return None


def strip_md_inline(value: str) -> str:
    cleaned = value.strip()
    cleaned = re.sub(r"^\*\*(.*)\*\*$", r"\1", cleaned)
    cleaned = re.sub(r"^`(.*)`$", r"\1", cleaned)
    return cleaned.strip()


def find_section(
    sections: list[tuple[str, str]],
    title: str,
    source_label: str = "Contract",
) -> str | None:
    target = title.strip().lower()
    matches = [body for heading, body in sections if heading.strip().lower() == target]
    if len(matches) > 1:
        raise ContractCheckError(
            f"{source_label}: duplicate '## {title}' section ({len(matches)} found)"
        )
    return matches[0] if matches else None


def find_column(headers: list[str], name: str) -> str | None:
    target = name.strip().lower()
    for header in headers:
        if header.strip().lower() == target:
            return header
    return None


def parse_goals(contract_text: str, source_label: str) -> list[dict[str, str]]:
    """Extract normalized Goal rows from ## Goals, raising ContractCheckError if malformed."""
    sections = split_sections(contract_text)
    goals_text = find_section(sections, "Goals", source_label)
    if goals_text is None:
        raise ContractCheckError(f"{source_label}: missing required '## Goals' section")
    table = parse_markdown_table(goals_text)
    if table is None:
        raise ContractCheckError(f"{source_label}: '## Goals' section is missing a Markdown table")
    headers, rows = table
    goal_col = find_column(headers, "Goal")
    checked_col = find_column(headers, "Checked by")
    status_col = find_column(headers, "Status")
    missing = [
        name
        for name, col in (("Goal", goal_col), ("Checked by", checked_col), ("Status", status_col))
        if col is None
    ]
    if missing:
        raise ContractCheckError(
            f"{source_label}: '## Goals' table is missing required column(s): {', '.join(missing)}"
        )
    goals: list[dict[str, str]] = []
    seen_goals: set[str] = set()
    for row in rows:
        goal_name = strip_md_inline(row[goal_col])
        key = goal_name.lower()
        if key in seen_goals:
            raise ContractCheckError(
                f"{source_label}: duplicate Goal '{goal_name}' in '## Goals' table"
            )
        seen_goals.add(key)
        goals.append(
            {
                "goal": goal_name,
                "checked_by": strip_md_inline(row[checked_col]),
                "status": strip_md_inline(row[status_col]),
            }
        )
    return goals


def validate_contract(
    contract_text: str,
    *,
    kind: str,
    recipient: str | None,
    previous_text: str | None,
) -> list[str]:
    """Return sorted violation diagnostics for the Contract (empty list means pass)."""
    violations: list[str] = []
    sections = split_sections(contract_text)

    if kind == "handoff":
        preamble = extract_preamble(contract_text)
        resp_matches = CURRENT_RESP_RE.findall(preamble)
        if not resp_matches:
            raise ContractCheckError("Contract preamble is missing required '**Current responsibility:**' field")
        if len(resp_matches) > 1:
            raise ContractCheckError(
                f"Contract preamble has duplicate '**Current responsibility:**' fields ({len(resp_matches)} found)"
            )
        current_resp = resp_matches[0].strip()
        if not current_resp:
            violations.append(
                "Current responsibility: empty value; set '**Current responsibility:**' to the receiving Actor before handoff."
            )
        elif recipient is not None and current_resp != recipient.strip():
            violations.append(
                f"Current responsibility: '{current_resp}' does not match --recipient '{recipient.strip()}'; "
                "update '**Current responsibility:**' or pass the matching recipient."
            )

        handover_text = find_section(sections, "Handover log")
        if handover_text is not None:
            handover_table = parse_markdown_table(handover_text)
            if handover_table is None:
                if handover_text.strip():
                    raise ContractCheckError(
                        "'## Handover log' section is non-empty but contains no valid Markdown table"
                    )
            else:
                h_headers, h_rows = handover_table
                to_col = find_column(h_headers, "To Actor")
                if to_col is None:
                    raise ContractCheckError("'## Handover log' table is missing required 'To Actor' column")
                if h_rows:
                    last_to = strip_md_inline(h_rows[-1][to_col])
                    if current_resp and last_to != current_resp:
                        violations.append(
                            f"Handover log To Actor: last row transfers to '{last_to}' but "
                            f"'**Current responsibility:**' is '{current_resp}'; "
                            "align the last Handover log row with Current responsibility."
                        )

    current_goals = parse_goals(contract_text, "Contract")
    prev_by_goal: dict[str, str] | None = None
    if previous_text is not None:
        prev_goals = parse_goals(previous_text, "Previous Contract")
        prev_by_goal = {g["goal"].lower(): g["status"] for g in prev_goals}

    for entry in current_goals:
        goal = entry["goal"]
        checked_by = entry["checked_by"]
        status = entry["status"]

        if not VALID_STATUS_RE.match(status):
            violations.append(
                f"Goal '{goal}' Status: invalid syntax '{status}'; use 'open', 'reopened', "
                "'n/a' (optional parenthesized reason), 'done @ <7-40 hex sha>', or 'checked @ <7-40 hex sha>'."
            )
            continue

        if CHECKED_RE.match(status):
            if checked_by in {"", "—", "-"}:
                violations.append(
                    f"Goal '{goal}' Checked by: '{checked_by or '(empty)'}' cannot mark status '{status}'; "
                    "assign a non-'—' checker or use 'done @ <sha>'."
                )
            if prev_by_goal is not None:
                prev_status = prev_by_goal.get(goal.lower())
                if prev_status is None or not (
                    DONE_RE.match(prev_status) or CHECKED_RE.match(prev_status)
                ):
                    shown_prev = prev_status if prev_status is not None else "(missing)"
                    violations.append(
                        f"Goal '{goal}' Status transition: '{shown_prev}' -> '{status}' is invalid; "
                        "record owner 'done @ <sha>' in a prior snapshot before setting 'checked @ <sha>'."
                    )

    return sorted(violations)


def load_base_contract(project_root: Path, contract_path: Path, base_ref: str) -> str:
    try:
        rel_path = contract_path.resolve().relative_to(project_root)
    except ValueError as exc:
        raise ContractCheckError(
            f"Contract path {contract_path} is outside --project-root {project_root}; "
            "cannot resolve Git path for --base."
        ) from exc
    git_spec = f"{base_ref}:{rel_path.as_posix()}"
    try:
        result = subprocess.run(
            ["git", "show", git_spec],
            cwd=project_root,
            capture_output=True,
        )
    except OSError as exc:
        raise ContractCheckError(f"Failed to invoke git for --base {base_ref}: {exc}") from exc
    if result.returncode != 0:
        detail = (
            result.stderr.decode("utf-8", errors="replace")
            or result.stdout.decode("utf-8", errors="replace")
        ).strip()
        raise ContractCheckError(f"git show {git_spec} failed: {detail}")
    try:
        return result.stdout.decode("utf-8-sig")
    except UnicodeDecodeError as exc:
        raise ContractCheckError(
            f"Previous Contract at {git_spec} is not valid UTF-8: {exc}"
        ) from exc


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Validate Migration Contract handoffs and Goal transitions."
    )
    parser.add_argument("contract_md", type=Path, help="Path to the Migration Contract Markdown file.")
    parser.add_argument(
        "--project-root",
        type=Path,
        default=None,
        help="Target repository root (default: current working directory).",
    )
    parser.add_argument(
        "--recipient",
        default=None,
        help="Expected receiving Actor (checked against Current responsibility for --kind handoff).",
    )
    parser.add_argument(
        "--kind",
        choices=("handoff", "consult"),
        default="handoff",
        help="Check kind: 'handoff' (covers HANDOFF and ACK) or 'consult' (no transfer check).",
    )
    parser.add_argument(
        "--previous",
        type=Path,
        default=None,
        help="Previous Contract snapshot Markdown file for Goal-transition validation.",
    )
    parser.add_argument(
        "--base",
        default=None,
        help="Git ref for previous Contract snapshot (e.g. HEAD~1 or development).",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    args = parse_args(argv)
    if args.previous is not None and args.base is not None:
        print(
            "check-migration-contract: --previous and --base are mutually exclusive.",
            file=sys.stderr,
        )
        return 2

    try:
        project_root = (args.project_root or Path.cwd()).resolve()
        if not project_root.is_dir():
            raise ContractCheckError(f"Project root is not a directory: {project_root}")

        contract_path = (
            args.contract_md if args.contract_md.is_absolute() else (project_root / args.contract_md).resolve()
        )
        try:
            contract_text = contract_path.read_text(encoding="utf-8-sig")
        except (OSError, UnicodeDecodeError) as exc:
            raise ContractCheckError(f"Cannot read Contract {contract_path}: {exc}") from exc

        previous_text: str | None = None
        if args.previous is not None:
            prev_path = (
                args.previous if args.previous.is_absolute() else (project_root / args.previous).resolve()
            )
            try:
                previous_text = prev_path.read_text(encoding="utf-8-sig")
            except (OSError, UnicodeDecodeError) as exc:
                raise ContractCheckError(f"Cannot read previous Contract {prev_path}: {exc}") from exc
        elif args.base is not None:
            previous_text = load_base_contract(project_root, contract_path, args.base)

        violations = validate_contract(
            contract_text,
            kind=args.kind,
            recipient=args.recipient,
            previous_text=previous_text,
        )
    except ContractCheckError as exc:
        print(f"check-migration-contract: {exc}", file=sys.stderr)
        return 2

    if violations:
        for line in violations:
            print(line)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
