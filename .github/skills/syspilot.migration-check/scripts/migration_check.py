#!/usr/bin/env python3
"""Read-only check of a Migration Contract instance (standard library only)."""

import argparse
import re
import sys
from pathlib import Path

GATE_SECTION = "Artifacts, Ownership And Process Gates"
EVIDENCE_SECTION = "Phase Evidence"
DEVIATION_SECTION = "Deviation Log"
GATE_STATUSES = ("pending", "approved", "not applicable")
PHASE_STATUSES = ("pending", "complete", "not applicable")
RESULTS = ("passed", "failed", "unsupported", "not verified")
SATISFIED = ("approved", "not applicable")


class InputError(Exception):
    pass


def split_row(line):
    body = line.strip()
    body = body[1:] if body.startswith("|") else body
    body = body[:-1] if body.endswith("|") and not body.endswith("\\|") else body
    return [cell.strip().replace("\\|", "|") for cell in re.split(r"(?<!\\)\|", body)]


def read_tables(lines):
    """Return ({section: [(line number, cells)]}, {section: heading line}) for the three sections."""
    wanted = (GATE_SECTION, EVIDENCE_SECTION, DEVIATION_SECTION)
    tables = {}
    headings = {}
    current = None
    header_seen = False
    for number, line in enumerate(lines, 1):
        heading = re.match(r"^#{1,6}\s+(.*?)\s*$", line)
        if heading:
            current = heading.group(1) if heading.group(1) in wanted else None
            if current:
                tables.setdefault(current, [])
                headings.setdefault(current, number)
            header_seen = False
            continue
        if current is None or not line.lstrip().startswith("|"):
            continue
        cells = split_row(line)
        if all(re.fullmatch(r":?-+:?", cell) or not cell for cell in cells) and any(cells):
            continue
        if not header_seen:
            header_seen = True
            continue
        tables[current].append((number, cells))
    return tables, headings


def cell(cells, index):
    return cells[index] if index < len(cells) else ""


def normal_status(text):
    text = text.strip().strip("`").strip()
    return re.sub(r"\s*\(.*\)$", "", text) if text.startswith("not applicable") else text


def choice_hint(status):
    return " (a list of choices: keep the one value that holds now)" if " / " in status else ""


def phase_of(cells):
    found = re.match(r"(?:Phase\s+)?(\d+)\b", cell(cells, 0))
    return int(found.group(1)) if found else None


def probe_gate(cells):
    found = re.match(r"probe:\s*gate\s*(\d+)\b", cell(cells, 1).lower())
    return int(found.group(1)) if found else None


def check(lines, request_gate=None):
    tables, headings = read_tables(lines)
    for section in (GATE_SECTION, EVIDENCE_SECTION, DEVIATION_SECTION):
        if section not in tables:
            raise InputError(f"section {section!r} not found")
    violations = []

    def report(number, code, text):
        violations.append((number, code, text))

    gates, phases = {}, {}
    release = None
    for number, cells in tables[GATE_SECTION]:
        name, status = cell(cells, 0), normal_status(cell(cells, 4))
        gate = re.match(r"Gate (\d+)\b", name)
        phase = re.match(r"Phase (\d+)\b", name)
        if gate:
            if int(gate.group(1)) in gates:
                report(number, "STATUS", f"{name.split(':')[0]} has a second row")
            gates[int(gate.group(1))] = (number, status)
            if status not in GATE_STATUSES:
                report(number, "STATUS", f"{name.split(':')[0]}: invalid status {status!r}{choice_hint(status)}")
        elif phase:
            if int(phase.group(1)) in phases:
                report(number, "STATUS", f"{name.split(':')[0]} has a second row")
            phases[int(phase.group(1))] = (number, status)
            if status not in PHASE_STATUSES:
                report(number, "STATUS", f"{name.split(':')[0]}: invalid status {status!r}{choice_hint(status)}")
        elif name == "Contract release":
            release = status
    for n in range(8):
        for kind, rows in (("Gate", gates), ("Phase", phases)):
            if n not in rows:
                report(headings[GATE_SECTION], "STATUS", f"row {kind} {n} is missing")

    # Violations of the gate that is about to be requested are reported on its own row.
    effective = dict(gates)
    if request_gate is not None:
        if request_gate not in gates:
            raise InputError(f"the row of Gate {request_gate} is missing")
        number, status = gates[request_gate]
        if status != "pending":
            report(number, "GATE-ORDER", f"Gate {request_gate} is requested but is {status!r}, not 'pending'")
        effective[request_gate] = (number, "approved")

    for n, (number, status) in sorted(effective.items()):
        if status != "approved":
            continue
        # The User sets `Contract release` and Gate 0 in the same step, so a Gate 0 request cannot require it first.
        if n == 0 and release != "approved" and request_gate != 0:
            report(number, "GATE-ORDER", "Gate 0 is approved but Contract release is not")
        if n - 1 in phases and phases[n - 1][1] not in ("complete", "not applicable"):
            report(number, "GATE-ORDER", f"Gate {n} is approved but Phase {n - 1} is {phases[n - 1][1]!r}")
        for earlier in range(n):
            if earlier in effective and effective[earlier][1] not in SATISFIED:
                report(number, "GATE-ORDER", f"Gate {n} is approved but Gate {earlier} is {effective[earlier][1]!r}")
    for n, (number, status) in sorted(phases.items()):
        if status == "complete" and n in gates and gates[n][1] != "approved":
            report(number, "GATE-ORDER", f"Phase {n} is complete but Gate {n} is {gates[n][1]!r}")

    deviations = tables[DEVIATION_SECTION]
    deviation_text = [" ".join(cells).lower() for _, cells in deviations]
    seen = {}
    for number, cells in deviations:
        if cells and cells[0].startswith("{"):
            continue
        if len(cells) < 4 or not all(cells[:4]):
            report(number, "DEVIATION", "row does not have four filled fields")
        identifier = cell(cells, 0)
        if identifier in seen:
            report(number, "DEVIATION", f"ID {identifier!r} repeats line {seen[identifier]}")
        elif identifier:
            seen[identifier] = number

    rows = []
    for number, cells in tables[EVIDENCE_SECTION]:
        if cells and cells[0].startswith("{"):
            continue
        result = normal_status(cell(cells, 3))
        if result not in RESULTS:
            report(number, "STATUS", f"evidence result {result!r} is not one of {', '.join(RESULTS)}")
        rows.append((number, cells, result, probe_gate(cells), cell(cells, 1).lower().startswith("probe:")))

    evidence = {}
    for number, cells, result, _, is_probe in rows:
        if not is_probe and phase_of(cells) is not None:
            evidence.setdefault(phase_of(cells), []).append((number, cells, result))
    for n, (number, status) in sorted(phases.items()):
        if status != "complete":
            continue
        found = evidence.get(n, [])
        filled = [row for row in found if len(row[1]) >= 5 and all(row[1][:5])]
        if not filled:
            report(number, "EVIDENCE", f"Phase {n} is complete without a Phase Evidence row with all five fields; add `| {n} | command | commit | {'/'.join(RESULTS)} | limits |`, and no `|` inside a cell")
            continue
        last_number, _, result = found[-1]
        if result == "failed":
            report(last_number, "EVIDENCE", f"Phase {n} is complete but its last evidence result is failed")
        elif result in ("unsupported", "not verified"):
            if not any(re.search(rf"phase\s*{n}\b", text) for text in deviation_text):
                report(last_number, "EVIDENCE", f"Phase {n} is complete with result {result!r} and no Deviation Log row names phase {n}")

    first_gate = 4 if 3 in gates and gates[3][1] == "not applicable" else 3
    for n, first_phase in ((first_gate, first_gate), (6, 6)):
        if n not in effective or effective[n][1] != "approved":
            continue
        line = effective[n][0]
        bound = [row for row in rows if row[3] == n]
        if not bound:
            report(line, "PROBE", f"Gate {n} is approved without a probe row whose procedure starts with the plain text 'probe: gate {n}' (no backticks or bold around it)")
            continue
        number, cells, result, _, _ = bound[-1]
        if result == "failed":
            report(line, "PROBE", f"the last probe row of Gate {n} (line {number}) is failed")
        elif result in ("unsupported", "not verified"):
            if not any(re.search(rf"rule 5 waiver gate\s*{n}\b", text) for text in deviation_text):
                report(line, "PROBE", f"the last probe row of Gate {n} (line {number}) is {result!r} and no Deviation Log row says 'rule 5 waiver gate {n}'")
        for row in bound:
            if phase_of(row[1]) != (5 if n == 6 else 2):
                report(line, "PROBE", f"the probe row of Gate {n} at line {row[0]} must have Phase cell {5 if n == 6 else 2}")
            if len(row[1]) < 5 or not all(row[1][:5]):
                report(line, "PROBE", f"the probe row of Gate {n} at line {row[0]} does not have all five fields filled")
        failed_commit = None
        for row in bound:
            if failed_commit and failed_commit.lower() not in cell(row[1], 4).lower():
                report(line, "PROBE", f"the probe row at line {row[0]} follows a failed row and does not name its commit {failed_commit!r} in limits")
            failed_commit = cell(row[1], 2) if row[2] == "failed" else None
        others = [r for r in rows if not r[4] and phase_of(r[1]) is not None]
        if n == 6:
            early = [r for r in others if phase_of(r[1]) <= 5 and r[0] > number]
            late = [r for r in others if phase_of(r[1]) >= 6 and r[0] < number]
            if early or late:
                report(line, "PROBE", f"the probe row of Gate 6 (line {number}) must stand after every row of Phases 0 to 5 and before every row of Phase 6 and later")
        elif [r for r in others if phase_of(r[1]) >= first_phase and r[0] < number]:
            report(line, "PROBE", f"the probe row of Gate {n} (line {number}) must stand before every row of Phase {first_phase} and later")
    return sorted(violations, key=lambda v: (v[0], v[1], v[2]))


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    check_parser = commands.add_parser("check", help="report violations of a Migration Contract instance")
    check_parser.add_argument("--contract", required=True)
    check_parser.add_argument("--request-gate", type=int, metavar="N")
    args = parser.parse_args(argv)
    try:
        try:
            lines = Path(args.contract).read_text(encoding="utf-8").splitlines()
        except (OSError, UnicodeDecodeError) as error:
            raise InputError(f"cannot read {args.contract}: {getattr(error, 'strerror', None) or error}")
        if args.request_gate is not None and not 0 <= args.request_gate <= 7:
            raise InputError(f"--request-gate must be from 0 to 7, got {args.request_gate}")
        violations = check(lines, args.request_gate)
    except InputError as error:
        print(f"migration_check: {error}", file=sys.stderr)
        return 2
    for number, code, text in violations:
        print(f"{number}: {code}: {text}")
    return 1 if violations else 0


if __name__ == "__main__":
    sys.exit(main())
