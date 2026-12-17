# Contract Statistics

The `syspilot.contract-statistics` skill records actor usage during a Contract's
time window. The Project Manager runs it at checkout, after validation, as part
of the closure Goal (`Integration & Closure` or `Closure`) for Change and
Release Contracts. It is not a separate Goal or gate, and the usage figures stay
in the local statistics record rather than being copied into the Contract.

For a Release, the window covers running the Release Contract itself, not an
aggregate of the Changes it publishes.

## Run It

From the repository root:

```powershell
python .github\skills\syspilot.contract-statistics\scripts\contract_stats.py <contract-name>
```

Replace `<contract-name>` with the Contract file name without `.md`, for example
`impact-artifact-list`. The command reads the local Copilot session store at
`~/.copilot/session-store.db` without changing it and writes:

```text
.syspilot/stats/<contract-name>-stat.md
```

The record is local working output. Setup installs the skill, creates the folder,
and adds its Git ignore entry additively without overwriting existing content
or duplicating an existing entry. An existing ignore rule that already covers
the folder is sufficient. The deliberately ignored statistics folder does not
trigger Setup's blocker for ignored generated destinations.

## Choose the Window

By default, the start is the earliest commit by author date in the Contract
file's history whose version shows the User's start gate. The search spans
all branches and follows file moves; it reads the committed gate row, never
commit-message wording, later Goals, or re-release rows. Consolidated
Contracts use the `Intent & Release` (Change) or `Release start` (Release) Goal
with `User` as checker and a `checked @ <sha>` status; legacy records retain
`Contract release` (Change) or `Release start` (Release) with a status starting
with `approved`. The end is the time the command runs.

Use `--start` or `--end` with an ISO timestamp to override either boundary;
include `Z` or a UTC offset to make the timezone explicit. A timestamp without
either is read as UTC, not local time. For example, using a sample Contract name:

```powershell
python .github\skills\syspilot.contract-statistics\scripts\contract_stats.py sample-contract --start 2026-11-16T22:03:00Z --end 2026-11-16T22:12:00Z
```

`--contract-file` supplies the Contract's repository-relative path when its name
does not locate it. Other Contract kinds can use an explicit start when they
have no recognized start gate. `--repo` selects the repository root, and
`--store` selects a different local session-store file.

A rerun replaces the record for that Contract name. Without an explicit end,
it also extends the window to the new run time.

## Filter by Crew

When parallel Contracts run in separate worktree crews (`Crew1`, `Crew2`, and so
on), you can scope session selection to the Contract's crew:

- **Automatic detection:** When neither `--crew` nor `--all-crews` is given,
  the script inspects the newest committed version of the located Contract file
  across all branches for `**Assigned crew:** <name>` (ignoring unreplaced
  `{...}` placeholders and `none`). If present, it filters to that crew; if
  absent—or when `--start` is given without a located Contract file—it includes
  all repository worktrees.
- **Explicit override:** Pass `--crew <name>` to filter to a specific crew, or
  `--all-crews` to disable crew filtering across all repository worktrees. The
  two flags are mutually exclusive, and a crew name must be a plain worktree
  name without path separators, `@`, whitespace, or `..`.

When crew filtering is active for `<name>`, a session matches only if its
working directory is the main repository checkout (the primary worktree
reported first by `git worktree list --porcelain`, falling back to `--repo`,
which retains root Actors such as `Project Manager`, `Research`, and root
`Admin`), an active linked Git worktree whose directory name matches `<name>`
case-insensitively, or inside `<repo>.worktrees/<name>` matched by path-segment
boundary. Removed `<name>` worktrees still count, while other crews (such as
`Crew2`) and prefix-sharing names (such as `<name>0`) are excluded.

## Read the Record

The header identifies the window, its start source, the active crew filter and
its source (`Assigned crew` or `--crew`, or `none` when unfiltered with
main-checkout inclusion noted), extraction time, commit count, and credit
definition. AIU is the credit: recorded nano-AIU divided by one billion.
Premium requests are a separate sum of request multipliers.

- **Usage per actor:** calls, model time, active time, AIU, premium requests,
  input tokens, cached share, cache write tokens, output tokens, reasoning
  tokens, and model with reasoning effort; a total row follows.
- **Activity per actor:** turns, files changed and sub-agent calls, with totals.
- **AIU by phase:** before and from the first commit that names `Quality`
  (including `Quality@<crew>`) as current responsibility. If Quality never
  held the Contract, or `--start` is explicit, the report uses one whole-window
  phase.

Each table has a generated one-line summary. Model time comes from recorded call
durations. Active time approximates actor runtime using short gaps between
calls and includes tool and wait time; it is not wall-clock project duration.

Within the time window, unfiltered runs include sessions whose working
directory is the main checkout, an active Git worktree listed by
`git worktree list --porcelain`, or a path inside the repository's Jarvis
worktree directory (`<repo>.worktrees/`). Crew-filtered runs restrict worktree
matching to the named crew while keeping the main checkout. In both modes, the
`<repo>.worktrees/` rule includes historical sessions even after a Jarvis
worktree is removed. Sibling repositories whose names merely share a prefix,
such as `<repo>.worktrees-other`, are excluded. Selection does not inspect
session content to decide whether it belongs to the Contract, so unrelated work
in an included checkout or worktree also counts, and the `Limits` section states
the active scope (restricted to the named crew plus the main checkout, or
unfiltered across all repository worktrees).

Actor names come from session summaries. A worktree-qualified name such as
`Developer@<worktree>` stays separate from `Developer` in the per-actor tables.
Unrecognized names remain visible as unnamed sessions. The figures describe
usage, not the quality of an actor's work.

Per-actor commit counts, tool-call counts and tool durations are not available
from the local store. The header's commit count is a repository-history figure,
not an attribution to actors.

## If It Fails

The command exits non-zero with a diagnostic and writes no record when the
store is missing, conflicting or invalid crew arguments are given, no
checked or approved start gate is found without an explicit start, or the
window contains no usage after any active crew filter. Check the named input or
boundary rather than treating a missing record as zero usage.
