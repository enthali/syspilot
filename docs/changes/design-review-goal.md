# Process Change Contract: Design Review, Round-3 Look-back & Retained Findings Prototype (K48)

**Status:** closed<br>
**Definitions:** `docs/Syspilot Contracts/process-change.md`. Read it first; this Contract applies.<br>
**Contract owner:** Admin<br>
**Current responsibility:** Project Manager@<br>
**Current blocker:** none<br>
**Created:** 2026-12-23<br>
**Operation Mode:** autonomous<br>

## Handover log

| Date-Time | From Actor | To Actor | Note |
|---|---|---|---|
| 2026-12-23 00:03 | Project Manager | User | Drafted K48 Process Change Contract on `feature/design-review-goal` (`0e89a4e`) to prototype the one-round `Design Review` Goal in Syspilot's local `docs/Syspilot Contracts/change.md` only (`profiles/` and `SYSP_REQ_CHANGE_CONTRACT` untouched). Ready for `Intent & Release` check. |
| 2026-12-23 00:20 | Project Manager | Admin@Crew1 | User expanded K48 to include all three prototype items from `Research@Lab` (`Design Review` Goal, Round-3 `Look-back` bullet, and retaining resolved findings as `resolved @ <sha>`) inside Syspilot's local `docs/Syspilot Contracts/change.md` (keeping `contract-documents.md`, `profiles/`, and `SYSP_REQ_CHANGE_CONTRACT` untouched because `ContractStructureTests` enforces byte-equality across `contract-documents.md` copies) and released K48 in `autonomous` mode (`checked @ ee1480d` + User expansion 2026-12-23). Proceed with `Changed process documents`. |
| 2026-12-23 00:25 | Admin@Crew1 | Quality@Crew1 | Review `Changed process documents` (`done @ 250c20b`). Full suite 88/88 passed; `Architect@Crew1` and `Developer@Crew1` consulted and confirmed with no blocking objections (non-blocking trial notes recorded). |
| 2026-12-23 00:27 | Quality@Crew1 | Admin@Crew1 | Reopened `Changed process documents` (Round 1 Minor): condition `Look-back` in `docs/Syspilot Contracts/change.md` on open findings in review round 3 per `Research@Lab:syspilot` / `Project Manager@` wording correction. |
| 2026-12-23 00:27 | Admin@Crew1 | Quality@Crew1 | Round 1 fixed at `59d85d1` (`Look-back` conditioned on open findings in review round 3). `tests.test_contracts_and_actors` 15/15 passed; please re-check `Changed process documents` (`done @ 59d85d1`). |
| 2026-12-23 00:29 | Quality@Crew1 | Project Manager@ | Checked `Changed process documents` (`checked @ 59d85d1`, reviewed at `c870219`). Proceed with `User Validation`. |
| 2026-12-23 00:29 | Project Manager | — | User accepted `User Validation` (`checked @ f692210`) and approved push. Squash `5a83dd7` pushed to `origin/development`; `Crew1` and `development` released. |

## Intent

**User story:** As a Syspilot maintainer, I want three lightweight prototype rules in our local Change Contract template — a one-round `Design Review` Goal before `Implementation`, a Round-3 `Look-back` against review spirals, and retaining resolved findings as `resolved @ <sha>` — so that we and Jarvis can test them on real Changes tomorrow and decide tomorrow evening whether to promote them into `v0.14.0`.<br>
**Scope:** Two files only:
1. `docs/Syspilot Contracts/change.md`:
   - Add the `Design Review` Goal row directly after `Architecture & Specification` (`Owner: Developer`, `Checked by: Architect`, one round, up to 3 simpler alternatives or `none` / `n/a (reason)`; note the prototype deviation from Quality checking every technical Goal) and add the `### Design Review` Records table (`Suggestion | Drops | Architect decision | Reason | Commit`).
   - Add a `Look-back` bullet under `## Definitions`: in review round 3, before handing back, Quality commissions a fresh subagent with the Intent, handover log, findings history, and current diff asking *"What is the actual problem? Do we know the root cause? Is there a simpler way, including dropping a part or a requirement?"*, revises its findings accordingly, and records the outcome as a `Look-back:` row in `### Findings & Final Approval` (Intent stays fixed unless changed by User; max-5 rounds unchanged).
   - Add a `Retained findings` bullet under `## Definitions` (for this prototype, leaving `contract-documents.md` untouched so its cross-profile byte-equality test stays green): resolved findings stay in `### Findings & Final Approval`, marked `resolved @ <sha>` in their row (no new column), because squash integration does not reliably preserve cited commits.
2. `tests/test_contracts_and_actors.py` — update the single hardcoded canonical Goal count assertion for `docs/Syspilot Contracts/change.md` from `9` to `10`.

`docs/Syspilot Contracts/contract-documents.md`, `profiles/`, `SYSP_REQ_CHANGE_CONTRACT`, and `SYSP_REQ_CONTRACT_STATE` stay untouched during the prototype. A parallel note is sent to `Project Manager:jarvis` to test the same three rules tomorrow.<br>
**Observable outcome:** Syspilot's local `docs/Syspilot Contracts/change.md` includes the `Design Review` Goal, `### Design Review` table, `Look-back` bullet, and `Retained findings` bullet; `ContractStructureTests` and the full suite pass; `contract-documents.md`, `profiles/`, and product specifications remain unchanged.

## Goals

| Goal | Owner | Oracle | Checked by | Status |
|---|---|---|---|---|
| **Intent & Release** | Project Manager | Intent, integration target, mode, and affected paths are recorded and released by User. | User | checked @ ee1480d (expanded with Look-back + retained findings on 2026-12-23) |
| **Changed process documents** | Admin | Every included path, rationale, check, and required consultation disposition is recorded. | Quality | checked @ 59d85d1 |
| **User Validation** | Project Manager | Quality's direct proceed and evidence are presented; User accepts the observable outcome. | User | checked @ f692210 |
| **Integration & Closure** | Project Manager | Integration target and actual commit are recorded; all other active Goals are checked. | — | done @ 5a83dd7 |

## Records

### Integration

**Target:** `enthali/syspilot` branch `development`<br>
**Working branch:** `feature/design-review-goal` in `Crew1` (from `0e89a4e`)<br>
**Integration commit:** `5a83dd7` (pushed to `origin/development`; `Crew1` and `development` released)

### Changed Process Documents

| Document | Change and rationale | Consultation | Check / evidence |
|---|---|---|---|
| `docs/Syspilot Contracts/change.md` | Add one-round `Design Review` Goal after `Architecture & Specification` (`Developer` / `Architect`), `### Design Review` table, `Look-back` bullet, and `Retained findings` (`resolved @ <sha>`) bullet. Prototype from `Research@Lab` discussions (2026-12-22/23); keeps `contract-documents.md`, `profiles/`, and product spec unchanged. | `Architect@Crew1`: confirmed (no objections; non-blocking trial notes: clarify accepted spec-changing suggestion routing and per-Goal vs Contract-wide round 3). `Developer@Crew1`: confirmed (no objections; non-blocking trial notes: accepted spec-changing suggestion routing and which cell holds `resolved @ <sha>`). `Quality@Crew1`: reviewing as Checker. | `250c20b`, `59d85d1`; `uv run python -m unittest tests.test_contracts_and_actors -v` (15/15 OK); `git diff --check` clean |
| `tests/test_contracts_and_actors.py` | Update canonical Goal count for `docs/Syspilot Contracts/change.md` from `9` to `10`. | — | `250c20b`; `uv run python -m unittest discover -s tests -v` (88/88 OK) |

### Quality Review

| Affected document / kind | Same-kind peer set | Evidence | Finding | Limits |
|---|---|---|---|---|
| `docs/Syspilot Contracts/change.md` (Contract template) | `docs/Syspilot Contracts/{contract-documents,update,release,process-change,model-considerations}.md` + `index.md` | `git show 250c20b`; `python -m unittest tests.test_contracts_and_actors -v` (15/15); `git diff --check`; `git diff --name-status 0e89a4e..4693e91` | Round 1 Minor: `Look-back` bullet (`change.md:20`) triggers unconditionally in round 3 instead of only when findings remain open. | `profiles/`, `contract-documents.md`, and `docs/syspilot/` untouched during prototype; `test_contracts_and_actors` checks structural count, not prose semantics. |
| `docs/Syspilot Contracts/change.md` (Round 2 re-check) | `docs/Syspilot Contracts/{contract-documents,update,release,process-change,model-considerations}.md` + `index.md` | `git diff c743636..c870219`; `python -m unittest tests.test_contracts_and_actors -v` (15/15); `git diff --check` | None (Round 1 Minor resolved @ `59d85d1`; no overlap or contradiction with peer Contracts). | `profiles/`, `contract-documents.md`, and `docs/syspilot/` untouched during prototype; `test_contracts_and_actors` checks structural count, not prose semantics. |

### Supporting Checks

| Scope | Command / result |
|---|---|
| Diff & whitespace | `git diff --check` clean. |
| Scoped paths | `git diff --name-status 0e89a4e..250c20b` shows only `docs/Syspilot Contracts/change.md`, `docs/changes/design-review-goal.md`, and `tests/test_contracts_and_actors.py`; `contract-documents.md`, `profiles/`, and `docs/syspilot/` untouched. |
| Full test suite | `uv run python -m unittest discover -s tests -v`: 88 tests passed in 149.144s (OK, 0 skips). |
| Quality check (`4693e91`) | `python -m unittest tests.test_contracts_and_actors -v`: 15/15 passed; `git diff --check` clean. |
| Round 1 fix (`59d85d1`) | `uv run python -m unittest tests.test_contracts_and_actors -v`: 15/15 passed in 0.221s; `git diff --check` clean. |
| Quality re-check (`c870219`) | `python -m unittest tests.test_contracts_and_actors -v`: 15/15 passed in 4.483s; `git diff --check` clean; `Look-back` open-findings condition verified in `change.md:20`. |

### Findings & Final Approval

| Round | Severity | Goal / artifact | Owner | Finding or final approval | Commit |
|---|---|---|---|---|---|
| 1 | Minor | Changed process documents (`docs/Syspilot Contracts/change.md`) | Quality | `Look-back` bullet (`docs/Syspilot Contracts/change.md:20`) currently says `in review round 3, before handing back, Quality commissions a fresh subagent ...`. Per `Research@Lab:syspilot` / `Project Manager@` wording correction, trigger it only when findings remain open in round 3: `If findings remain open in review round 3, before handing back, Quality shall commission a fresh subagent ...` (a clean round 3 needs no subagent). Also aligns `docs/changes/design-review-goal.md` Intent wording if needed. (resolved @ 59d85d1) | `4693e91` |
| 2 | Approval | Changed process documents | Quality | Approved (`checked @ 59d85d1`). `docs/Syspilot Contracts/change.md` includes `Design Review` Goal (`Developer` / `Architect`), `### Design Review` table, `Look-back` bullet conditioned on open findings in review round 3, and `Retained findings` (`resolved @ <sha>`) bullet; `tests/test_contracts_and_actors.py` updated (`15/15` pass); `contract-documents.md`, `profiles/`, and `docs/syspilot/` untouched. | `c870219` |
