# Change Contract: tighten-need-authoring (K80)

**Status:** closed<br>
**Definitions:** `docs/Syspilot Contracts/change.md`. Read it first; this Contract applies.<br>
**Current responsibility:** —<br>
**Current blocker:** none<br>
**Created:** 2026-12-30<br>
**Assigned crew:** Crew1<br>
**Branch:** feature/tighten-need-authoring<br>
**Operation Mode:** autonomous<br>

## Handover log

| Date-Time | From Actor | To Actor | Note |
|---|---|---|---|
| 2026-12-30 16:17 +01:00 | User | Project Manager | Released K80 in the proposed autonomous mode; the feature branch starts from `development` at `04760dc`. |
| 2026-12-30 16:18 +01:00 | Project Manager | Architect@Crew1 | Recorded the User's release against `ccd27986645552ee34f78ba397f921012d9d36de`. Architecture & Specification is next. |
| 2026-12-30 16:19 +01:00 | Architect@Crew1 | Quality@Crew1 | Architecture & Specification is ready for its check; Design Review precedes Implementation. |
| 2026-12-30 16:21 +01:00 | Quality@Crew1 | Architect@Crew1 | Architecture & Specification reopened to resolve criterion placement boundaries before Design Review. |
| 2026-12-30 16:22 +01:00 | Architect@Crew1 | Quality@Crew1 | Refined multi-parent and legacy criterion placement boundaries (`da9a819`); ready for re-check. |
| 2026-12-30 16:22 +01:00 | Quality@Crew1 | Architect@Crew1 | Reopened Architecture & Specification for the mixed changed/unchanged criterion block case. |
| 2026-12-30 16:23 +01:00 | Architect@Crew1 | Quality@Crew1 | Clarified mixed changed/unchanged block membership (`a374bf9`); ready for re-check. |
| 2026-12-30 16:24 +01:00 | Quality@Crew1 | Developer@Crew1 | Architecture & Specification checked; Design Review is next, before Implementation. |
| 2026-12-30 16:24 +01:00 | Developer@Crew1 | Architect@Crew1 | Design Review recorded (`none`) at `c66089f`; ready for Architect decision and check. |
| 2026-12-30 16:25 +01:00 | Architect@Crew1 | Developer@Crew1 | Design Review checked @ `c66089f` (accepted `none`). Proceed with Implementation; Infrastructure Impact remains open for `Admin@Crew1`. |
| 2026-12-30 16:26 +01:00 | Developer@Crew1 | Quality@Crew1 | Implementation completed at `2c44a1f`; ready for Quality check. |
| 2026-12-30 16:26 +01:00 | Quality@Crew1 | Admin@Crew1 | Implementation checked; Infrastructure Impact is next. |
| 2026-12-30 16:27 +01:00 | Admin@Crew1 | Quality@Crew1 | Infrastructure Impact assessed; installed shared skill refresh remains assigned to Project Manager at closure. |
| 2026-12-30 16:27 +01:00 | Quality@Crew1 | Technical Writer@Crew1 | Infrastructure Impact checked; User Documentation and Example Sync are next. |
| 2026-12-30 16:29 +01:00 | Technical Writer@Crew1 | Quality@Crew1 | User Documentation and Example Sync recorded as n/a; ready for Quality check. |
| 2026-12-30 16:29 +01:00 | Quality@Crew1 | Tester@Crew1 | Confirmed User Documentation and Example Sync are not applicable; Acceptance Testing is next. |
| 2026-12-30 16:33 +01:00 | Tester@Crew1 | Quality@Crew1 | Acceptance Testing done @ `2db3e47`: semantic walkthroughs, strict docs build, docs build tests, and full QA suite passed. Ready for Quality check. |
| 2026-12-30 16:31 +01:00 | Quality@Crew1 | User | Acceptance Testing checked; presenting the verified skill for direct User Validation. The preceding Tester handoff was received at 16:30 +01:00 (`5e2a0ff`), not 16:33 as recorded. |
| 2026-12-30 16:51 +01:00 | Quality@Crew1 | Project Manager | User accepted K80 directly in chat. Integration & Closure is next; acceptance did not authorize a push. |
| 2026-12-30 16:52 +01:00 | Project Manager | — | Squash-integrated `feature/tighten-need-authoring` (`b268629`) into `development` as `92879b8` (clean 3-file merge). Recorded statistics (`.syspilot/stats/tighten-need-authoring-stat.md`: 184 calls, 302.1 AIU, 34m 03s wall clock, 9% before / 91% from first handover to Quality). Synced `actor-context/syspilot/skills/syspilot.need-authoring/SKILL.md` from `92879b8`, notified `Project Manager:jarvis`, cancelled watchdog, marked K80 Done, and released `Crew1` and `development`. Not pushed to `origin/development` (awaiting User approval). |

## Resources

| Resource | Held by | Status |
|---|---|---|
| Crew1 | Project Manager | released |
| development | Project Manager | released |

## Intent

**Intent:** Make `syspilot.need-authoring` explicit about hidden compound obligations and criterion placement so authors and reviewers can read each Need with its criteria.<br>
**Oracle:** The tool-dev skill and corresponding specification tell authors and Quality to reject independently failable obligations collected under one `shall`, even when `shall` appears only once, and to keep the `ac` block immediately after its `story` and the `vc` block immediately after the `req` or `design` it verifies.

## Goals

| Goal | Owner | Oracle | Checked by | Status |
|---|---|---|---|---|
| **Intent & Release** | Project Manager | Intent, Oracle, mode, and feature branch are recorded; User releases the Contract. | User | checked @ ccd27986645552ee34f78ba397f921012d9d36de |
| **Architecture & Specification** | Architect | `### Impact` records the queries and disposition of each discovered Need plus directly identified artifacts outside graph reach. Specify the two rules and Quality's semantic review check for new and changed Needs; available strict build and graph checks pass. | Quality | checked @ a374bf9 |
| **Design Review** | Developer | Before Implementation, record up to three simpler alternatives and what each drops, or `none`; Architect records the decision. | Architect | checked @ c66089f |
| **Infrastructure Impact** | Admin | Record confirmed impact or no change for tooling, packaging, and workflows. | Quality | checked @ f85d6431df0be49786efdf28ac50f4fc6ad94bce |
| **Implementation** | Developer | The shipped Markdown skill matches the rules and distinguishes splitting independent EARS obligations from referencing a fixed structure through `:realized_by:` or a compact optional design. | Quality | checked @ 2c44a1f |
| **User Documentation** | Technical Writer | Any affected guides and `doc`/`includes` links are coherent, reviewed, and build cleanly. | Quality | n/a (no user-facing guide or `doc`/`includes` link change required; rules live only in `SKILL.md`) |
| **Example Sync** | Technical Writer | Applicable profile artifacts are synchronized within clone-and-own boundaries. | Quality | n/a (change is in `profiles/tool-dev/`; `generic` is ontology-free with no copy; shared Core files untouched) |
| **Acceptance Testing** | Tester | A walkthrough rejects a single `shall` governing independently failable list items, accepts a fixed structure for one obligation, and distinguishes contiguous criterion blocks from misplaced criteria via their parent links. Verify the strict docs and full-suite gate. | Quality | checked @ 2db3e47 |
| **User Validation** | Quality | Present the verified skill and review rules from the crew worktree for User acceptance. | User | checked @ ee0bb96 |
| **Integration & Closure** | Project Manager | All other active Goals are checked; squash-integrate, record statistics, coordinate refresh of the installed shared skill and notification to `Project Manager:jarvis`, and release resources. Push only with User approval. | — | done @ 92879b8 |

## Records

- K80 delivers the rules. Colocation and ID migration across the existing specification belong together in K70.

### Impact

Baseline Impact queries: `get_need_links.py <ID> --direction both --depth 1 --no-build --typed`, once each for `REQ_TD_PROFILE_TOOL_DEV_NEED_AUTHORING` and `REQ_TD_PROFILE_TOOL_DEV_NEED_AUTHORING_REVIEW_SCOPE`.

| Artifact or Need | Disposition | Rationale | Commit |
|---|---|---|---|
| `REQ_TD_PROFILE_TOOL_DEV_NEED_AUTHORING` | Unchanged | Governs shipment and points to the shared skill; the new obligations are specified separately. | — |
| `REQ_TD_PROFILE_TOOL_DEV_NEED_AUTHORING_REVIEW_SCOPE` | Unchanged | Already applies the shared rules to new and changed Needs without blocking unchanged legacy Needs. | — |
| `DOC_PROFILE_TOOL_DEV` | Unchanged | Its `includes` link still identifies the shipped skill through the existing package requirement; no separate user-facing guide is needed for the detailed rules. | — |
| `US_TD_PROFILE_TOOL_DEV` | Unchanged | The new requirements refine the existing profile capability without changing user intent. | — |
| `VC_TD_PROFILE_TOOL_DEV_NEED_AUTHORING_1` | Unchanged | Verifies the package and coverage of content types, not individual semantic rules. | — |
| `VC_TD_PROFILE_TOOL_DEV_NEED_AUTHORING_2` | Unchanged | Seed targets, installation paths, and profile scope do not change. | — |
| `VC_TD_PROFILE_TOOL_DEV_NEED_AUTHORING_4` | Unchanged | Verifies who applies the rules and to which Needs, not the outcome of an individual review. | — |
| `REQ_TD_NEED_AUTHORING_ATOMIC_OBLIGATION` | Added | Separates independently failable obligations even under one `shall`. | `1592765` |
| `VC_TD_NEED_AUTHORING_ATOMIC_OBLIGATION` | Added | Contrasts a hidden compound obligation with one obligation referencing a fixed structure. | `1592765` |
| `REQ_TD_NEED_AUTHORING_AC_PLACEMENT` | Added / refined | Requires each new or changed `ac` Need to sit in the contiguous `ac` block after the story identified by `:validates:` (first listed when multiple); colocated unchanged `ac` Needs for that story belong to the block, and unchanged legacy criteria outside it remain non-blocking. | `a374bf9` |
| `VC_TD_NEED_AUTHORING_AC_PLACEMENT` | Added / refined | Covers physical adjacency, mixed changed/unchanged blocks for the same story, first-listed multi-parent placement, and non-blocking unchanged legacy criteria outside the block. | `a374bf9` |
| `REQ_TD_NEED_AUTHORING_VC_PLACEMENT` | Added / refined | Requires each new or changed `vc` Need to sit in the contiguous `vc` block after the `req` or `design` identified by `:verifies:` (first listed when multiple); colocated unchanged `vc` Needs for that parent belong to the block, and unchanged legacy criteria outside it remain non-blocking. | `a374bf9` |
| `VC_TD_NEED_AUTHORING_VC_PLACEMENT` | Added / refined | Covers physical adjacency, mixed changed/unchanged blocks for the same parent, first-listed multi-parent placement, and non-blocking unchanged legacy criteria outside the block. | `a374bf9` |
| Outside graph reach: `profiles/tool-dev/skills/syspilot.need-authoring/SKILL.md` | Implementation | Existing shared realization; add authoring and Quality review guidance without changing frontmatter or installation. | `2c44a1f` |
| Outside graph reach: `tests/test_flight_profiles.py` | Unchanged | Existing tests cover package structure and scope, not semantic prose; acceptance uses walkthroughs. | — |
| Outside graph reach: `docs/actor-skills.md`, `profiles/tool-dev/profile.md` | Unchanged | Both list the existing skill; neither duplicates its rules. | — |

### Architecture Decision Records (ADR)

| Decision | Rationale | Commit |
|---|---|---|
| Keep both checks in the shared skill and verify them by semantic walkthrough. | Counting `shall` cannot determine whether obligations fail independently, and valid parent links do not establish source placement. No new parser, lint gate, or legacy migration is needed. | `1592765` |

### Design Decision Records (DDR)

| Decision | Rationale | Commit |
|---|---|---|

### Design Review

| Suggestion | Drops | Architect decision | Reason | Commit |
|---|---|---|---|---|
| none — editing the existing Markdown-only `SKILL.md` with semantic walkthrough verification is already minimal; no new parser, lint gate, ontology change, or legacy migration is proposed. | — | accepted | Updating the existing shared `SKILL.md` with semantic walkthroughs is already the simplest mechanism; no simpler alternative exists without dropping part of the Oracle. | `c66089f` |

### Infrastructure & Tooling

| Surface | Change or assessment | Commit |
|---|---|---|
| Profile packaging and Setup | No tooling change: `profiles/tool-dev/profile.toml` still names the same Setup entry; `setup-admin.md` installs all profile skills into `<jarvis-actors-folder>/skills/`. The skill remains one Markdown file with unchanged frontmatter and no scripts; the existing seed links and profile packaging tests remain applicable. `generic` has no copy of this tool-dev-only skill. | `480ca321` |
| Installed shared skill | The installed `C:\workspace\actor-context\syspilot\skills\syspilot.need-authoring\SKILL.md` exists but differs from the changed profile source. Editing the shipped file does not itself refresh the installed copy; Integration & Closure already assigns coordination of that refresh to Project Manager. No installed shared skill was modified in this assessment. | `480ca321` |
| Documentation, CI and release | No workflow or build-tool change: the diff changes the skill and its RST specification, not `docs/conf.py`, documentation dependencies, scripts, or `.github/workflows/`. The existing Release workflow builds docs strictly and runs the full test suite; Pages builds documentation from a selected release tag. The new RST content remains subject to those existing checks. | `480ca321` |

### Verification

| Owner | Command, walkthrough, or review | Outcome | Commit |
|---|---|---|---|
| Admin | Compared `04760dc..480ca321` file list and skill diff; inspected profile manifest, Setup installation, skill/seed packaging tests, Release and Pages workflows; compared installed and shipped skill SHA-256 hashes; `git diff --check 04760dc..480ca321` | No infrastructure or workflow changes required. Installed shared skill differs and requires the closure refresh already assigned to Project Manager; diff whitespace check passed. | `480ca321` |
| Architect | `uv run python docs/docs-build.py clean`; `git diff --check` | Strict Sphinx build and all five graph warnings-as-checks passed; diff clean. | `1592765` |
| Architect | Impact on each new requirement (`both`, depth 1); Trace on `REQ_TD_NEED_AUTHORING_ATOMIC_OBLIGATION` (`both`, depth 1); MECE same-document peer checks from the new atomicity requirement and criterion | All three new story/requirement/criterion chains had exactly the expected links. The six requirement and seven verification peers have distinct scopes. Graph checks do not prove semantic compliance; the skill walkthroughs remain downstream. | `1592765` |
| Architect | `uv run python docs/docs-build.py clean`; `git diff --check` | Strict Sphinx build (0 schema warnings, all five graph checks passed) and diff clean after refining placement boundaries. | `da9a819` |
| Architect | `uv run python docs/docs-build.py clean`; `git diff --check` | Strict Sphinx build (0 schema warnings, all five graph checks passed) and diff clean after clarifying mixed-block membership. | `a374bf9` |
| Quality | `analyze_mece.py <ID> --scope same-document` for each of the 13 Need IDs in Impact | Reviewed the exact same-type sets: all 6 requirements and 7 VCs in `need_authoring.rst` and all 18 docs in the documentation registry, each minus the queried object. The tool-dev story had no same-document peer, so no horizontal judgment for that story. Atomicity, AC placement, and VC placement have distinct obligations; no structural findings. Coverage is a semantic judgment, not inferred from links. | `1592765` |
| Quality | `analyze_trace.py <ID> --direction both --depth 1` for the same 13 IDs; read each reported neighborhood and the MECE sets (81 distinct Needs combined) | No unresolved edges. The three new requirement/VC pairs connect to the tool-dev profile story; the card continues to trace to the shipped-skill requirement. The story's existing validation links include `AC_SETUP_3` and `AC_SETUP_4` outside the story source. The tool-dev ontology also permits multiple criterion targets; the placement decision cannot be inferred from graph validity. The profile AC's existing five-Contract count differs from the package requirement's six; that inventory discrepancy predates K80 and is outside this rule-only Change. | `1592765` |
| Quality | Repeated same-document MECE and bidirectional depth-one Trace for the 13 Impact IDs; reviewed all four revised Needs | All 26 structural outputs match the previous round. First-listed placement and non-blocking legacy criteria outside the block now have explicit outcomes. Semantic review found one remaining boundary inside the block. | `da9a819` |
| Quality | Repeated the same 26 MECE/Trace queries and reviewed both revised placement requirements and their VCs against the open case | Peer sets, edges and limitations are unchanged. Both rules accept an unchanged criterion for the same parent inside the contiguous block without making legacy criteria elsewhere blocking. The first-listed target and noncontiguous failure boundaries remain explicit. This checks the specification; the shipped skill still requires the acceptance walkthroughs. | `a374bf9` |
| Developer | `.venv\Scripts\python.exe -m unittest tests/test_flight_profiles.py`; `git diff --check`; directory check on `profiles/tool-dev/skills/syspilot.need-authoring/` | 33 tests OK (7.899s); diff clean; only `SKILL.md` present with unchanged frontmatter. Prose-wording tests are not fabricated (semantic walkthroughs belong to Acceptance Testing). | `2c44a1f` |
| Quality | Compared the shipped skill to the atomicity, AC placement and VC placement requirement/criterion pairs; checked the committed diff | The authoring and Quality rules cover independent pass/fail, fixed structures, first-listed targets, mixed blocks and non-blocking legacy criteria outside them. Reused the same-document MECE and bidirectional depth-one Trace evidence: the shipped Markdown was the only non-Contract change and no Need, link or ontology changed. The 33 recorded profile tests cover packaging; acceptance walkthroughs and the full suite remain open. | `2c44a1f` |
| Technical Writer | Inspected `docs/actor-skills.md`, `docs/profiles.md`, `profiles/tool-dev/profile.md`, `DOC_PROFILE_TOOL_DEV` in `docs/syspilot/documentation/index.rst`, `profiles/generic/skills/`, and `git diff --stat 04760dc..HEAD` | User guides and `profiles/tool-dev/profile.md` only name `syspilot.need-authoring` and do not duplicate its rules; `DOC_PROFILE_TOOL_DEV` traces through `REQ_TD_PROFILE_TOOL_DEV_NEED_AUTHORING`. `profiles/generic/skills/` has no `syspilot.need-authoring` copy and shared Core files are untouched. Both Goals are `n/a`. | `019eadd` |
| Tester | Tabletop walkthrough of `profiles/tool-dev/skills/syspilot.need-authoring/SKILL.md` against `VC_TD_NEED_AUTHORING_ATOMIC_OBLIGATION`, `VC_TD_NEED_AUTHORING_AC_PLACEMENT`, and `VC_TD_NEED_AUTHORING_VC_PLACEMENT` | Pass (tabletop, no live prose linter). Atomicity rejects one `shall` governing independently failable list items, accepts a single obligation referencing a fixed structure via `:realized_by:` or compact optional `design`, and does not shield hidden separate obligations. Both AC (`:validates:`) and VC (`:verifies:` to `req`/`design`) placement accept contiguous blocks, mixed changed/unchanged blocks for the same parent, first-listed multi-parent placement, and non-blocking unchanged legacy criteria elsewhere; both reject criteria separated by another Need/section or placed beside a different or non-first parent despite valid links. Confirmed in `need_authoring.rst` itself (new K80 pairs are colocated; unchanged legacy `VC_TD_PROFILE_TOOL_DEV_NEED_AUTHORING_1..4` remain non-blocking). | `2db3e47` |
| Tester | `uv run python docs/docs-build.py clean`; `uv run python docs/test_docs_build.py -v`; `uv run python -m unittest discover -s tests -v`; `git diff --check 04760dc..HEAD` | Strict Sphinx build passed (0 schema warnings, all 5 Needs-graph checks passed, `needs` exported). Docs build tests: 4 OK (0.006s). Full QA suite: 96 OK (33.764s, 0 skipped). Diff whitespace check clean. | `2db3e47` |

### Findings & Final Approval

| Round | Severity | Goal | Owner | Finding or approval | Commit |
|---|---|---|---|---|---|
| 1 | major | Architecture & Specification | Architect | Define and add walkthrough cases for placement when (1) a new or changed criterion has multiple valid parent targets and cannot sit after all of them, or (2) a new/changed criterion or changed parent shares a chain with unchanged, non-colocated legacy criteria. The tool-dev ontology permits multiple targets, while `REQ_TD_PROFILE_TOOL_DEV_NEED_AUTHORING_REVIEW_SCOPE` forbids blocking unchanged legacy Needs. The new rules say every related criterion must form one block but do not say what passes in these cases. Specify the outcome without implicitly requiring K70's legacy migration or an ontology change. | `resolved @ da9a819` |
| 2 | major | Architecture & Specification | Architect | Distinguish membership in a placement block from what Quality checks. Both revised rules require an uninterrupted block of new or changed criteria immediately after the parent. Under that wording, `[parent][unchanged criterion for that parent][new criterion for that parent]` fails even though the entire block is correctly placed. Define that a correctly colocated unchanged criterion can be part of the block, and cover this mixed block in the AC and VC walkthroughs without changing the exception for unchanged criteria elsewhere. | `resolved @ a374bf9` |
| 3 | — | Architecture & Specification | Quality | No open findings. The specification covers independently failable obligations and both placement rules, including mixed blocks; the recorded strict build and graph checks passed. | `a374bf9` |
| 1 | — | Implementation | Quality | No findings. The shipped skill matches the checked specification without changing frontmatter or adding executable logic. | `2c44a1f` |
| 1 | — | Infrastructure Impact | Quality | No findings. The branch diff and Admin's inspection support no tooling, packaging or workflow changes. The shipped skill update does not refresh the installed copy; Project Manager owns that closure action. The prior MECE and Trace results stand because the assessment changed only the Contract. | `f85d643` |
| 1 | — | User Documentation / Example Sync | Quality | Both `n/a` dispositions confirmed. The guides and profile card only identify the skill, and the card still traces through the existing package requirement. Generic ships no corresponding skill, and no shared Core files changed. The assessment changed only the Contract, so prior MECE and Trace evidence still applies. | `93a05a5` |
| 1 | — | Acceptance Testing | Quality | No findings. The walkthroughs cover all three VCs and negative placement cases; they assess guidance, not a live linter. The tester recorded a zero-warning strict build, all five graph checks, four build-script tests and 96 full-suite tests with no skips. Only the Contract changed after the tested revision, so the test and prior MECE/Trace evidence remain applicable. | `2db3e47` |
| 1 | — | User Validation | User | Accepted K80 directly in chat. No push approval was requested or given. | `ee0bb96` |
