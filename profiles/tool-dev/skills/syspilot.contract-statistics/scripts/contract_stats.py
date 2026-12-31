"""Usage record of one Contract, from the local Copilot session store and git.

Reads the session store read-only and writes .syspilot/stats/<contract>-stat.md.
Exits non-zero and writes nothing when the store is missing, the window start
cannot be determined, or the window holds no usage.
"""
import argparse
import os
import re
import sqlite3
import subprocess
import sys
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

STORE = Path.home() / ".copilot" / "session-store.db"
ACTOR_RE = re.compile(r'Actor "([^"]+)"')
START_GATES = ("Intent & Release", "Contract release", "Release start")
IDLE_GAP_SECS = 300


class StatsError(Exception):
    """A cause that ends the run without a record."""


def _run_git(repo, *args):
    return subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True, encoding="utf-8")


def git(repo, *args):
    out = _run_git(repo, *args)
    if out.returncode != 0:
        raise StatsError(f"git {' '.join(args[:2])} failed: {out.stderr.strip()}")
    return out.stdout


def parse_ts(value):
    """Parse ISO or SQLite timestamps into aware UTC datetimes."""
    value = value.strip().replace(" ", "T")
    if value.endswith("Z"):
        value = value[:-1] + "+00:00"
    dt = datetime.fromisoformat(value)
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    return dt.astimezone(timezone.utc)


def locate_contract(repo, name, required=True):
    """Newest path of the Contract file, found across all branches."""
    out = git(repo, "log", "--all", "--format=", "--name-only", "--", f"*/{name}.md", f"{name}.md")
    paths = [line for line in out.splitlines() if line.strip()]
    if not paths:
        if required:
            raise StatsError(f"No file named {name}.md in the git history; pass --start or --contract-file.")
        return None
    return paths[0]


def file_history(repo, path):
    """(sha, author time, path at that commit) of the file's commits across all branches, oldest first."""
    out = git(repo, "log", "--all", "--follow", "--name-only", "--format=@@%H\t%aI", "--", path)
    rows = []
    for block in out.split("@@")[1:]:
        head, *names = block.splitlines()
        sha, when = head.split("\t")
        names = [n for n in names if n.strip()]
        rows.append((sha, parse_ts(when), names[0] if names else path))
    return list(reversed(rows))


def version_text(repo, sha, path):
    out = _run_git(repo, "show", f"{sha}:{path}")
    return out.stdout if out.returncode == 0 else ""


def gate_approved(text):
    """True when the applicable committed User start gate is authorized."""
    for line in text.splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 2:
            continue
        name = cells[0].replace("**", "").strip()
        if name not in START_GATES:
            continue
        status = cells[-1].lower()
        if "User" not in cells[:-1]:
            continue
        legacy_shape = len(cells) == 3 or (
            len(cells) == 5 and cells[1].lower() == "yes"
        )
        if (
            name in {"Contract release", "Release start"}
            and legacy_shape
            and status.startswith("approved")
        ):
            return True
        if name in {"Intent & Release", "Release start"} and len(cells) == 5 and cells[3] == "User" and re.fullmatch(
            r"checked @ [0-9a-f]{7,40}", status
        ):
            return True
    return False


def holds_quality(text):
    return bool(re.search(r"^\*\*Current responsibility:\*\*\s*Quality(?:@[^<\s]+)?(?:<br>)?\s*$",
                          text, re.MULTILINE))


def validate_crew(name):
    """Return a plain crew worktree name or raise for unsafe path-like input."""
    if not name or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*", name) or ".." in name:
        raise StatsError(
            f"The crew name must be a plain worktree name without path separators, @, whitespace, or '..', not {name!r}."
        )
    return name


def assigned_crew(text):
    """Crew named by the Contract header, or None for an absent/default value."""
    for line in text.splitlines():
        if line.startswith("## "):
            break
        match = re.fullmatch(r"\*\*Assigned crew:\*\*\s*(.*)\s*", line.strip())
        if match:
            value = re.sub(r"<br>\s*$", "", match.group(1)).strip()
            if not value or re.fullmatch(r"\{.*\}", value) or value.lower() == "none":
                return None
            return validate_crew(value)
    return None


def read_version(repo, sha, path):
    """Read an existing version, return None only when the path is absent from the commit tree."""
    entry = _run_git(repo, "ls-tree", sha, "--", path)
    if entry.returncode != 0:
        raise StatsError(
            f"Cannot inspect {path} at {sha[:7]} while resolving Assigned crew: {entry.stderr.strip()}"
        )
    if not entry.stdout.strip():
        return None
    out = _run_git(repo, "show", f"{sha}:{path}")
    if out.returncode != 0:
        raise StatsError(
            f"Cannot read {path} at {sha[:7]} while resolving Assigned crew: {out.stderr.strip()}"
        )
    return out.stdout


def crew_filter(repo, args, path):
    """Resolve CLI/header precedence and return (crew, source)."""
    crew = getattr(args, "crew", None)
    all_crews = getattr(args, "all_crews", False)
    if crew is not None and all_crews:
        raise StatsError("--crew and --all-crews are mutually exclusive.")
    if crew is not None:
        return validate_crew(crew), "--crew"
    if all_crews:
        return None, "--all-crews"
    if path is None:
        return None, "no Contract file"
    history = file_history(repo, path)
    if not history:
        return None, "no Contract file"
    for sha, _, path_then in reversed(history):
        text = read_version(repo, sha, path_then)
        if text is not None:
            break
    else:
        raise StatsError(f"No committed version of {path} could be read while resolving Assigned crew.")
    name = assigned_crew(text)
    return name, "Assigned crew" if name else "no Assigned crew"


def find_marker(repo, path, predicate):
    """First commit in the file history whose version satisfies the predicate, as (sha, time) or None."""
    for sha, when, path_then in file_history(repo, path):
        if predicate(version_text(repo, sha, path_then)):
            return sha, when
    return None


def active_secs(spans):
    """Gaps between consecutive calls up to IDLE_GAP_SECS, plus the last call's duration."""
    ordered = sorted(spans)
    total = 0.0
    for (a, _), (b, _) in zip(ordered, ordered[1:]):
        gap = (b - a).total_seconds()
        if gap <= IDLE_GAP_SECS:
            total += gap
    return total + ordered[-1][1] / 1000


def fmt_secs(seconds):
    minutes, secs = divmod(int(round(seconds)), 60)
    return f"{minutes}m {secs:02d}s" if minutes else f"{secs}s"


def fmt_int(n):
    return f"{int(n):,}".replace(",", " ")


def norm_path(value):
    value = value or ""
    if os.path.isabs(value):
        value = os.path.realpath(value)
    return value.lower().replace("/", "\\").rstrip("\\")


def worktree_roots(repo):
    """Ordered normalized paths, with the primary checkout before linked worktrees."""
    out = _run_git(repo, "worktree", "list", "--porcelain")
    if out.returncode == 0:
        roots = [norm_path(line[len("worktree "):]) for line in out.stdout.splitlines()
                 if line.startswith("worktree ")]
        if roots:
            return roots
    return [norm_path(str(repo))]


def in_repository(cwd, roots, namespace):
    """True for a checkout or active worktree, or any path inside the Jarvis worktree namespace of the repository."""
    cwd = norm_path(cwd)
    return cwd in roots or (cwd.startswith(namespace) and len(cwd) > len(namespace))


def in_crew_scope(cwd, roots, namespace, crew):
    """True for the main checkout or the one named crew's active/historical worktree."""
    cwd = norm_path(cwd)
    if cwd == roots[0]:
        return True
    crew_name = crew.lower()
    if any(root.rsplit("\\", 1)[-1].lower() == crew_name and cwd == root for root in roots[1:]):
        return True
    crew_root = namespace + crew.lower()
    return cwd == crew_root or cwd.startswith(crew_root + "\\")


def collect(store, repo, start, end, split_at, crew=None):
    con = sqlite3.connect(f"file:{Path(store).as_posix()}?mode=ro", uri=True)
    con.row_factory = sqlite3.Row
    roots = worktree_roots(repo)
    namespace = roots[0] + ".worktrees\\"
    sessions = {}
    for row in con.execute("SELECT id, cwd, summary FROM sessions"):
        included = in_crew_scope(row["cwd"], roots, namespace, crew) if crew else in_repository(
            row["cwd"], roots, namespace
        )
        if not included:
            continue
        match = ACTOR_RE.search(row["summary"] or "")
        sessions[row["id"]] = match.group(1) if match else f"(unnamed {row['id'][:8]})"

    stats = defaultdict(lambda: defaultdict(float))
    models, spans = defaultdict(set), defaultdict(list)
    phases = {}
    for r in con.execute("SELECT * FROM assistant_usage_events"):
        actor = sessions.get(r["session_id"])
        if actor is None:
            continue
        when = parse_ts(r["created_at"])
        if not start <= when <= end:
            continue
        s = stats[actor]
        aiu = (r["total_nano_aiu"] or 0) / 1e9
        s["calls"] += 1
        s["model_ms"] += r["duration_ms"] or 0
        s["aiu"] += aiu
        s["premium"] += r["request_multiplier"] or 0
        s["input"] += r["input_tokens"] or 0
        s["cached"] += r["cache_read_tokens"] or 0
        s["cache_write"] += r["cache_write_tokens"] or 0
        s["output"] += r["output_tokens"] or 0
        s["reasoning"] += r["reasoning_tokens"] or 0
        s["subagent"] += 1 if (r["initiator"] == "sub-agent" or r["parent_tool_call_id"]) else 0
        models[actor].add(f"{r['model']} ({r['reasoning_effort'] or 'default'})")
        spans[actor].append((when, r["duration_ms"] or 0))
        if split_at is None:
            phase = "Whole window"
        elif when < split_at:
            phase = "Before first handover to Quality"
        else:
            phase = "From first handover to Quality"
        p = phases.setdefault(phase, {"calls": 0, "aiu": 0.0})
        p["calls"] += 1
        p["aiu"] += aiu
    if not stats:
        con.close()
        raise StatsError("The window holds no usage events.")

    for r in con.execute("SELECT session_id, timestamp FROM turns"):
        actor = sessions.get(r["session_id"])
        if actor in stats and start <= parse_ts(r["timestamp"]) <= end:
            stats[actor]["turns"] += 1
    for r in con.execute("SELECT session_id, first_seen_at FROM session_files"):
        actor = sessions.get(r["session_id"])
        if actor in stats and start <= parse_ts(r["first_seen_at"]) <= end:
            stats[actor]["files"] += 1
    con.close()
    return stats, models, spans, phases


def render(contract, start, end, start_source, commits, stats, models, spans, phases, crew=None,
           crew_source="no Assigned crew"):
    actors = sorted(stats, key=lambda a: -stats[a]["aiu"])
    total = defaultdict(float)
    for a in actors:
        stats[a]["active"] = active_secs(spans[a])
        for k, v in stats[a].items():
            total[k] += v

    def cached_pct(s):
        return f"{100 * s['cached'] / s['input']:.0f}%" if s["input"] else "-"

    lines = [
        f"# Contract statistics: {contract}",
        "",
        f"- **Window:** {start.astimezone():%Y-%m-%d %H:%M:%S %z} to {end.astimezone():%Y-%m-%d %H:%M:%S %z}"
        f" ({fmt_secs((end - start).total_seconds())} wall clock)",
        f"- **Window start:** {start_source}",
        (
            f"- **Crew filter:** {crew} (from {crew_source}; main checkout included, other crews excluded)"
            if crew else
            f"- **Crew filter:** none (from {crew_source}; all repository worktrees and the main checkout included)"
        ),
        f"- **Commits in window (all branches):** {commits}",
        f"- **Extracted:** {datetime.now().astimezone():%Y-%m-%d %H:%M %z} from the local Copilot session store",
        "- **Credit:** AIU = `total_nano_aiu` / 1e9. Premium requests = sum of `request_multiplier`.",
        "",
        "## Usage per actor",
        "",
        "| Actor | Calls | Model time | Active time | AIU | Premium requests | Input tokens | Cached | Cache write | Output tokens | Reasoning tokens | Model (effort) |",
        "|---|---|---|---|---|---|---|---|---|---|---|---|",
    ]
    for a in actors:
        s = stats[a]
        lines.append(
            f"| {a} | {int(s['calls'])} | {fmt_secs(s['model_ms'] / 1000)} | {fmt_secs(s['active'])} | {s['aiu']:.1f}"
            f" | {s['premium']:g} | {fmt_int(s['input'])} | {cached_pct(s)} | {fmt_int(s['cache_write'])}"
            f" | {fmt_int(s['output'])} | {fmt_int(s['reasoning'])} | {', '.join(sorted(models[a]))} |"
        )
    lines.append(
        f"| **Total** | {int(total['calls'])} | {fmt_secs(total['model_ms'] / 1000)} | {fmt_secs(total['active'])} | {total['aiu']:.1f}"
        f" | {total['premium']:g} | {fmt_int(total['input'])} | {cached_pct(total)} | {fmt_int(total['cache_write'])}"
        f" | {fmt_int(total['output'])} | {fmt_int(total['reasoning'])} | |"
    )
    top = actors[0]
    if total["aiu"]:
        summary = (
            f"{len(actors)} actors made {int(total['calls'])} model calls and used {total['aiu']:.1f} AIU"
            f" ({fmt_secs(total['model_ms'] / 1000)} model time, {fmt_secs(total['active'])} active time in total);"
            f" {top} was the largest consumer with {stats[top]['aiu']:.1f} AIU ({100 * stats[top]['aiu'] / total['aiu']:.0f}%)."
        )
    else:
        summary = f"{len(actors)} actors made {int(total['calls'])} model calls; no credits were recorded."
    lines += ["", f"**Summary:** {summary}", "", "## Activity per actor", "",
              "| Actor | Turns | Files changed | Sub-agent calls |", "|---|---|---|---|"]
    for a in actors:
        s = stats[a]
        lines.append(f"| {a} | {int(s['turns'])} | {int(s['files'])} | {int(s['subagent'])} |")
    lines.append(f"| **Total** | {int(total['turns'])} | {int(total['files'])} | {int(total['subagent'])} |")
    if total["files"]:
        summary = (f"{int(total['turns'])} turns across {len(actors)} actors changed {int(total['files'])} files"
                   f" ({total['aiu'] / total['files']:.1f} AIU per changed file).")
    else:
        summary = f"{int(total['turns'])} turns across {len(actors)} actors; no file changes were recorded."
    lines += ["", f"**Summary:** {summary}", "", "## AIU by phase", "", "| Phase | Calls | AIU |", "|---|---|---|"]
    for phase, p in phases.items():
        lines.append(f"| {phase} | {p['calls']} | {p['aiu']:.1f} |")
    if total["aiu"]:
        shares = ", ".join(f"{100 * p['aiu'] / total['aiu']:.0f}% {phase[0].lower() + phase[1:]}" for phase, p in phases.items())
        summary = f"the AIU split is {shares}."
    else:
        summary = "no credits were recorded."
    lines += [
        "",
        f"**Summary:** {summary}",
        "",
        "## Limits",
        "",
        "- The figures are usage, not a judgment of the work.",
        f"- Active time adds the gaps between consecutive model calls of an actor that are at most {IDLE_GAP_SECS // 60} minutes, plus the last call; longer gaps count as idle. It includes tool and wait time, so it approximates how long the actor ran.",
        "- The phase split uses the first commit of the Contract file whose `Current responsibility` is `Quality` or `Quality@<crew>`; without that commit, or with an explicit start, the whole window is one phase.",
        "- Per-actor commit counts are not available: the session store holds no commit references. Total commits are in the header.",
        "- Tool calls and tool durations are not in the local store and are not recorded.",
        (
            f"- Session selection is restricted to the main repository checkout and crew `{crew}`: its active Git "
            f"worktree or the `<repo>.worktrees/{crew}/` historical namespace counts, while other worktrees are "
            "excluded. Concurrent unrelated sessions inside that included scope and window still count."
            if crew else
            "- Session selection is unfiltered across the main repository checkout, all active Git worktrees and the "
            "`<repo>.worktrees/` historical namespace, including removed Jarvis worktrees. Concurrent unrelated "
            "sessions inside that included scope and window still count."
        ),
        "- An Actor of a worktree keeps its `<Role>@<worktree>` name as its own row.",
        "",
    ]
    return "\n".join(lines)


def run(args):
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*", args.contract) or ".." in args.contract:
        raise StatsError(f"The Contract name must be a plain file name without .md, not {args.contract!r}.")
    repo = Path(getattr(args, "project_root", None) or args.repo).resolve()
    store = Path(args.store)
    if not store.is_file():
        raise StatsError(f"Session store not found: {store}")

    path = getattr(args, "contract_file", None)
    if args.start:
        start, start_source = parse_ts(args.start), "explicit start"
        if path is None:
            path = locate_contract(repo, args.contract, required=False)
    else:
        path = path or locate_contract(repo, args.contract)
        found = find_marker(repo, path, gate_approved)
        if found is None:
            raise StatsError(
                f"No commit of {path} shows a checked/approved start gate "
                f"({' or '.join(START_GATES)}); pass --start."
            )
        start, start_source = found[1], f"first commit of {path} with the gate approved: {found[0][:7]}"
    end = parse_ts(args.end) if args.end else datetime.now(timezone.utc)
    if end <= start:
        raise StatsError("The window is empty: the end is not after the start.")

    crew, crew_source = crew_filter(repo, args, path)

    split_at = None
    if path and not args.start:
        quality = find_marker(repo, path, holds_quality)
        split_at = quality[1] if quality else None

    stats, models, spans, phases = collect(store, repo, start, end, split_at, crew)
    commits = git(repo, "rev-list", "--all", "--count", f"--since={start.isoformat()}", f"--until={end.isoformat()}").strip()
    text = render(args.contract, start, end, start_source, commits, stats, models, spans, phases, crew, crew_source)

    target = repo / ".syspilot" / "stats" / f"{args.contract}-stat.md"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8")
    print(target)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("contract", help="Contract name, the file name without .md, e.g. impact-artifact-list")
    ap.add_argument("--repo", default=".", help="Repository root (legacy alias)")
    ap.add_argument("--project-root", help="Target repository root; defaults to the current working directory")
    ap.add_argument("--start", help="Window start (ISO); overrides the start gate")
    ap.add_argument("--end", help="Window end (ISO); default is now")
    ap.add_argument("--contract-file", help="Path of the Contract file in the repository, when its name does not locate it")
    ap.add_argument("--store", default=str(STORE), help="Copilot session store")
    crew_group = ap.add_mutually_exclusive_group()
    crew_group.add_argument("--crew", help="Only include the named crew worktree plus the main checkout")
    crew_group.add_argument("--all-crews", action="store_true",
                            help="Include all repository worktrees, ignoring an Assigned crew header")
    args = ap.parse_args()
    try:
        run(args)
    except StatsError as error:
        sys.exit(f"contract-statistics: {error}")


if __name__ == "__main__":
    main()
