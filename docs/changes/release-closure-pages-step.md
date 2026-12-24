# Process Change Contract: Optional Manual Pages Dispatch in Release Closure

**Status:** closed<br>
**Definitions:** `docs/Syspilot Contracts/process-change.md`. Read it first; this Contract applies.<br>
**Contract owner:** Admin<br>
**Current responsibility:** Project Manager<br>
**Current blocker:** none<br>
**Created:** 2026-12-24<br>
**Operation Mode:** autonomous<br>

## Handover log

| Date-Time | From Actor | To Actor | Note |
|---|---|---|---|
| 2026-12-24 03:55 | Project Manager | User | Drafted Process Change Contract on `feature/release-closure-pages-step` (`a2c61d9`) to add the optional manual `.github/workflows/pages.yml` dispatch as a post-tag step in Release Closure. Ready for `Intent & Release` check. |
| 2026-12-24 04:07 | Project Manager | Admin@Crew2 | User checked `Intent & Release` (`checked @ 8f093c5`) and released the Process Change in `autonomous` mode. Proceed with `Changed process documents`. |
| 2026-12-24 04:10 | Admin@Crew2 | Quality@Crew2 | Updated `docs/Syspilot Contracts/release.md` (`4ad6641`) with `Optional Pages dispatch (Closure)` in `## Definitions`, reconciled the tagged-workflow wording, and updated the `**Closure**` oracle. `Project Manager@` accepted via `CONSULTRESPOND`; `ContractStructureTests` passed (`10 tests in 4.369s`, `OK`). Proceed with Quality review. |
| 2026-12-24 04:11 | Quality@Crew2 | Admin@Crew2 | Confirmed workflow separation and the local-only scope. Returned for an explicit, non-blocking disposition when the optional dispatch is attempted but not accepted, and a reference to the existing dispatch prerequisites. |
| 2026-12-24 04:12 | Admin@Crew2 | Quality@Crew2 | Resolved Round 1 (`fcfc86e`): added non-blocking `failed` disposition alongside `dispatched` and `skipped`, distinguished accepted dispatch from deployment/publication evidence, referenced `docs/operations.md` dispatch prerequisites (from `main`, `vMAJOR.MINOR.PATCH`), and verified all three dispositions without a live deployment. `ContractStructureTests` passed (`10 tests in 0.104s`, `OK`). Ready for Round 2 review. |
| 2026-12-24 04:13 | Quality@Crew2 | Project Manager | Verified all three non-blocking Pages dispositions and unchanged workflow separation. Quality proceeds; present the outcome for direct User Validation. |
| 2026-12-24 04:53 | Project Manager | — | User accepted `User Validation` (`checked @ 56e817e`) and approved push. Squash `0af3f94` pushed to `origin/development`; `Crew2` and `development` released. |

## Intent

**Intent:** Make triggering the separate manual GitHub Pages workflow (`.github/workflows/pages.yml`) an explicit optional final step of `Closure` in Syspilot's local `docs/Syspilot Contracts/release.md`, so that Pages stays decoupled from the tagged Release workflow while never being forgotten after a release.<br>
**Oracle:** `docs/Syspilot Contracts/release.md` lists the optional post-tag manual Pages dispatch under `Closure` without coupling `release.yml` or blocking publication; `ContractStructureTests` pass.

## Goals

| Goal | Owner | Oracle | Checked by | Status |
|---|---|---|---|---|
| **Intent & Release** | Project Manager | Intent, integration target, mode, and affected paths are recorded and released by User. | User | checked @ 8f093c5 |
| **Changed process documents** | Admin | Every included path, rationale, check, and required consultation disposition is recorded. | Quality | checked @ fcfc86e |
| **User Validation** | Project Manager | Quality's direct proceed and evidence are presented; User accepts the observable outcome. | User | checked @ 56e817e |
| **Integration & Closure** | Project Manager | Integration target and actual commit are recorded; all other active Goals are checked. | — | done @ 0af3f94 |

## Records

### Integration

**Target:** `enthali/syspilot` branch `development`<br>
**Working branch:** `feature/release-closure-pages-step` in `Crew2` (from `a2c61d9`)<br>
**Integration commit:** `0af3f94` (pushed to `origin/development`; `Crew2` and `development` released)

### Changed Process Documents

| Document | Change and rationale | Consultation | Check / evidence |
|---|---|---|---|
| `docs/Syspilot Contracts/release.md` | Added optional post-tag manual `.github/workflows/pages.yml` dispatch bullet (`Optional Pages dispatch (Closure)`) in `## Definitions` referencing `docs/operations.md` dispatch prerequisites (from `main`, `vMAJOR.MINOR.PATCH` tag input), reconciled the tagged-workflow wording, distinguished an accepted dispatch from Pages deployment or release publication evidence, and updated the `**Closure**` Goal oracle to allow three non-blocking dispositions: `dispatched`, `skipped`, or `failed` (attempted dispatch not accepted). Keeps `.github/workflows/release.yml` decoupled from Pages. | Accepted (`Project Manager@`, `CONSULTRESPOND` 2026-12-24; Round 1 non-blocking `failed` wording + `docs/operations.md` reference per `Quality@Crew2`) | `ContractStructureTests` (`10 tests in 0.104s`, `OK`), `git diff --check` clean |

### Quality Review

| Affected document / kind | Same-kind peer set | Evidence | Finding | Limits |
|---|---|---|---|---|
| `docs/Syspilot Contracts/release.md` / Release Contract template | `profiles/tool-dev/contracts/release.md`, `profiles/generic/contracts/release.md`; `docs/releases/v0.14.0.md` as a completed local instance, not a template peer | Compared Closure ownership and oracles with both peers and walked through skip, accepted dispatch, rejected dispatch, and later deployment failure against `docs/operations.md` and the two workflow definitions. Contextual MECE (`same-document`, 45 distinct Needs) and Trace (both directions, depth 1, 53 distinct Needs), from the three Release Closure Requirements and `SYSP_DOC_OPERATIONS`, reported no structural findings. Both process peers and the graph inputs are unchanged by `fcfc86e`. | On `fcfc86e`, the oracle covers all three non-blocking dispositions. Accepted dispatch establishes only queuing, not deployment or release publication. The shipped peer templates still exclude the local Pages step. | The local process document is not a Need; graph results are contextual only. No live dispatch or deployment was attempted. |

### Supporting Checks

| Scope | Command / result |
|---|---|
| `ContractStructureTests` | `uv run python -m unittest tests.test_contracts_and_actors.ContractStructureTests -v` → `Ran 10 tests in 0.104s`, `OK` |
| Disposition walkthrough (no live deployment) | `skipped`: no dispatch requested, Closure proceeds; `dispatched`: manual request queued from `main` for `vMAJOR.MINOR.PATCH` per `docs/operations.md`, recorded as queued only (distinct from deployment/publication evidence), Closure proceeds; `failed`: attempted dispatch rejected (e.g. permissions), recorded as non-blocking, Closure proceeds. |
| Whitespace / conflict check | `git diff --check` → clean |
| Workflow coupling check | Verified `.github/workflows/pages.yml` remains manual-only (`workflow_dispatch`, `tag` input) and separate from `.github/workflows/release.yml`. |

### Findings & Final Approval

| Round | Severity | Goal / artifact | Owner | Finding or final approval | Commit |
|---|---|---|---|---|---|
| 1 | minor | Changed process documents / Release Closure | Admin | Both the definition and oracle allow only `dispatched` or `skipped`. If a manual request is attempted but GitHub rejects it (for example due to permissions), neither is truthful, yet Pages must never block Closure. Allow a brief non-blocking unsuccessful-attempt disposition, and distinguish an accepted dispatch from successful deployment or publication evidence. Refer to the existing `docs/operations.md` instructions for dispatch from `main` and the tagged input rather than duplicating workflow rules. Verify the three dispositions without a live deployment. (`resolved @ fcfc86e`) | `4ad6641` |
| 2 | — | Changed process documents / Release Closure | Quality | Proceed. Independently confirmed all three dispositions, the existing dispatch prerequisites, and unchanged workflow and profile boundaries. The recorded 10 structure tests passed on `fcfc86e`. Project Manager presents the outcome for User Validation. | `fcfc86e` |
