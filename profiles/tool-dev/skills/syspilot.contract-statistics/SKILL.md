---
name: syspilot.contract-statistics
description: >
  Usage record of one Contract from the local Copilot session store: calls, AIU,
  tokens, active time and activity per actor, with the window start taken from
  the Contract's start gate in git history. USE FOR: the Project Manager's
  closure checkout of a Change or Release Contract, after validation.
requirements: [SYSP_REQ_CONTRACT_STATISTICS_SKILL, SYSP_REQ_CONTRACT_STATISTICS_RECORD, SYSP_REQ_CONTRACT_STATISTICS_CLOSURE]
---

# Contract Statistics

Run from the repository root:

```
$skill = "<jarvis-actors-folder>/skills/syspilot.contract-statistics"
python "$skill/scripts/contract_stats.py" <contract-name>
```

`<contract-name>` is the Contract file name without `.md`, for a Change or a Release. The record is written to `.syspilot/stats/<contract-name>-stat.md`. For a Release, the statistics cover the Release Contract itself, not the Changes it contains.

## Window

- **Start:** the earliest commit by author date, across all branches and following file moves, whose version of the Contract shows the User's start gate (`Intent & Release` or `Release start` with `User` as checker and `checked @ <sha>`, or legacy `Contract release` / `Release start` starting with `approved`). Commit messages, later Goals, and re-release rows are never used.
- **End:** the time the skill runs.
- `--start` and `--end` (ISO timestamps) override either. `--contract-file` names the Contract path when the name does not locate it.
- The repository defaults to the current working directory. Use `--project-root <path>` when the installed Actor-Skill runs elsewhere; `--repo` remains a legacy alias.
- Sessions count when they ran in the repository checkout, in an active Git worktree reported by `git worktree list --porcelain`, or below `<repo>.worktrees/` next to the repository, which also holds removed Jarvis worktrees. Sibling repositories whose names merely share a prefix do not count. The actor name is taken from `Actor "<name>"` in the session summary, so a worktree Actor appears as its own row, for example `Developer@<worktree>`.
- `--crew <name>` restricts selection to the main checkout and that named crew; `--all-crews` disables crew filtering. Without either option, the newest committed version of the located Contract supplies `**Assigned crew:** <name>`; absence of that header preserves unfiltered selection. Crew names must be plain worktree names, and the two options are mutually exclusive.

## Record

Header (window, start source, crew filter and source, commits), usage table per actor with totals, activity table with totals, AIU by phase, a one-line `**Summary:**` under each table, and Limits. The phase split is at the first commit of the Contract that shows `Current responsibility: Quality` or `Quality@<crew>`: before and from the first handover to Quality. With an explicit `--start`, or when Quality never held the Contract, the window is one phase.

## Failure

The skill exits non-zero with a message and writes no record when the session store `~/.copilot/session-store.db` is missing, no commit shows a checked or approved start gate and no `--start` is given, crew options conflict or a crew name is unsafe, or the active selection's window holds no usage.
