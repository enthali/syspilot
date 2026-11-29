# Change Contract: coding-guidelines-and-actor-seeds

**Status:** closed<br>
**Process owner:** Project Manager<br>
**Current responsibility:** Project Manager<br>
**Current blocker:** none<br>
**Created:** 2026-11-28<br>
- **Operation Mode**: autonomous

- **autonomous** - every actor decides on its own; when genuinely unsure, it asks the user directly and pauses only its own step until answered.

## Handover log

Owned by: Project Manager

The handing-over actor appends one line as the last act before handing over, in the same commit that changes `Current responsibility`, taking `Date` as `YYYY-MM-DD` and `Time` as `HH:MM` in 24-hour local time from the system clock at that moment. The note states what the owner did and the facts that change the next owner's situation; evidence stays in the owner's section and remaining work in the open rows. The handover goes to the next actor that follows from the logical flow of the Change. The log explains transitions; the header stays authoritative.

| Date | Time | From | To | Note |
|--|--|--|--|--|
| 2026-11-28 | 07:24 | Project Manager | Architect | The User released the autonomous Change. The agreed initial guideline wording and role-specific starter text are recorded in Intent And Outcome. |
| 2026-11-28 | 07:33 | Architect | Admin | Specified the guidelines page, the nine seeds and the Setup changes; dispositions are in Affected Artifacts. Open for you: whether one-paragraph summaries of this size render acceptably in Jarvis, and how existing Actor files and manual creation behave. |
| 2026-11-28 | 07:33 | Admin | Architect | Found a multiline round-trip gap and recorded the Jarvis assessment limits. The Architect's consulted constraints need specification before the infrastructure assessment can close. |
| 2026-11-28 | 07:34 | Architect | Admin | Specified the constraints: one physical line per seed, no control character or backtick in a substituted path (rejected, never altered), readback checks in the VCs. Your Infrastructure row can close. |
| 2026-11-28 | 07:35 | Admin | Architect | The revised readback VC names an `actor.yaml` description, but Jarvis writes a `summary` field. Infrastructure remains pending until this discrepancy is resolved. |
| 2026-11-28 | 07:36 | Architect | Admin | `SYSP_VC_SETUP_ACTORS_10` now names the `actor.yaml` `summary` field; no other spec text uses `description` for it. Your Infrastructure row can close. |
| 2026-11-28 | 07:35 | Admin | Quality | Completed the Jarvis infrastructure assessment with its limits recorded. The coding guidelines page is ready for its owner. |
| 2026-11-28 | 07:36 | Quality | Technical Writer | Created `docs/coding-guidelines.md` with the agreed wording. It is not yet in the navigation, so the build warns `toc.not_included`; adding it is yours. My Quality review row stays pending until Developer and Tester have delivered. |
| 2026-11-28 | 07:39 | Technical Writer | Developer | Navigation, guides, and nine seeds are in place and fact-checked. Example sync stays open until the three source role cards can be mirrored. |
| 2026-11-28 | 07:43 | Developer | Technical Writer | Setup, three role cards and tests are done and checked. The Example cards still need the three sentences, which turns the one failing test green. |
| 2026-11-28 | 07:44 | Technical Writer | Developer | Mirrored Quality's card. The Developer and Tester source sentences omit parts of the duties their role-card VCs require; Example sync stays open until those are corrected. |
| 2026-11-28 | 07:44 | Developer | Technical Writer | Developer and Tester sentences now carry the full duties of their role-card VCs: code or tests, and writing or changing tests. Please mirror both. |
| 2026-11-28 | 07:45 | Technical Writer | Tester | Example sync is complete: the three cards match their sources, the parity check passes, and the documentation builds cleanly. |
| 2026-11-28 | 07:51 | Tester | Quality | Added 28 acceptance tests; all pass and 23 mutants are killed, no defect found. Evidence is text-level; no live Setup or Jarvis run. |
| 2026-11-28 | 07:55 | Quality | Tester | Revise: your 07:52 row is later than its commit `93a3cd5` (07:51:26); correct the stamp. Build, 302 tests, MECE and Trace clean. |
| 2026-11-28 | 07:55 | Tester | Quality | Corrected my 07:52 stamp to 07:51, the clock time of its commit. No other change. |
| 2026-11-28 | 07:55 | Quality | User | Proceed. Build, 302 tests, MECE and Trace clean; Tester stamp corrected. No live Setup run; setup.md step 2 is reconciled with setup-actor-models at integration. |
| 2026-11-28 | 07:56 | User | Project Manager | The Project Manager recorded the User's explicit delegation of validation. Closure still needs live Setup evidence. |

## Intent And Outcome

**Status:** approved<br>
**Approval evidence:** On 2026-11-28 the User agreed to one starter context per Actor and a visible project-owned guidelines page maintained by Quality with User agreement. The User then selected one autonomous Change for the Syspilot pilot and Setup seeds together, and asked that the discussed wording and solution be available in the Contract before release. This settles intent, not Contract release.

### Goal

Make coding guidelines a visible, maintainable project document that contributors follow and Quality reviews against. Apply the guidelines in Syspilot and give target projects an adaptable copy and role-specific starter contexts through Pristine Setup.

### Value

Humans and Actors can find the same rules without relying on private reviewer memory. Setup can use one starter text per role because the role-specific directions are data, not branches in the procedure. The Project Manager needs the Contract registry to initialize Contracts; other Actors receive the active Contract instance through its handoff.

### Scope

- Add `docs/coding-guidelines.md` to Syspilot's documentation navigation. Use this page as the Setup example so the pilot and the released source share one baseline.
- Name Quality as the page owner in the document. Quality maintains the rules with User agreement and reviews code and test changes against them. Contributors follow the guidelines when changing code or tests; findings identify the relevant rule and deviation.
- In Setup, confirm the applicable guidelines path before composing Actor summaries. Use the project's existing guidelines when confirmed; otherwise install the visible, project-owned example. The example is editable by the target project after handoff.
- Supply one minimal `context.md` seed per base Actor in `Example Actor Memory Seeds`. Each is the complete starter text for its role, including the role and role-card pointer. Setup takes the role's seed from the pinned release, substitutes the confirmed project paths, and passes the resulting text as the Jarvis `summary`; Jarvis creates `context.md`. The manual creation path presents the same rendered text. The seed sources stay in the Syspilot release. Existing Actors own their `context.md` and make any additions themselves.

### Initial Guideline Wording

The initial page starts with this ownership statement and these three rules. After adoption, the guideline page is the authoritative source; this Contract captures the initial intent.

> **Owner: Quality.** Quality maintains these guidelines and changes them only after agreement with the User. Anyone can propose a change.

1. **Verify bidirectional traceability between specifications and the code and tests that implement and verify them.** A reviewer can navigate from changed behavior to the relevant specification and verification, and back. This does not require a requirement ID in every function.
2. **Document interface behavior and non-obvious decisions.** Document the behavior and constraints of affected interfaces. Explain why when an implementation decision is not obvious from the code.
3. **Keep one authoritative source for each rule.** Refer to it rather than restating the rule. Before updating a duplicate, check whether it can be replaced by a reference. Code and tests implement or verify specified behavior; they are not competing statements of the rule.

### Role-Specific Seed Text

Every seed names the role and points to its role card. The following lines distinguish the roles; braces denote project-root-relative paths resolved by Setup.

| Actor | Additional starter text |
|---|---|
| Project Manager | Find the project's Contract templates in `{contract registry path}` when initializing a Contract. |
| Developer | Follow the project's coding guidelines in `{coding guidelines path}` when changing code or tests. |
| Tester | Follow the project's coding guidelines in `{coding guidelines path}` when writing or changing tests. |
| Quality | Review code and test changes against the project's coding guidelines in `{coding guidelines path}`. Cite the applicable rule in findings. |
| Admin, Architect, Release, Research, Technical Writer | Role and role-card pointer only. |

The role texts refer to the guidelines rather than copying the rules into Actor memory. The rules apply to anyone changing code or tests, whether or not their seed mentions them. The handoff identifies the active Contract instance; the registry pointer is for the Project Manager's intake and initialization work.

### Observable Outcome

- Syspilot's published documentation navigation exposes the three-rule page, which identifies Quality as owner and can be cited directly in a review finding.
- Setup in a project without guidelines installs a navigable, editable example; Setup in a project with confirmed guidelines uses that path and preserves the existing document.
- All nine seeds render with resolving project-root-relative references. Automatic and manual creation use equivalent rendered text. The Project Manager receives the registry pointer, Developer and Tester receive the guideline pointer with a contributor instruction, and Quality receives it with a review instruction.
- Setup leaves existing Actor memory intact. Applicable automated checks and the strict documentation build pass.

## Artifacts, Ownership And Process Gates

**Applicability:** Each artifact owner decides and updates its own row.<br>
**Scope change:** When the approved intent widens after a row reached a terminal status, `Intent and outcome` returns to `draft` until it is approved again, and each owner whose terminal row the wider intent may affect reassesses it: the owner sets the row back to `pending` or records in the row why its evidence still holds.<br>
**Ownership:** The `Owner` column of this table is the only statement of artifact and gate ownership in the Contract; section headings name no artifact owner.<br>
**Status:** pending

| Artifact or gate | Included | Owner | Completion evidence | Status |
|---|---|---|---|---|
| Intent and outcome | yes | Project Manager | Goal, value, scope, and observable outcome are explicit and approved | approved |
| Contract release | yes | User | The User wrote "contract freigegeben" in chat on 2026-11-28 at 07:24 after reviewing the updated Contract; recorded by the Project Manager | approved |
| Version control | yes | Project Manager | `feature/coding-guidelines-and-actor-seeds`, including `setup-actor-models`, squash-integrated into `development` at `1482046` | merged |
| Infrastructure impact | yes | Admin | Jarvis 0.36.0 source and isolated storage/collision probes assessed; live UI and actual seeds remain unverified | complete |
| Product specification and architecture decisions | yes | Architect | Record affected artifact dispositions and verify the specification and evidence boundaries | approved |
| Coding guidelines | yes | Quality | `docs/coding-guidelines.md` created with the ownership statement and the three numbered rules of Intent And Outcome, worded as there and without Needs markup or Syspilot references; the strict build reports only the missing toctree entry, which the Technical Writer adds. The User agreed this wording when approving the Contract on 2026-11-28 | complete |
| User-facing documentation | yes | Technical Writer | Navigation, Setup guidance, and documentation ownership map updated; Architect fact-check and strict build passed | complete |
| Example sync | yes | Technical Writer | Nine starter texts checked; the three example role cards match their sources, and the parity test and strict build pass | complete |
| Implementation and unit verification | yes | Developer | Setup consumes the pinned seeds and guideline source as specified; focused checks are recorded | complete |
| Acceptance test design and results | yes | Tester | Evidence covers both guideline paths, summary rendering and delivery, and preservation of existing Actor memory | complete |
| Quality review | yes | Quality | Independently assess the Setup and seed changes against the agreed rules and record a judgment | complete |
| User validation and approval | not applicable: User explicitly delegated validation of this Change to the Project Manager | User | The User delegated validation in chat on 2026-11-28 for this Change and the separate model follow-up; no direct User validation occurred | not applicable |
| Closure decision | yes | Project Manager | Delegated validation completed with documented evidence limits; combined integration checked | complete |

## Architecture And Specification

**Status:** approved

### Affected Artifacts

The Architect re-ran the depth-1 query in both directions on the rebuilt implementation baseline of this branch for `SYSP_REQ_SETUP_ACTORS`, `SYSP_REQ_SETUP_INSTALLATION`, `SYSP_REQ_SETUP_DOCS`, `SYSP_REQ_QUALITY`, `SYSP_REQ_DEVELOPER`, `SYSP_REQ_TESTER`, `SYSP_REQ_EXAMPLES`, `SYSP_REQ_TECHNICAL_WRITER` and the two new requirements. The branch does not contain the unintegrated `setup-actor-models` criteria. Dispositions:

| Artifact | Owner | Disposition |
|---|---|---|
| `docs/syspilot/requirements/req_quality.rst`, `req_developer.rst`, `req_tester.rst`, `req_examples.rst`, `req_setup.rst`, `req_technical_writer.rst` | Architect | Specified in this commit: `SYSP_REQ_CODING_GUIDELINES` (+ `SYSP_VC_CODING_GUIDELINES_1/2`, `SYSP_VC_QUALITY_4`, `SYSP_VC_DEVELOPER_3`, `SYSP_VC_TESTER_4`); `SYSP_REQ_ACTOR_SEEDS` (+ `SYSP_VC_ACTOR_SEEDS_1/2`); changed `SYSP_REQ_SETUP_ACTORS` (+ `SYSP_VC_SETUP_ACTORS_2/4`, new `SYSP_VC_SETUP_ACTORS_10`), `SYSP_REQ_SETUP_INSTALLATION` (+ `SYSP_VC_SETUP_INSTALLATION_6`) and `SYSP_REQ_SETUP_DOCS` |
| `docs/coding-guidelines.md`, navigation entry in `docs/index.rst` | Quality (page), Technical Writer (navigation) | New. Page content as in Intent And Outcome; generic, no Needs markup, numbered rules |
| `docs/Syspilot Actors/Developer.md`, `Tester.md`, `Quality.md` | Developer | One generic sentence each: Developer and Tester follow the project's coding guidelines when changing code or tests; Quality reviews code and test changes against them and cites the rule. No path in a card; the path comes from the seed |
| `docs/Example Actors/` (same three cards) | Technical Writer | Identical to the Syspilot cards; no new deviation |
| `docs/Example Actor Memory Seeds/` (nine seeds + `index.md`), toctree entry, `doc` Need | Technical Writer | New folder per `SYSP_REQ_ACTOR_SEEDS`; the `doc` Need `includes` that requirement and sits in the ownership map |
| `docs/Syspilot Contracts/setup.md` | Developer | Actor table and summary composition (seed substitution, no Setup-composed text), step 5 and the manual path (every path of the rendered summary), the Actor-files gate, guidelines-path confirmation before summary composition, the inventory rows (guidelines seeded copy; seeds are release-owned and not installed), the generated root navigation |
| `tests/` for Setup record rules and fixtures (`setup_record_rules.py`, `test_setup_gate_fixtures.py`, `test_setup_contract_feedback.py`, `test_acceptance_setup_*.py`) | Developer, Tester | Impacted where they assert "both paths" or the summary text |
| `docs/getting-started.md`, `docs/upgrade.md` (nine-Actor step: context must name role card and registry), `docs/operations.md`, `docs/product-model.md`, `docs/change-contract.md` | Technical Writer | Reassess against the changed Actor memory content and the guidelines |

No other artifact is a candidate at depth 1. `SYSP_REQ_SETUP_NAMING` is unchanged; `SYSP_REQ_SETUP_INSTALLATION` refers to its collision rule.

### Decisions And Evidence

| Decision or check | Evidence |
|---|---|
| Setup sequencing | `setup-actor-models` remains open and touches the same Actor setup procedure. The specification edits here sit in other paragraphs of `SYSP_REQ_SETUP_ACTORS` (summary and manual creation), and the new VC is numbered `SYSP_VC_SETUP_ACTORS_10` because `setup-actor-models` uses `_9`. The Developer reconciles `setup.md` step 2 against the integrated result when the second of the two branches integrates. |
| Onboarding check (#64) | The expected per-role pointers are now one authoritative set: `SYSP_REQ_ACTOR_SEEDS` names them per role, and `SYSP_REQ_SETUP_ACTORS` requires each summary to be its rendered seed. A later onboarding check verifies against that set; it needs no other definition. |
| Review independence | Quality owns the guideline rules. `SYSP_REQ_CODING_GUIDELINES` fixes structure and ownership, not the rules, so Quality and the User change rules without a specification change. The first content is verified once in the Quality row of this Contract. Review of the Setup and seed realization remains separate from authoring the rules. |
| Universal registry instruction removed | The approved Intent gives each seed the role, role card and role-specific pointers only. The previous requirement made every summary tell every Actor to read the Contract registry each session. This specification follows the Intent: only the Project Manager seed names the registry; other Actors receive the Contract instance through its handoff. Consequence: an Actor not reached by a handoff no longer reads the registry unprompted. |
| Seed shape | A seed file is the title `# <Actor name>` and one paragraph, the same text Jarvis writes as `context.md` (Jarvis 0.36.0 `actorCreation.js`: title, blank line, summary). Setup passes the paragraph as `summary`; placeholders sit in code spans so the replaced paths are code spans. Seeds hold pointers, not rules. |
| Guidelines path | Confirmed existing path is used unchanged; otherwise the seeded copy `docs/coding-guidelines.md` is installed at the same path and listed in the navigation. There is no decline, because three summaries name the path. An occupied destination follows the `SYSP_REQ_SETUP_NAMING` collision rule. |
| Open for the owners | The Technical Writer decides whether the Quality-owned page needs its own `doc` Need; the specification relies on `realized_by` of `SYSP_REQ_CODING_GUIDELINES` and does not require one. The Admin confirms that one-paragraph summaries of this size render acceptably in Jarvis. The previous `SYSP_REQ_SETUP_DOCS` text omitted the `model-considerations` entry that `setup.md` already lists; it is added in the same sentence. |
| Verification | Strict documentation build: zero warnings. Impact re-run after the edit shows the new requirements with their VCs and `SYSP_US_*` links. |

## Infrastructure Impact

**Status:** complete

| Check | Evidence and limit |
|---|---|
| Summary storage and size | Installed Jarvis Core 0.36.0 `actorCreation.js` accepts any non-blank string without a maximum and writes the supplied summary after the title in `context.md`. In a disposable directory, a 1,092-character single-line sample round-tripped through `context.md` and YAML. This is not a tested size limit or proof of visual usability; the actual seeds do not exist yet. Other supported Jarvis versions and the active extension host were not verified. |
| Display and manual creation | In 0.36.0 the ACTORS tooltip receives the summary as a plain string, while the agent description collapses whitespace. The `jarvis.newActor` command uses the same file writer as the creation tool, with a single-line input labelled `Description of the Actor (required)` and a subsequent optional-model picker. Source inspection does not establish how much text is visible, whether long input is convenient, or a live manual round-trip. |
| Exact-text boundary | A Markdown paragraph may contain physical line breaks. In an isolated 0.36.0 writer probe, `First line\nsecond line` was written to `context.md` with the newline but parsed from `actor.yaml` as `First line second line`; manual entry also uses a single-line input. The specification now constrains seeds and substituted paths to address this boundary. |
| Existing Actors | The 0.36.0 creation tool rescans and returns `created: false` before writing when a target folder or matching name is found; the manual command checks the same collision helper. A disposable existing-folder probe returned the folder with its context unchanged. This does not prove a live Setup run, concurrent creation safety, or preservation under unrelated Actor operations. |
| Architect consultation | The Architect specified a single physical line per seed paragraph, rejection of substituted paths containing control characters or backticks without alteration, and verification of rendered paths and file readback. `SYSP_VC_SETUP_ACTORS_10` now names the `actor.yaml` `summary` field that 0.36.0 writes. No live UI test was performed. |

## User-Facing Documentation

**Status:** complete

### Documentation Plan And Ownership

| Surface | Ownership and requirement coverage |
|---|---|
| `docs/index.rst`, `docs/getting-started.md`, `docs/operations.md`, `docs/upgrade.md` | Technical Writer; navigation and Setup guidance for `SYSP_REQ_SETUP_ACTORS`, `SYSP_REQ_SETUP_INSTALLATION`, and `SYSP_REQ_SETUP_DOCS` |
| `docs/coding-guidelines.md`, `docs/Example Actor Memory Seeds/index.md` | `SYSP_DOC_CODING_GUIDELINES` includes `SYSP_REQ_CODING_GUIDELINES`; Quality still owns the guide's rules. `SYSP_DOC_ACTOR_SEEDS` includes `SYSP_REQ_ACTOR_SEEDS`; Technical Writer owns the seed documentation. |
| `README.md`, `docs/index.rst` | The User asked on 2026-11-28 to drop the general experimental label in the next Change because several projects now use Syspilot. Specific limitations and historical records stay unchanged. |

### Consultations And Factual Reviews

Architect's `CONSULTRESPOND` on `9a1d304` (2026-11-28) confirmed all nine seeds,
both documentation Needs, and the navigation and guides against the approved
requirements. Clarified that Setup adds only the installed example guidelines
to target navigation and that manual starter text uses one line and paths
without backticks or control characters.

### Changed Documentation And Verification

| Surface | Disposition and evidence |
|---|---|
| Navigation and user guides | Added entries for the guidelines and seeds, explained the existing-guide and example-guide paths, and replaced the universal registry instruction in the upgrade guide with the role-specific pointers. The Product Model and Change Contract guides do not prescribe the old startup pointers and need no change. |
| Checks | Strict documentation build passed; `tests.test_acceptance_setup_examples` and `tests.test_setup_bootstrap_prompt` passed (32 tests). |

## Example Sync

**Status:** complete

| Artifact | Disposition and evidence |
|---|---|
| `docs/Example Actor Memory Seeds/` | Added nine seeds plus their index. Checked each seed for a matching heading, one physical paragraph line, and the exact code-span placeholder set for its role. This checks source shape, not delivery through Jarvis. |
| `docs/coding-guidelines.md` | Quality's generic page is the example source; no duplicate is maintained. |
| `docs/Example Actors/` | Mirrored Quality's sentence from `26c19df` and the corrected Developer and Tester sentences from `7af5175`. The latter now cover changing code or tests and writing or changing tests respectively, as their role-card VCs require. No new deviation. |
| Checks | `python -m unittest tests.test_acceptance_setup_examples tests.test_setup_contract_feedback` passed all 57 tests, including the previously failing card parity check. `python docs/docs-build.py clean` passed. |

## Implementation And Unit Verification

**Status:** complete

### Decisions And Evidence

Setup reads the nine seeds and renders each paragraph by replacing placeholders only, so automatic and manual creation show the same text; a Setup-composed text would diverge between the two paths. The guidelines path is confirmed in Phase 1 step 6, in the new section Coding Guidelines Path, because the manual path shows the nine summaries before the Phase 1 tool check ends. A path with a control character or a backtick is asked for again and never altered, because altering it would put a path in the summary that the User did not confirm. The universal instruction to read the registry every session is removed; only the Project Manager seed names it.

### Changed Artifacts And Verification

- `docs/Syspilot Contracts/setup.md`: guidelines path section, inventory rows `Coding guidelines` and `Syspilot actors`, root navigation sentences, summary composition, Actor steps 2 and 5, manual path, Actor-files gate, Evidence Summary row `Coding guidelines`.
- `docs/Syspilot Actors/Developer.md`, `Tester.md`, `Quality.md`: one generic sentence each, no path.
- `tests/test_setup_contract_feedback.py`: the assertion of the removed universal registry instruction now asserts its absence, new `ActorSeedAndGuidelinesTests`.
- Commands: `python docs/docs-build.py clean` passed with no warning. `python -m unittest discover -s tests` ran 274 tests with one failure, `test_acceptance_setup_examples.DeviationTests.test_every_card_is_identical_unless_declared`: the three Example cards do not yet carry the new sentences. That is the Technical Writer's pending Example sync and closes with it.
- Limit: no Setup was run live; the evidence is the Contract text and its tests. `setup.md` step 2 on this branch is the pre-`setup-actor-models` text; reconciliation follows when the second branch integrates.

## Acceptance Testing

**Status:** complete

**Command:** `python -m unittest tests.test_acceptance_coding_guidelines_seeds` (28 tests, passed). Strict `python docs/docs-build.py clean` passed; full suite `python -m unittest discover -s tests` ran 302 tests, all passed.

| Scenario | Requirement and VC | Test class | Result |
| --- | --- | --- | --- |
| Nine seeds, each `# Name` plus one single-line paragraph, role named, `{role card path}` in a code span, extra placeholders only for Project Manager, Developer, Tester, Quality; no link, Needs markup, Syspilot path or restated rule | `SYSP_REQ_ACTOR_SEEDS` VC_1, VC_2 | SeedShapeTests, RenderedSeedTests | passed |
| Setup summary rules: placeholder substitution, one physical line, registry only for the Project Manager, guidelines path confirmed in Phase 1 before any summary, existing file unchanged, no decline, rejected never altered, unresolved path blocks the Actor gate, pre-existing Actors get no seed, Setup writes no `actor.yaml`/`context.md`, seed folder read not installed | `SYSP_REQ_SETUP_ACTORS` VC_2, VC_4, VC_10; `SYSP_REQ_SETUP_INSTALLATION` VC_6 | SetupProcedureTextTests | passed |
| Guidelines page: owner Quality, change only after User agreement, three rules, generic, in navigation, stated once | `SYSP_REQ_CODING_GUIDELINES` VC_1, VC_2 | GuidelinesPageTests | passed |
| Developer, Tester, Quality cards carry one generic sentence without a path; Example cards identical to sources | `SYSP_VC_DEVELOPER_3`, `SYSP_VC_TESTER_4`, `SYSP_VC_QUALITY_4` | RoleCardTests | passed |
| Built graph: both Doc Needs exist and include their requirements | the two requirements | BuiltGraphTests | passed |

**Mutation checks:** 23 mutants of shipped text (seed shape, placeholders, links, role sentences, guideline owner and rules, toctree entry, card sentences, Setup rules) were each killed; one initial survivor (Project Manager seed tail) led me to tighten the per-role seed assertion, and it is now killed. All files restored.

**Defects:** none found.

**Untested:** no live Setup or Jarvis run; checks are text-level on the shipped artifacts. The Jarvis summary round-trip rests on the Admin's assessment. `setup.md` step 2 reconciliation with `setup-actor-models` is pending on the later integration.
## Quality Review

**Status:** complete

**Current judgment:** proceed

### Applied Review Methods

| Method | Selected scope | Evidence | Findings | Limits |
|---|---|---|---|---|
| Strict build and full test suite | Whole repository at `93a3cd5` | `python docs/docs-build.py clean`: 0 warnings; `python -m unittest discover -s tests`: 302 tests OK. Re-run because the Developer's row records an earlier count with one failure | None | Browser rendering not exercised |
| MECE and Trace | `SYSP_REQ_CODING_GUIDELINES`, `SYSP_REQ_ACTOR_SEEDS`, `SYSP_REQ_SETUP_ACTORS`, same-document peers, both directions, depth 2 | `analyze_mece.py` and `analyze_trace.py`: no findings, no unresolved targets | None | Semantic content review only by reading |
| Scope of the README and `docs/index.rst` edit | Documentation row against the Contract | The drop of the general experimental label is recorded as a User request of 2026-11-28 in the Documentation row | None | Request is recorded by the Technical Writer, not independently confirmed |
| Independence | Coding guidelines row | I authored `docs/coding-guidelines.md` from the Contract's agreed wording; this review judges the Setup and seed realization, the role-card sentences and the evidence, not the wording of the rules | Noted | The User's validation covers the wording |
| Handover stamps | Log rows against `development..HEAD` | Architect, Admin, Quality, Developer and Technical Writer rows are at or before their commits. The Tester 07:52 row is carried by `93a3cd5` (07:51:26) | Tester row later than its commit; corrected to 07:51 at `fbca8b3`, which changes only that cell, the header and the log. The new Tester row 07:55 is at or before its commit (07:55:43) | The Admin 07:35 row follows the Architect's 07:36 row; the order is a note, not an issue |
| Live Setup and seed delivery | Observable Outcome | Not run: no Setup run or Jarvis creation tool is available to Quality; the Tester evidence is text-level | Limit recorded, not accepted as evidence | `setup.md` step 2 is reconciled with `setup-actor-models` on the later integration |
Verification is fully automated. Quality reviews the commands and results that the Developer and the Tester recorded, and executes a check itself only when a recorded result cannot support its judgment, recording the reason in the table above. A Markdown process artifact whose content has no automated check is verified by Quality's review, and the table above records that review and its limits.

Quality communicates its `proceed` judgment and supporting evidence directly to the Project Manager before the Project Manager presents the verified outcome for validation. Another actor's forwarded claim does not establish Quality's decision.

### Open Quality Issues

Keep this table synchronized with currently open issues. A missing automation is an open issue whose row names the task that closes it, the owner of that task, and the completion evidence. For each issue, Quality transfers current responsibility to the owner of the affected artifact. When Quality confirms the required outcome, update the affected artifact or evidence and remove the resolved row. At closure this table contains `None`.

| Artifact | Current issue | Required outcome |
|---|---|---|
| None | None | None |
## User Validation And Approval

**Recorded by:** Project Manager<br>
**Status:** not applicable

Quality's `proceed` judgment verifies that the change is ready for validation; it does not validate user value. For an included validation, the Project Manager presents the observable outcome after receiving Quality's direct judgment and evidence. The User communicates the validation decision directly to the Project Manager, who records the decision and evidence. Another actor's forwarded claim does not establish the User's decision. If the user requests changes, the Project Manager transfers responsibility to an included artifact owner that can produce the required outcome.

Current responsibility remains with the User from Quality's handoff until the validation decision is recorded. The Project Manager's presentation and recording duties support that User-owned artifact; they do not make the Project Manager the validation owner or an intermediate responsibility relay.

Set this artifact to `not applicable` only when the User explicitly delegates validation of the finished outcome and that delegation is recorded in its artifact row. Operation mode does not delegate validation. In unattended mode, keep it `pending` until the User returns.

**Decision and evidence:** On 2026-11-28 the User explicitly delegated validation of both Changes to the Project Manager and said their own review would follow later. No direct User validation occurred. Quality's `proceed` at `0ed5153` establishes review readiness; it does not demonstrate live Setup or delivery through Jarvis.

Live evidence received on 2026-11-28: Setup in `sypTest` used `v0.12.0-rc.1` (`782ac57`). The target Setup record reports nine new Actors with summaries matching their rendered seeds, the seeded guidelines in the documentation navigation, a warning-free build, and the acknowledged Project Manager handoff. The User confirmed in chat that the resulting Actor contexts looked correct. This is live evidence for delegated validation, not a separate User acceptance decision. The target had no existing guidelines or Actors, so their preservation was not exercised.

## Closure

**Status:** closed

- [x] Every included artifact or gate has terminal status and completion evidence.
- [x] Intent and outcome are `approved`.
- [x] Quality has recorded a `proceed` judgment.
- [x] Open Quality Issues contains `None`.
- [x] User validation is `accepted`, or its `not applicable` status and explicit User delegation are recorded in the artifact row.
- [x] The feature branch is squash-integrated into `development`, or the `Version control` row is `not applicable` with its recorded reason.
- [x] Current blocker is `none`.
- [x] The observable outcome is demonstrated.
- [x] The Project Manager ran the `syspilot.contract-statistics` skill after validation and the record exists in `.syspilot/stats/`.

**Final outcome:** Integrated with `setup-actor-models` at `1482046`. Delegated validation used the live seeded installation and the User's confirmation of correct Actor contexts. Existing guidelines, pre-existing Actors, and the manual creation path have inspection or automated evidence, not live coverage in this run. On 2026-11-28 the User said no second installation was needed, and Quality's consultation on the combined revision supported closure (strict build with zero warnings and 303 tests passed). Statistics: `.syspilot/stats/coding-guidelines-and-actor-seeds-stat.md`.
