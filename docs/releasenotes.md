# syspilot Release Notes

## v0.15.0 - New Skills and Modern Sphinx-Needs

*2026-12-31*

### Changes

15 Change Contracts adding authoring and governance skills, modernizing `tool-dev` for `sphinx-needs` 7+ and `uv`-only builds, and upgrading GitHub Actions to Node.js 24.

- **Need authoring skill:** `tool-dev` now ships `syspilot.need-authoring`, giving authors and reviewers concise MECE and type-specific rules for `story`, `req`, optional `design`, `ac`, `vc`, and `doc` Needs based on the active project ontology.
- **Role-scoped skill links on seeds:** The `tool-dev` `Quality` and `Tester` starter seeds now link directly to the skills each role uses.
- **Tighter atomicity and criterion placement rules:** `syspilot.need-authoring` now rejects independently failable obligations packed under one `shall` and requires new or changed `ac`/`vc` Needs to sit in the contiguous block immediately after their parent (`:validates:` / `:verifies:`).
- **Standalone naming conventions skill:** `tool-dev` now ships `syspilot.naming-conventions` (linked from `Architect` and `Quality` seeds), covering descriptive Need IDs, area prefixes, and positive examples by ontology type without duplicating rules inside `syspilot.need-authoring`.
- **Parallel Change integration guidance:** Both `tool-dev` and `generic` now ship `syspilot.parallel-change-integration` (linked from the `Project Manager` seed), guiding safe rebasing, reopened Goals, and fresh evidence when `development` moves during a Change.
- **Reconciling private Actor-Skills during Retro:** `syspilot.retro` now reconciles newly created or changed private Actor-Skills across same-role counterparts toward one shared copy under `<actors-folder>/skills/` when authorized, flagging pending promotions otherwise.
- **GitHub Actions upgraded to Node.js 24:** Both `.github/workflows/release.yml` and `.github/workflows/pages.yml` update their SHA-pinned actions to Node.js 24-compatible versions ahead of the Node.js 20 deprecation.
- **Silent handoff acknowledgements:** In all three copies of `syspilot.contract-handling.instructions.md`, receiving Actors proceed directly without sending a separate `ACK` message when the handoff check passes, cutting down extra chatter and wake-ups.
- **Root-cause analysis before bug fixes:** Both profiles now ship `syspilot.root-cause` (linked from `Project Manager`, `Architect`, and `Developer` seeds), adding a pre-`Implementation` `Root Cause` Goal, an open Why-chain ending with *"Why wasn't it noticed earlier?"*, a plain-chat review gate before coding, and a failing reproduction before each fix.
- **Cleaner skill frontmatter:** All shipped `SKILL.md` files remove internal repository `requirements:` IDs from YAML frontmatter, keeping installed skills clean and self-contained in downstream projects.
- **Modern `sphinx-needs` 7+ ontology schema and `uv`-only builds (`#71`, `#70`):** Both Syspilot's and `tool-dev`'s ontologies now use `fields` (with `status` enum constraint) and `links` instead of deprecated `extra_options`, `[[needs.statuses]]`, and `[[needs.extra_links]]`, and `docs/conf.py` drops `needs.deprecated` warning suppression. Installing the shipped modern ontology and creating its `needs_from_toml` binding requires `sphinx-needs >= 7.0.0` (`4.x`–`6.x` stops with upgrade guidance), while already-configured legacy projects remain untouched without forced migration. Both `get_need_links.py` copies and `check_contract_needs.py` accept both modern and legacy keys (emitting deprecation warnings to `stderr` only) and build exclusively via `uv run sphinx-build` with no bare `sphinx-build` fallback: when `uv` is missing, they exit with their own failure status (`get_need_links.py` exits `3`, `check_contract_needs.py` exits `2`) and report a clear missing-`uv` message on `stderr`; when `uv` fails, they exit with that same status (`3` / `2`) and report `uv`'s exit code and full `stderr`/`stdout` diagnostics on `stderr`.

### Limits

- Setup requires Jarvis Core 0.42.0 or newer and the separate Jarvis Flow extension.
- Installing the shipped modern `tool-dev` ontology and creating its `needs_from_toml` binding requires `sphinx-needs >= 7.0.0`; existing compatible legacy configurations are preserved without forced migration.

## v0.14.1 - Offline Documentation, Cleaner Contracts, and Simpler Need IDs

*2026-12-30*

### Changes

8 Change Contracts removing external fetches from built docs, tightening Contract rules, and simplifying Need IDs.

**Documentation**

- **Self-contained offline diagrams:** Built documentation replaces Mermaid with hand-written SVG diagrams, so viewing the site loads nothing from third parties and diagrams work without network access.

**How your team works**

- **Leaner Contract headers and release check:** All shipped and local Contract templates remove the redundant `Contract owner` line from Part 2, and `Intent & Release` asks only for `Intent`, `Oracle`, mode, and branch.
- **Real Goal results and direct checker handoffs:** Contract guidance now states that every Goal produces its own result (an artifact, a changed state, or a decision — checking belongs to its `Oracle` and `Checked by`), and that after `done` the Owner hands off directly to `Checked by`, even if that actor owns no Goal.
- **Clearer crew lock descriptions at Setup:** Setup templates require each crew resource description to name its worktree path, state that the Project Manager holds the lock for the full Contract, and note that crew members never acquire their own crew lock. Incomplete existing descriptions block reuse without editing or recreating a held resource.

**Specifications**

- **Simpler Need IDs:** Active specifications drop the redundant `SYSP_` prefix and rename `ROOT_SYSPILOT` to `ROOT`, making specs easier to adopt and rename in downstream projects. Historical records stay unchanged.

### Limits

- Setup requires Jarvis Core 0.42.0 or newer and the separate Jarvis Flow extension.

## v0.14.0 - Reviewed Updates, Clearer Product Boundaries, and Simpler Reviews

*2026-12-24*

### Changes

16 Change Contracts bringing reviewed updates, Design Review before implementation, and a Product Area specification layout.

**How your team works**

- **Design Review before implementation:** Before writing code or changing templates, the Developer checks for simpler alternatives in a short, one-round Design Review that the Architect decides on.
- **Round-3 look-back when reviews stall:** If findings are still open in review round 3, Quality pauses to step back with a fresh look at the real problem, root cause, and simpler options before handing work back.
- **Resolved findings stay visible:** Resolved findings remain in the Change Contract marked `resolved`, so review history is not lost when a feature branch is squash-merged.
- **Simpler Contract Intent:** Change Contract templates replace `User story:`, `Scope:`, and `Observable outcome:` with just `Intent:` and `Oracle:`, keeping what needs to change and how you verify it in one place.
- **Shorter handoff messages:** The contract-handling instructions in both profiles now show a one-line handoff example sent to the single next owner, keeping messages brief and avoiding unnecessary wake-ups.

**Updating an existing project**

- **A reviewed update path:** Both shipped profiles now include an Update Contract, so moving to a newer Syspilot release happens as a reviewed change with a visible diff before anything is touched. If an older setup is missing the update files, you can approve read-only copies from the target release to get started.
- **Clearer, safer update decisions:** Updates now start from your configured trusted repository, read baseline files from pinned commits, and focus the review on your profile's changes. Admin walks you through non-mechanical choices in chat before one approval gate, and changes to your own settings (such as minimum model scores) always wait for your decision. The optional needs-check skill also requires a clear reason for waivers.

**Clearer product specification and ontologies**

- **Product promises separated from Syspilot's own setup:** The specification now groups what Syspilot promises under Core, Tool Development, and Generic instead of mixing them with Syspilot's own working process. Flat projects remain valid, while larger ones can organize stories by product area.
- **Specification organized by Product Area:** The specification tree under `docs/syspilot/` now follows the `core`, `tool-dev`, and `generic` Product Areas directly, and the traceability view lists each area with its grouped stories.
- **Aligned specification rules:** Syspilot's own ontology and the Tool Development starting ontology now follow the same structure: stories belong to a product area, every documentation page must link to the requirements it explains, and an optional link connects related items.
- **New guides and Field Note:** Dedicated guides now cover **Flight Profiles** (comparing `tool-dev`, `generic`, and custom profiles) and **Actor-Skills** (role-scoped skills under `<jarvis-actors-folder>/skills/`), the portal puts User Guides first, and a new Field Note (*What Can We Drop?*) captures the first live Design Review and look-back results.

**Setup and everyday work**

- **Smoother first-time setup:** Setup now puts `Research` in its own `Lab` worktree, checks for deferred Jarvis tools before stopping on a missing actor-creation tool, and adds one optional note reminding the Project Manager that model choices can be refreshed after your first change.
- **Shorter install prompt:** The README and Getting Started guide now give a simpler prompt for setting up a new project.
- **Lower minimum score for subagents:** Both shipped Model Considerations templates lower the default minimum score for subagents from `35` to `30`, opening up more cost-effective model choices.

**Better checks and migrations**

- **Optional check for changed requirements:** The Tool Development profile now ships `syspilot.needs-check`, an optional read-only skill that checks whether changed specification items match the active Change Contract before merge.
- **Easier migrations in the Generic profile:** The migration map now allows explicitly declared empty target files (`#67`), a lightweight script checks committed handoffs and goal transitions (`#68`), and the Migration Contract adds a short evidence matrix to agree on comparisons before work starts (`#69`).

**Release and documentation publishing**

- **Releases publish only the GitHub Release:** Creating a release no longer deploys GitHub Pages in the same run, so a Pages issue can no longer leave a release half-finished.
- **Manual Pages publishing and pinned actions:** A separate manual workflow lets you build and deploy any release tag to GitHub Pages whenever you want, and every action in both workflows is pinned to an exact commit for safer runs.

### Limits

- Setup requires Jarvis Core 0.42.0 or newer and the separate Jarvis Flow extension.

## v0.13.0 - Flight Profiles and Goal-Driven Contracts

*2026-12-17*

### Changes

21 Change Contracts making Syspilot extensible — create your own Flight Profiles alongside the two provided by Syspilot.

**How your team works**

- **Choose a Flight Profile:** Pick the shipped `tool-dev` or `generic` profile — or a qualifying external profile — to install a project-owned mix of Contracts, methods, and skills.
- **One clear Goals table:** Contracts now use a single Goals table with owner, oracle, checker, and status alongside shared Intent, Definitions, and Records. Checking the release notes authorizes publication, while release start and any triggered validation-only run stay separate approvals.
- **Shorter, reusable Contracts:** Reusable Contracts keep their Definitions separate from the per-instance template to cut duplication; single-run Setup Contracts stay self-contained.
- **A default execution crew:** Setup creates `Crew1` as the default execution crew, keeps root Actors in the main checkout, and uses resource locks to coordinate shared work.
- **Shared release duties:** The dedicated Release Actor is retired; existing Actors share release preparation, documentation, verification, and publication.
- **Right-sized verification:** Actor and Contract guidance separates executable or structural tests from adversarial walkthroughs of Markdown processes, with one full-suite gate at Tester.
- **Process Change and focused release notes:** Process Change replaces Process Maintenance. Release inventories keep every included Change, while release notes cover only user-facing ones.
- **Changes push on closure:** After squash integration, closure pushes the integration branch when a remote is configured; a failed push blocks closure, and local-only projects note that no remote exists.

**Setup that stays out of your way**

- **Two-step Setup:** Bootstrap prepares the handoff to Admin, which finishes installation under the selected profile's Setup Contract.
- **Safer Setup handoffs:** Bootstrap saves pending project changes in a separate pre-Setup commit respecting `.gitignore`. Stage 2 commits one plan for you to check, verifies the baseline before integration and crew sync, and closes once the Project Manager acknowledges the handoff.
- **Consolidated Setup plan:** Setup asks once with a consolidated plan and sensible defaults, stopping only for conflicts or failures.
- **Respects existing branches and memory:** Setup discovers and records your project branches and leaves existing Actors' own memory to them.
- **Keeps your root license untouched:** Setup installs the pinned Core license and any notice under `.syspilot/`, preserving your project's own root license and notice.

**Skills, models, and migrations**

- **Shared Retrospectives:** Both shipped profiles include the Project Manager's Retro skill for capturing durable lessons and comparing notes across same-role peers.
- **Admin lesson exchange and compaction:** Root and crew Admins exchange lessons during a Retro, and after consolidation the Project Manager queues compaction for idle recipient sessions without claiming it finished.
- **Project-owned model choices:** Each shipped profile includes a Model Considerations Contract for choosing and reviewing Actor models.
- **Generic migration support:** The Generic profile adds an optional Migration Contract and dependency-order helper for planned, behavior-checked migrations.
- **Statistics across worktrees:** Contract statistics include active Git worktrees and historical sessions in the repository's Jarvis worktree namespace, while leaving out unrelated sibling repositories.
- **Filter statistics by crew:** Contract statistics can filter to the assigned or a named crew while keeping main-checkout sessions, or run unfiltered. Selection matches working directory, not Actor identity.

### Limits

- Setup requires Jarvis Core 0.42.0 or newer and the separate Jarvis Flow extension.
- Bootstrap handles fresh Setup, including in an existing project; older Syspilot installations need a separate update rather than an automatic upgrade.
- The redesigned Setup was checked with structural tests and walkthroughs, not a live end-to-end Setup or Actor-creation run.
- Publication is not atomic: Pages can deploy before GitHub Release creation fails, and local preflight alone does not prove hosted execution or publication.

## v0.12.0 - Tested Setup and complete release closure

### Summary

This minor release extends the tested Pristine Setup flow with project-owned coding guidelines, role-specific Actor starter contexts and reproducible model seeds, and makes release closure explicit and repeatable.

### Changes, in integration order

- **Tag-based Setup lookup** — Setup selects Syspilot releases from Git tags instead of GitHub Release objects, so the pinned source is available consistently for adoption and bootstrap.
- **Release closure steps** — Release closure now requires merging the release state from `main` back to `development`, pushing both branches with the post-release record, and notifying the Project Manager in that order.
- **Setup Actor models** — When the User adopts Model Considerations, Setup seeds the Admin and Technical Writer agent files with the agreed model and records what it changed.
- **Coding guidelines and Actor starter contexts** — Adopting projects receive a visible, maintainable guidelines document and one role-specific starter context per Actor; the setup-seed workflow preserves the project-owned role model.

### Known limitations

- The combined adopting Setup was exercised from the `v0.12.0-rc.1` candidate and retains the tested agent-file bootstrap.
- Publication is not atomic: Pages can be deployed before GitHub Release creation fails.

## v0.11.0 - Contract and ontology improvements

### Summary

This minor release improves Contract closure and release preparation, ontology examples and validation, and guidance for selecting actor models.

### Changes, in integration order

- **Release Contract archive** — Release Contracts live in `docs/releases/` and shipped Change Contracts are archived by version before preflight, keeping the active Change directory clear.
- **Version-free product text** — Current product documentation and specifications describe Syspilot without aging product-version labels; release artifacts retain version identifiers.
- **Closure integration check** — Change closure now checks that the feature branch was squash-integrated, preventing a closed Contract from leaving its work unintegrated.
- **Requirement cleanup** — Requirements and verification criteria are separated into concise, independently reviewable obligations.
- **Ontology example** — A project-owned example ontology provides a fuller starting point for adopters, alongside Syspilot's own ontology in the documentation.
- **Ontology link obligations** — Strict documentation builds enforce agreed minimum typed relationships, exposing missing or invalid links; semantic review remains necessary.
- **Impact-sourced artifact lists** — Architects use impact results to enumerate and disposition affected artifacts in Change Contracts, giving review a traceable starting point.
- **Contract statistics** — A skill records actor usage and active time from the local Copilot session store at Change and Release closure; Setup installs it for adopting projects.
- **Ontology reference cleanup** — Syspilot's ontology reference is maintained in version control instead of generated at build time, matching the example and adopter model.
- **Revalidation baseline** — Release revalidation compares workflow inputs and environment with the last successful tag run and treats a missing baseline as a fired trigger.
- **Model considerations** — A dated guide explains model recommendations and their refresh; Setup offers optional adoption and a Technical Writer follow-up.

### Known limitations

- Publication is not atomic: documentation can be deployed before GitHub Release creation fails.
- Local preflight alone does not prove execution on the hosted workflow platform or publication.

## v0.10.0 - Contract-driven source release

### Summary

Minor release that moves Syspilot to the v2 model: Jarvis actors, outcome-oriented Contract Documents, ownership by artifact and current responsibility instead of a prescribed actor sequence. Syspilot is delivered as source on `main`, its version tag, rendered documentation and a GitHub Release, not as an installer package.

### ✨ What's new, in integration order

- **v2 foundation** — Jarvis actors and Contract Documents replace the dedicated Change Manager and fixed actor sequence
- **Documentation foundation** — the Technical Writer owns user-facing documentation, built on the established product model
- **Direct validation provenance** — the Project Manager receives Quality's verification and the User's validation decision directly from their sources
- **Pristine Setup** — release-bound process, Contract and product interfaces for setting up Syspilot v2 in a new customer project; the User reported successful Setup runs, while deferred practical scenarios remain undemonstrated and text, scaffold and fixture checks are not runtime proof
- **Contract handling** — one short always-on instruction makes responsibility handoffs reliable across Contract types; the Change Process template starts a Change with only what it needs
- **v2 skills** — Impact Python and Ontology have v2 requirements, Impact traversal works with any project ontology, and three v1-only skills are removed
- **Setup ontology review** — the first Project Manager session after Setup reviews the chosen ontology with the User
- **Private actor memory** — Architect and Technical Writer context files are no longer tracked in the public repository
- **Pre-initial release review** — the whole v2 release surface was reviewed file by file for currency and public/private fit
- **MECE and Trace** — two ontology-driven skills that Quality applies in every review
- **Version control ownership** — branch creation and integration are a named, owned artifact of every Change Contract
- **Contract gates and modes** — each Contract states its operation mode and tailoring options where the choice is made
- **Actor naming** — actors lose the "Syspilot" prefix; `docs/Syspilot Processes/` becomes `docs/Syspilot Contracts/`
- **Handoff and consultation model** — HANDOFF, ACK, CONSULT and CONSULTRESPOND over the two generic Jarvis primitives
- **Sphinx-Needs graph alignment** — Impact and Trace use the project's configured Sphinx-Needs links, with no Syspilot-only link schema
- **Jarvis-VSE adoption feedback** — projects with their own ontology, roles and Contract conventions can adopt Syspilot without rework
- **Shorter handover text** — shorter Handover-log notes and HANDOFF messages
- **Setup examples** — generic example actors and Contracts that a project copies at Setup and then owns
- **Setup feedback** — Setup starts in an ordinary Copilot session, obtains an Admin actor through Jarvis when needed, and reports completion only after the installation is usable
- **Release preflight** — four local checks, a conditional validation-only workflow run, one version source, and a bounded release-record rule replace the mandatory remote run

### ⚠️ Known limitations

- Publication is not atomic: the documentation can be deployed before the GitHub Release is created, and a failure in between needs the User's decision.
- Local preflight does not prove execution on the Linux workflow platform; the first run of the current workflow definition is the tag run, or a validation-only run when a revalidation trigger fires.

## v0.9.1 - 2026-08-01

### Summary

Patch release: dark-mode fix for sphinx-needs panels, PM branch-retention policy update, and two field notes (North Star workflow-less actors, Contract Document pattern generalization).

### 🔧 Fixes

- **Dark mode panels** (#36) — sphinx-needs panel styling now readable in dark VS Code themes

### 📝 Docs & Process

- **PM branch retention override** — project tailoring updated to delete merged feature branches from origin after release (retroactive cleanup of 19 stale remote branches performed 2026-08-01)
- **North Star field note** — captures the workflow-less actor architecture direction (`docs/experiences/north-star-workflow-less-actors.md`)
- **Contract Document pattern** — generalizes the Change Document concept; field note updated

## v0.9.0 - 2026-07-31

### Summary

Minor release delivering two new capabilities: Ontology Phase 2 enriches the single-master `.syspilot/ontology.toml` with actor catalogue, typed link relationships, lifecycle state machine, TEST-type split, and a build-time ontology reference page; the Change Launcher skill automates the four mechanical PM steps at the start of every change initiative (branch creation, CD template copy, header pre-fill, initial commit).

### 🏗️ Ontology Phase 2 (`ontology-phase2`, #54)

- **Actor catalogue** — `[syspilot.actors]` maps each Need type to its owning actor; framed for agent-readable routing, not only human reference
- **Typed link relationships** — `[syspilot.type_links]` defines explicit bottom-up relationships (provides / refines / implements / validates / verifies / defines); `[[needs.extra_links]]` adds typed link fields additively with `:links:` kept as a generic fallback — no breaking change, no forced migration
- **TEST type split** — single `TEST_` type split into `uat` (UAT\_), `test` (TEST\_), `unit_test` (UNIT\_); `TEST_` kept as a deprecated alias for organic migration
- **Lifecycle state machine** — `[syspilot.status_transitions]` captures allowed state transitions, owned by System Designer
- **Ontology reference page** — generated at sphinx build time by a `conf.py` hook: type catalogue table + Mermaid type-relationship diagram + Mermaid lifecycle diagram, always in sync with the master; generated file gitignored
- New US: `SYSP_US_ONTOLOGY_ACTOR_CATALOG`, `SYSP_US_ONTOLOGY_TYPE_LINKS`, `SYSP_US_ONTOLOGY_LIFECYCLE`, `SYSP_US_ONTOLOGY_REF_PAGE`, `SYSP_US_ONTOLOGY_TYPE_SPLIT`

### 🚀 Change Launcher Skill (`chg-launcher`, #61)

- **`syspilot.change-launcher` skill** — Python script (`launch_change.py`) + `SKILL.md` under `syspilot/skills/syspilot.change-launcher/`, installed by the Setup Agent
- Automates the four deterministic PM steps: create feature branch from `development`, copy CD template, pre-fill five header fields (Status, Branch, Created, Author, Operation Mode), make initial commit
- Preconditions validated with clear exit codes: branch-already-exists → warn + continue (not a failure); CD already exists or template missing → exit 1
- PM can immediately focus on the Summary section — the only part requiring human judgment
- New spec chain: `SYSP_US_CHG_LAUNCHER` → `SYSP_REQ_CHG_LAUNCHER` → `SYSP_SPEC_CHG_LAUNCHER`; UAT chain with 5 scenarios covering all 9 ACs

## v0.8.2 - 2026-07-23

### Summary

Minimal patch adding `enthali.jarvis-syspilot` to the Setup Bootloader `tools:` frontmatter. Enables Jarvis-syspilot integration tools (automated update notifications, skip/delay) for the Setup Bootloader session. No spec changes, no API changes, no breaking changes.

### 🔧 Infrastructure

- **Setup Bootloader tools group** — Added `enthali.jarvis-syspilot` to the `tools:` list in `syspilot/agents/syspilot.setup.agent.md`. Infrastructure change, QM-cleared, no tracked issue.

## v0.8.1 - 2026-07-22

### Summary

Patch release delivering Jarvis API compatibility (tool renames, actor scaffolding), the ontology infrastructure foundation (Phase 0 ADR + Phase 1 flat single-master), strict release-notes ownership separation, and several traceability and spec hygiene fixes. No breaking changes; no agent contract changes.

### 🔧 Fixes & Compatibility

- **Jarvis API sync** (`jarvis-api-update`, #58)
  - Renamed `jarvis_sendToSession` → `jarvis_sendMessage` and `jarvis_readMessage` → `jarvis_receiveMessage` across all specs, skills, and docs
  - Setup Bootloader `tools:` frontmatter switched to compact group-based notation (`enthali.jarvis-core`, `enthali.jarvis-syspilot`)
  - Installer Step 9 now calls `jarvis_createActor` with three-way idempotency check instead of manual session.yaml file scaffolding; legacy `.jarvis/sessions/` detection with user warning

### 🏗️ Ontology Infrastructure

- **Ontology-Agnostic Architecture ADR** (`ontology-architecture-decision`, #49)
  - Phase 0 architecture decision: syspilot separates Ontology / Capabilities / Actors / Process as four clean concerns
  - `syspilot.toml` established as single source of truth for ontology selection; `conf.py` is an adapter/consumer, not an authority
  - New spec elements: `SYSP_US_ONTOLOGY_ARCH`, `SYSP_US_ONTOLOGY_TEMPLATES` and full L1/L2 chain anchoring `.syspilot/` directory structure and `ontology.toml` schema
  - Pure architecture documentation; no agent or code changes

- **Ontology Phase 1 — flat single-master** (`ontology-phase1`, #53)
  - `.syspilot/ontology.toml` established as the single canonical master read directly by sphinx-needs (no generated projection file, no intermediate step)
  - `syspilot.ontology` skill added for System Designer: schema documentation, consumer convention (sphinx-needs reads `[needs]` table, ignores `[syspilot.*]` siblings), and governance guardrail (guarded artifact, additive/breaking change classification, migration-CR requirement)
  - Generator and projection step removed as over-engineering: the failure mode they guarded (two-file drift) is eliminated by construction
  - `sphinx-build -W` now validates the master directly every CR — earlier and stronger gate than release-time

### 📐 Spec & Process

- **Spec-Root-Cause Principle** (`spec-root-cause-principle`, `val-spec-root-cause-principle`, #46)
  - Formalizes: code-level defects are spec-layer gaps first — agents must trace upward before classifying as implementation slip
  - QM gains a verification duty: trace defect to spec layer before classification
  - Dev Engineer gains an escalation guardrail: reject patches that diverge from an approved spec; escalate for spec correction instead
  - Verified by Verify Engineer; traceability chain complete end-to-end

- **Release Notes ownership separation** (`releasenotes-ownership`, #50)
  - Documentation Engineer no longer writes to `docs/releasenotes.md` during a change pipeline
  - Release Engineer is now the sole writer; eliminates the mid-change speculative version-number problem
  - `SYSP_SPEC_DOC_RELEASENOTES` ownership made unambiguous

### 🧹 Hygiene

- **Workflow-REQ traceability links** (`hygiene-workflow-req-links`, #41)
  - All per-agent `SYSP_REQ_*_WORKFLOW` requirements now carry `:links:` to `SYSP_REQ_AGENT_ARCH_WORKFLOW`
  - Closes gap discovered during `generic-agent-workflow-pattern` CR; consistent with frontmatter REQs fixed earlier

- **Orchestration-Jarvis skill simplified** (`simplify-orchestration-jarvis-skill`, #47)
  - Removed runtime RESPOND mode-detection logic from `syspilot.orchestration-jarvis` SKILL.md (variant determines mode statically at install time)
  - Removed `agents:`/`runSubagent` exception section (belongs in Setup Bootloader's own spec, not a shared skill)
  - Traceability header prose moved to YAML frontmatter; skill body now contains only SEND/RECEIVE/RESPOND definitions and tool-call syntax

## v0.8.0 - 2026-07-03

### Summary

Major release delivering the session-first async orchestration architecture, retiring the per-agent `tools:` frontmatter model in favor of inheritance from the user's default VS Code agent, introducing the Release Agent Tailoring Workflow (with reversion to semver), and closing several critical Installer defects (frontmatter sync, orchestration variant selection, skill mutex, Jarvis session scaffolding) ahead of a partner demo. Also includes branching/naming and duties-translation hygiene fixes.

> **Upgrade note (remove-tools-frontmatter):** `tools:` frontmatter is no longer prescribed for any agent except the Setup Bootloader. Agents now inherit whatever tools are enabled on the user's default VS Code agent — ensure `enthali.jarvis-core` is enabled there for orchestration to work.

> **Upgrade note (installer-frontmatter-sync / installer-orchestration-select):** Re-run `@syspilot.setup` after upgrading to pick up the corrected Installer workflow (verbatim frontmatter sync, orchestration variant selection, skill mutex, and session scaffolding for the async variant).

### 🏗️ Architecture

- **Session-First Async Orchestration** (`session-first-orchestration`)
  - Flips syspilot's orchestration default from synchronous `runSubagent` to asynchronous Jarvis-session messaging; every orchestrating agent runs as its own persistent Jarvis session with its own `context.md`
  - Three-verb group contract (SEND/RECEIVE/RESPOND, peer-to-peer, role-agnostic); INVOKE dropped — synchronous dispatch is just SEND under the sync variant
  - New `syspilot.orchestration-subagent` skill (sync variant, `runSubagent`-only) completes the exchangeable orchestration-skill group alongside `syspilot.orchestration-jarvis`
  - Bootstrap (Setup → Installer) is explicitly outside the orchestration contract — a plain in-process `runSubagent` call
  - Every agent file gains `name:`/`agent:` session-identity frontmatter and `user-invocable: true` (Setup/Installer excluded)
  - Design completed end-to-end in this CR; carried through Implementation/UAT by the follow-up `installer-orchestration-select` CR

- **Generic Agent Workflow Pattern** (`generic-agent-workflow-pattern`)
  - New architecture pattern: every customizable agent's Workflow begins with a
    Preflight block directing it to read `syspilot.<name>.tailoring.md`
  - Three states: missing → agent RESPONDs to PM (or PM runs Tailoring Workflow);
    empty → proceed generic; present → use project-specific overrides
  - `SYSP_SPEC_AGENT_ARCH_WORKFLOW` updated with Tailoring File property and
    canonical Implementation Template (preflight sentence form)
  - PM agent gains a dedicated **Tailoring Workflow** (detect → interview → author
    → resume) triggered when any agent reports a missing tailoring file
  - Product/instance boundary enforced: Setup ships `*.agent.md`, never
    `*.tailoring.md`; existing tailoring files survive updates unchanged

- **PM Agent Genericised** (`generic-agent-workflow-pattern`)
  - `syspilot.pm.agent.md` Duties and Workflow rewritten to contain zero
    project-specific nouns
  - Duties: branch creation and merge reference `syspilot.branching` skill;
    post-release distribution is a generic duty resolved by tailoring
  - Workflow: single Main lifecycle (17 steps, 3 phases: Initiate/Review/Release)
    replaces the previous 3-workflow structure (Main + QM Review + Release);
    Tailoring Workflow added as a separate flow
  - `syspilot.pm.tailoring.md` added as the syspilot dogfooding instance:
    `experimental` branch base, `docs/changes/` path, GitHub Issues backlog,
    Setup Agent post-release

- **Release Agent Tailoring + Semver Reversion** (`release-agent-tailoring-semver`)
  - Release Engineer gains the same Preflight/Tailoring Workflow pattern already used by PM — versioning scheme (and other release conventions) become per-project tailoring decisions instead of a product-wide prescription
  - Root cause fixed: CalVer had silently applied to a customer project requiring semver for package packaging (GH #44)
  - syspilot's own instance tailored back to semver; version now read from the latest `docs/changes/<version>/` archive folder (not syspilot's own framework version marker) — a category-error correction
  - New generic **Skill Tailoring** capability (`tailoring.md` sibling file, no RESPOND-escalation, safe default) applied to the branching skill
  - Feature-branch retention default flipped to **retain** (was delete); deletion is now an explicit tailoring opt-in
  - `SYSP_SPEC_SKILL_BRANCHING_STRATEGY`'s "Workflow Sequence" section removed (agent-attributed sequencing is Agent-file territory, not Skill territory)

- **Product Owns Tool Lists → Retired in Favor of Inheritance** (`product-owns-tool-lists`, `remove-tools-frontmatter`, `agent-spec-base-toolset-links`)
  - `product-owns-tool-lists` first moved `tools:` ownership from per-installation customization to a product-prescribed base toolset (`SYSP_SPEC_AGENT_BASE_TOOLSET`) shared by all agent frontmatter specs, with `agent-spec-base-toolset-links` adding the missing `:links:` traceability from all 13 frontmatter specs to it
  - `remove-tools-frontmatter` then retired that model entirely: the VS Code custom-agent tool picker proved unstable (enumerated tool lists silently rewritten/dropped independent of any syspilot action) — agents now inherit whatever tools are enabled on the user's default VS Code agent
  - Setup Bootloader remains the sole exception, keeping an explicit `tools:` list (including `agent/runSubagent`) since its bootstrap call is structural, not a customization surface
  - `SYSP_SPEC_AGENT_BASE_TOOLSET` removed; no dangling `:links:` remain

### 🔧 Fixes & Improvements

- **Installer Frontmatter Sync** (`installer-frontmatter-sync`)
  - Critical pre-demo fix: `syspilot.installer.agent.md` Step 4 still described the old `tools:`-preservation logic, already superseded by `remove-tools-frontmatter`'s corrected spec — the live Installer contradicted its own already-fixed design
  - Step 4 now matches `SYSP_SPEC_INSTALLER_WORKFLOW`: every file written verbatim from upstream, no local field preserved
  - QM Round 1 also caught a stale "Local Customization Preservation" Duties bullet directly contradicting the corrected Step 4 in the same file — removed (Round 2: clean)

- **Installer Orchestration Variant Selection** (`installer-orchestration-select`)
  - Implements three specs designed but never carried through implementation by `session-first-orchestration` (GH #35): orchestration variant inference/selection from `.jarvis/` presence, generic Skill mutual-exclusion enforcement for any `group:`-declaring Skill, and Jarvis session scaffold creation for every eligible agent
  - Fixes GH #48 (both orchestration Skills were being installed on every fresh install instead of exactly one) and GH #22 (no session scaffolds were ever created)
  - `SYSP_SPEC_INSTALLER_DUTIES`'s "Skill Conflict Prevention" wording corrected: replace (not reject) the existing Skill of the same group

- **Installer Scoped Cleanup** (`installer-scoped-cleanup`)
  - Orphan-cleanup previously removed every file in `.github/agents/`, `.github/prompts/`, `.github/skills/` with no upstream source — silently deleting customer-owned and instance-only files (e.g. `*.tailoring.md`) on every update
  - Orphan eligibility now requires the `syspilot.` filename prefix **and** not ending in `.tailoring.md` — customer files and tailoring files are preserved across updates

- **Branching Naming Fix** (`branching-naming-fix`)
  - `SYSP_REQ_SKILL_BRANCHING_NAMING` and `syspilot.branching`'s `SKILL.md` corrected: the stale `update/v{version}` pattern attributed to `@syspilot.setup` is removed — the Installer commits directly on the checked-out branch, no dedicated branch is created
  - Trace Engineer's consistency-check duty extended (new Duty #6) to re-verify content against a modified element's *existing* links, not only newly-touched elements — closes the gap class that let this contradiction slip through undetected

- **German Duties Translation** (`german-duties-fix`)
  - Nine user story files' "Duties" sections translated from German to English, restoring language consistency (GH #37)
  - QM Round 1: zero semantic drift, all traceability links intact, sphinx-build clean
  - Several pre-existing structural gaps in the specification hierarchy (role ownership ambiguities, missing L0↔L1 uplinks) surfaced during review and recorded for future follow-up CRs — not fixed in this cycle

### 📋 Specs

- New user story `SYSP_US_CUSTOM_AGENT_WORKFLOWS` + AC-6 on `SYSP_US_AGENT_ARCH`
- New requirement `SYSP_REQ_AGENT_WORKFLOW_BINDING` (tailoring file contract, 5 ACs)
- `SYSP_REQ_PM_DUTIES` and `SYSP_REQ_PM_WORKFLOW` genericised; backlog ownership AC added
- New `SYSP_REQ_SKILL_ARCH_TAILORING` and `SYSP_REQ_SKILL_BRANCHING_RETENTION` (default: retain)
- UAT chains: `SYSP_US_UAT_GENERIC_AGENT_WORKFLOW` (6 scenarios), `SYSP_US_UAT_PM_GENERIC_WORKFLOW` (8 scenarios), `SYSP_US_UAT_RELEASE_TAILORING_SEMVER` (7 scenarios), `SYSP_US_UAT_REMOVE_TOOLS_FRONTMATTER` (5 scenarios), `SYSP_US_UAT_INSTALLER_ORCHESTRATION_SELECT` (3 scenarios), `SYSP_US_UAT_INSTALLER_SCOPED_CLEANUP` (3 scenarios), `SYSP_US_UAT_INSTALLER_FRONTMATTER_SYNC` (1 scenario), `SYSP_US_UAT_BRANCHING_NAMING_FIX` (4 scenarios)

## v0.7.0 - 2026-06-19

### Summary

Patch release fixing agent frontmatter tool-token misuse that blocked the Setup Bootloader → Installer handoff at runtime. Switches syspilot versioning from semver to CalVer (`vYYYY.MM.DD`). Adds QM findings durability: findings and PM decisions are now recorded directly in the Change Document for post-release audit. Includes an unfinished draft CR for platform-independent build scripts (carried forward, not implemented this cycle).

> **Upgrade note (agent-tool-token-fix):** Customers who installed syspilot under v0.6.0 may have the broken `agent` bare token in their `.github/agents/` files. Re-run `@syspilot.setup` after upgrading, or manually replace `agent` → `agent/runSubagent` in any installed agent files that use subagent invocation (setup, design, verify, cm, pm, qm).

### 🔧 Fixes & Improvements

- **Agent Tool Token Fix** (`agent-tool-token-fix`)
  - Six agent files whose role includes subagent invocation carried the bare `agent` token instead of the specific `agent/runSubagent` token in their `tools:` frontmatter
  - VS Code Copilot's tool-loader does not recognise the bare `agent` token as enabling subagent invocation — `runSubagent()` was silently unavailable at runtime, blocking the Setup Bootloader → Installer handoff discovered post-v0.6.0
  - All six agents (`cm`, `design`, `pm`, `qm`, `setup`, `verify`) corrected to `agent/runSubagent`; seven agents without subagent invocation are untouched (AC2)
  - Meta-spec `SYSP_SPEC_AGENT_ARCH_FRONTMATTER` updated to explicitly reject the bare `agent` token
  - Two pre-existing SPEC/agent drift cases fixed: `SYSP_SPEC_VERIFY_FRONTMATTER` and `SYSP_SPEC_DESIGN_FRONTMATTER` now list `agent/runSubagent`
  - sphinx-build -W: clean

### 📋 Process & Tooling

- **CalVer Release Versioning** (`calver-release-versioning`)
  - syspilot switches from semver (`0.x.y`) to date-based versioning (CalVer, `vYYYY.MM.DD`) starting this release
  - Eliminates the recurring subjective scope judgment (patch/minor/major) at release time — the version is simply the release date
  - `SYSP_SPEC_RELEASE_WORKFLOW` Step 2 rewritten with CalVer format and same-day collision handling (`vYYYY.MM.DD.1`, `.2`, …)
  - Release Agent mode instructions updated in parallel
  - Naming conventions doc updated: SEMVER example comment corrected to "CalVer"
  - Historic semver labels in older release notes entries retained as acceptable historic stranding

- **QM Findings in Change Document** (`qm-findings-in-cd`)
  - QM findings previously existed only in ephemeral Jarvis messages — once consumed, lost permanently
  - `## QM Findings` section added to `syspilot/templates/change-document.md` with structured `### Round N` sub-sections for findings and PM decisions
  - QM spec (duties + workflow) now requires writing findings into the CD section; PM spec requires recording fix/defer/accept-as-is decisions with rationale
  - Multiple review rounds are supported by appending sub-sections; existing CDs without the section are unaffected
  - Both the product template and the installed `.github/templates/` template updated immediately; this CR itself demonstrates the format in its own `## QM Findings` section
  - QM Round 1 found three findings; Round 2 verified all clean; Closes GitHub issue #27

### 📝 Draft / Carried Forward

- **Platform-Independent Build Scripts** (`platform-independent-build`) — *status: draft, not implemented this cycle*
  - CR proposes replacing the `docs/build.sh` + `docs/build.ps1` pair with a single cross-platform `docs/docs-build.py` script
  - Not implemented in this release cycle; CR archived for reference

## v0.6.0 - 2026-06-04

### Summary
Minor release completing the orchestration skill architecture and aligning all agents to the new four-verb vocabulary (INVOKE/SEND/RECEIVE/RESPOND). Introduces the `syspilot.orchestration-jarvis` skill variant, rewrites the Installer spec for customer-path correctness with positive scope definition, adds templates directory management, and establishes structural operation mode signalling in Change Documents. Includes a Field Notes documentation section, skill frontmatter conformance, and a requirements status sweep.

### 🏗️ Architecture

- **Orchestration Skill Split** (`orchestration-skill-split`)
  - Monolithic `syspilot.orchestration` skill split into an orchestration skill group
  - New Group Contract Spec (`SYSP_SPEC_SKILL_ORCHESTRATION_CONTRACT`) declares four-verb vocabulary: `INVOKE`, `SEND`, `RECEIVE`, `RESPOND` — tool-agnostic and topology-agnostic
  - New `syspilot.orchestration-jarvis` skill variant implements INVOKE → `runSubagent()`, SEND/RECEIVE → Jarvis messaging tools, RESPOND → mode-detected delivery
  - Old standalone `syspilot.orchestration` skill removed; all active references updated

- **Orchestration Agent Adoption** (`orchestration-agent-adoption`)
  - All syspilot agent files migrated from deprecated `DELEGATE` verb to `SEND`
  - Agents performing cross-session communication now declare `skills: [syspilot.orchestration-jarvis]` in frontmatter
  - No semantic change to agent behaviour — only vocabulary alignment

- **Installer Spec Rewrite** (`installer-spec-rewrite`)
  - Complete rewrite of `SYSP_SPEC_INSTALLER_SCOPE`, `SYSP_SPEC_INSTALLER_DUTIES`, and `SYSP_SPEC_INSTALLER_WORKFLOW` for customer-path correctness
  - Scope table now includes `templates/` → `.github/templates/` as an explicit install target
  - Three new Installer duties: **Idempotent Sync**, **Orphan Cleanup**, and **Observable Summary**
  - Installer workflow gains an Orphan Cleanup step (removes target files with no source counterpart) and a per-directory Summary table output

- **PM/CM Branch and Change Document Ownership** (`pm-owns-branch-and-change-setup`)
  - PM creates feature branch from `development` and initialises Change Document via verbatim copy of `.github/templates/change-document.md`
  - PM fills header and Summary sections only; CM fills engineering sections in-place on the existing skeleton — CM never invents document structure
  - Integration to `development` is a PM-role responsibility; CM signals readiness but never merges
  - Feature branches retained after merge; Release Agent performs cleanup at release time
  - Templates reside at `.github/templates/` — present in every installed instance

### 🔧 Fixes & Improvements

- **Orchestration Skill Fix** (`orchestration-skill-fix`)
  - Three post-merge defects corrected in `syspilot.orchestration-jarvis` SKILL.md
  - `description` frontmatter rewritten to Copilot discovery format with USE FOR / DO NOT USE FOR boundaries
  - RESPOND logic corrected: no longer incorrectly calls `jarvis_readMessage()` inside RESPOND; uses invocation mode already determined at RECEIVE time
  - Role-specific communication pattern sections removed from skill body (violated the no-agent-names AC-4 rule)

- **Operation Mode Signalling** (`operation-mode-signalling`)
  - Structural `Operation Mode:` header field added to the Change Document template
  - Allowed values: `autonomous` | `user-guided`
  - CM reads `Operation Mode` from the CD header as authoritative; mismatch with dispatch message triggers a stop-and-ask rather than silent resolution
  - Applies to all Change Documents created from this release forward; existing archived CDs not migrated

- **Setup Agent Installs Templates** (`setup-agent-installs-templates`)
  - Installer now copies `syspilot/templates/` → `.github/templates/` on every run
  - Idempotent: re-running with unchanged source yields identical end-state
  - Orphan Cleanup removes `.github/templates/` files that have no corresponding source
  - Run summary includes a `templates/` row with Installed/Updated/Removed counts

- **Skill Frontmatter Migration** (`skill-frontmatter-migration`)
  - `syspilot.orchestration-jarvis` and `syspilot.impact-python` skills gain `group:` frontmatter fields (`orchestration` and `impact` respectively)
  - `syspilot.ask-questions` and `syspilot.branching` confirmed conformant as standalone skills (no `group` field needed)
  - `SYSP_REQ_SKILL_ORCHESTRATION_INVOKE` expanded to cover three-verb model; new REQs `SYSP_REQ_SKILL_ORCHESTRATION_GROUP` and `SYSP_REQ_SKILL_IMPACT_GROUP` created

- **Installer Scope Positive Definition** (`installer-scope-positive-definition`)
  - Installer's installation scope defined explicitly: only `agents/`, `prompts/`, `skills/`, `templates/` from `syspilot/` are copied to customer projects
  - `docs/syspilot/` and change documents are never copied
  - Minimal `docs/index.rst` created for target projects that have none; existing docs structures never overwritten

- **Requirements Status Sweep** (`req-status-sweep`)
  - All REQs in `req_setup_engineer.rst` that have approved child SPECs elevated from `draft` to `approved`
  - Resolves hierarchy violation surfaced by QM: a draft REQ cannot authorise an approved child SPEC
  - No semantic changes — pure status hygiene

- **Agent Vocabulary Migration** (`agent-vocabulary-migration`)
  - Phase 3 of the Skill Architecture rollout: agents use finalised verb vocabulary (INVOKE, DELEGATE, REPLY) instead of concrete tool references
  - Manager agents (PM, CM, QM) use INVOKE for engineer subagent calls; engineer agents add REPLY as terminal workflow step
  - No agent document prescribes a specific runtime tool in workflow steps — tool mapping delegated to the installed orchestration skill

- **Agent Duties English Translation** (`agent-duties-english-translation`)
  - German duty names introduced during v0.5.4 conformance sweep translated to English across all agent files and spec files
  - Restores English-only convention compliance

- **Toctree Housekeeping** (`toctree-housekeeping`)
  - `docs/experiences/case-study-self-optimizing-agents` added to the main toctree in `docs/index.rst`
  - Resolves persistent `sphinx-build -W` warning that blocked release validation

### 📚 Documentation

- **Field Notes** (`field-notes`)
  - New Field Notes section added to the documentation site
  - `docs/experiences/index.md` — landing page for practical experiences
  - `docs/experiences/auto-agent-messaging.md` — running messages between agent sessions using Jarvis
  - `docs/experiences/self-learning-agents.md` — adding an Analyst agent to diagnose quality degradation
  - `docs/experiences/case-study-self-optimizing-agents.md` — extended case study on self-optimising agent patterns

### 📋 Change Requests

| Change Document | Scope |
|----------------|-------|
| `orchestration-skill-split` | Four-verb orchestration skill group; jarvis variant |
| `uat-orchestration-skill-split` | UAT validation for orchestration-skill-split |
| `orchestration-skill-fix` | Three post-merge defect fixes in jarvis skill |
| `orchestration-agent-adoption` | Migrate agents from DELEGATE to SEND; add skills: frontmatter |
| `installer-spec-rewrite` | Installer spec/agent rewrite with orphan cleanup + summary |
| `installer-scope-positive-definition` | Positive scope definition; minimal docs/index.rst creation |
| `setup-agent-installs-templates` | Installer manages templates/ directory |
| `operation-mode-signalling` | Operation Mode structural field in Change Document |
| `pm-owns-branch-and-change-setup` | PM/CM branch and CD ownership boundary |
| `skill-frontmatter-migration` | Group fields for orchestration and impact skills |
| `req-status-sweep` | Draft→approved status sweep for req_setup_engineer.rst |
| `agent-vocabulary-migration` | Phase 3 verb vocabulary alignment (INVOKE/DELEGATE/REPLY) |
| `agent-duties-english-translation` | German duty names translated to English |
| `toctree-housekeeping` | Register case-study in main toctree |
| `field-notes` | Field Notes documentation section |

---

## v0.5.5 - 2026-05-13

### Summary
Patch release fixing the CI version-validation workflow. The GitHub Actions `release.yml` was still reading from the removed `version.json` file; it now reads the `version:` field directly from the Setup Agent frontmatter, restoring CI validation for all future release tags. Also includes a process improvement establishing the 3-class Artefakt-Removal Rule in the CM Workflow and Change Document Template.

### 🔧 Fixes & Improvements

- **CI Version Source Fix** (`ci-version-source-fix`)
  - GitHub Actions `release.yml` updated to read version from `syspilot/agents/syspilot.setup.agent.md` frontmatter instead of the removed `syspilot/version.json`
  - CI now correctly validates that a pushed release tag matches the Setup Agent `version:` field
  - All remaining `version.json` references removed from CI workflows and scripts
  - All documentation references to `version.json` removed from `docs/architecture.md`, `docs/methodology.md`, and `docs/workflows.md`

### 📋 Change Requests

| Change Document | Scope |
|----------------|-------|
| `ci-version-source-fix` | CI workflow reads version from Setup Agent frontmatter |

---

## v0.5.4 - 2026-05-13

### Summary
Minor release completing the Duties/Workflow conformance sweep across all agents, establishing Skill Architecture as a first-class architectural component, and introducing Bootloader Schema v2 (`files[]` array + Soul/Guardrail alignment). Includes housekeeping cleanup of deferred skill-architecture findings and PM Duties completeness extensions.

### 🏗️ Architecture

- **Skill Architecture Foundation** (`skill-architecture-foundation`)
  - Skill Architecture anchored alongside Agent Architecture in the spec hierarchy
  - New `SYSP_US_SKILL_ARCH` User Story and `SYSP_REQ_SKILL_DEFINITIONS` Requirement created
  - `docs/syspilot/conventions.md` documents Agent and Skill conventions including DEFINITIONS Dictionary pattern and Mutual Exclusion per group

- **Agent Architecture: Duties/Workflow Definition** (`agent-arch-duties-workflow-definition`)
  - `SYSP_REQ_AGENT_ARCH_DUTIES` and `SYSP_REQ_AGENT_ARCH_WORKFLOW` now establish a clear conceptual separation: Duties = outcome guarantees (WHAT), Workflow = ordered execution steps (HOW)
  - Removes structural ambiguity that forced content duplication across both sections
  - Outside-loop Analyst repair; behavioural enforcement remains an open item

### 🔧 Fixes & Improvements

- **Bootloader Schema v2** (`bootloader-schema-v2`)
  - `bootstrap.json` uses a `files[]` array with `source`/`destination` per entry; `entry_point` field removed — manifest is now extensible without Bootloader changes
  - Bootloader Soul and Guardrail corrected: accurately reflects that it installs exactly the files in `bootstrap.json`, resolving the Soul/Guardrail contradiction
  - New Duty: **Manifest Fidelity** — after every run, exactly the declared files have been placed
  - All affected specs (US, REQ, SPEC for setup/bootloader) updated

- **PM Duties Completeness** (`pm-duties-completeness`)
  - PM Duties extended with Release-Trigger (PM decides when to release + invokes Release Agent) and Setup-Trigger (PM triggers instance update via Setup Agent after release)
  - `SYSP_US_DESIGN` AC1 clarified: Designer reads the Change Document created by CM — not creates it

- **Duties Conformance — Implement, MECE, PM** (`agent-files-conformance-implement-mece-pm`)
  - Top-to-bottom Duties conformance refactor for Dev Engineer, MECE Engine, and Project Manager
  - Outcome-based Duties (4 / 4 / 6 respectively); numbered lists replaced with outcome bullets; ACs as end-state guarantees

- **Duties Conformance — CM, UAT, Design** (`agent-files-conformance-cm-uat-design`)
  - Duties conformance refactor for Change Manager, UAT Engineer, and Design Engineer
  - Outcome guarantees; bullets instead of numbered lists; REQ ACs as end-state guarantees

- **Duties Conformance — Release** (`agent-files-conformance-release`)
  - Release Engineer Duties rewritten as outcome guarantees; numbered lists replaced with bullets; REQ ACs as end-state guarantees

- **Duties Conformance — Verify, QM** (`agent-files-conformance-verify-qm`)
  - Duties conformance refactor for Verify Engineer and Quality Manager
  - Each Duty has at least one corresponding AC (CE-gap pattern fix)

### 🏠 Housekeeping

- **Cleanup: Skill Architecture Followups** (`cleanup-skill-arch-followups`)
  - RST-lint: replaced single-backtick inline roles/literals with double backticks in `docs/syspilot/**` to eliminate `inline.role_no_name` diagnostics
  - `SYSP_US_SETUP` extended with Mutual Exclusion AC

### 📋 Change Requests

| Change Document | Scope |
|----------------|-------|
| `skill-architecture-foundation` | Skill Architecture as spec-level component |
| `agent-arch-duties-workflow-definition` | Duties vs. Workflow conceptual separation |
| `bootloader-schema-v2` | Bootloader `files[]` schema + Soul/Guardrail fix |
| `pm-duties-completeness` | PM Release-Trigger + Setup-Trigger Duties |
| `agent-files-conformance-implement-mece-pm` | Implement + MECE + PM Duties conformance |
| `agent-files-conformance-cm-uat-design` | CM + UAT + Design Duties conformance |
| `agent-files-conformance-release` | Release Engineer Duties conformance |
| `agent-files-conformance-verify-qm` | Verify + QM Duties conformance |
| `cleanup-skill-arch-followups` | RST-lint fixes + SYSP_US_SETUP MECE AC |

---

## v0.5.3 - 2026-05-02

### Summary
Patch release with three process and tooling fixes: QM now dispatches separate MECE checks per specification level, the Release Agent uses deterministic file scanning for archival and release notes generation, and version tracking is consolidated in the Setup Agent frontmatter (removing the redundant `version.json`). Includes model assignment sync (Opus 4.6 / Sonnet 4.6 / Haiku 4.5).

### 🔧 Fixes & Improvements

- **Bootloader + Installer Split** (`bootloader-installer-split`)
  - Split Setup Agent into Bootloader + Installer: Bootloader always fetches current Installer from upstream, breaking the self-hosting bootstrap cycle
  - `syspilot.setup.agent.md` is now the lightweight Bootloader; `syspilot.installer.agent.md` is the full installation engine (not user-invocable)
  - `syspilot/bootstrap.json` is a new server-side manifest; never stored on the customer system

- **QM MECE Per Level** (`qm-mece-per-level`)
  - QM dispatches separate MECE checks for each specification level (L0 User Stories, L1 Requirements, L2 Design Specs)
  - Each MECE invocation receives exactly one level as input — no combined cross-level runs
  - Findings Report clearly indicates per-level pass/fail results

- **Release Explicit Sources** (`release-explicit-sources`)
  - Archive step explicitly scans all `*.md` files in `docs/changes/` (excluding subdirectories) — no session-context dependency
  - Document step generates release notes from the archived `docs/changes/<version>/` folder as the authoritative source
  - Prevents incomplete archival and missing release notes entries due to context drift

- **Release Version Source** (`release-version-source`)
  - Release Agent bumps the `version:` field in `syspilot/agents/syspilot.setup.agent.md` (product source of truth)
  - Redundant `syspilot/version.json` deleted
  - Setup Agent propagates the version to the installed instance on next setup run

### 🏠 Housekeeping

- Agent model assignments synced from tested instance to product files:
  - Claude Opus 4.6: design, implement (complex engineering tasks)
  - Claude Sonnet 4.6: cm, pm, qm, setup, release, uat, docu (orchestration and documentation)
  - Claude Haiku 4.5: mece, trace, verify (fast quality checks)

### 📋 Change Requests

| Change Document | Scope |
|----------------|-------|
| `qm-mece-per-level` | QM per-level MECE dispatch |
| `release-explicit-sources` | Release Agent deterministic file scan |
| `release-version-source` | Version in Setup Agent frontmatter, remove version.json |

---

## v0.5.2 - 2026-05-01

### Summary
Patch release with internal process fixes: PM/CM role boundaries clarified, merge gate process formalized, QM reduced to pure auditor role, Setup Agent preserves instance-specific tools on update, and CM sends post-merge confirmation to PM.

### 🔧 Fixes & Improvements

- **PM/CM Role Boundary** (`pm-cm-role-boundary`)
  - PM writes CRs from user perspective only (intent + user-visible ACs, no implementation details)
  - CM always follows the complete change process independently
  - Design Agent gets `vscode/askQuestions` in frontmatter for user-guided mode

- **Merge Gate Process** (`qm-merge-gate`)
  - CM does not merge to development without PM approval
  - QM results are always routed to PM who decides: fix now / defer / accept as-is
  - Formal merge gate between QM review and development merge

- **QM Auditor Only** (`qm-auditor-only`)
  - QM always produces Findings Reports addressed to PM — never creates CRs directly
  - Simplified QM model: one output format (Findings Report → PM)
  - Aligns with the Merge Gate pattern

- **Setup Preserve Tools** (`setup-preserve-tools`)
  - Setup Agent preserves instance-specific `tools:` frontmatter field during updates
  - Fresh installs copy `tools:` from product as-is
  - New agents are always copied completely

- **CM Merge Confirmation** (`cm-merge-confirmation`)
  - After merging to development, CM sends confirmation to PM with commit hash and branch name
  - Existing pre-merge notification remains unchanged

- **Skill Installed Path** (`skill-installed-path`)
  - SKILL.md references installed path (`.github/skills/`) instead of product path

- **Skill Owns Scripts** (`skill-owns-scripts`)
  - Scripts moved into skill folder for self-contained skills

- **Skill Script Convention** (`skill-script-convention`)
  - `scripts/` subdirectory convention + `.github/` scope rule for skill scripts

- **Setup User Changes Check** (`setup-user-changes-check`)
  - Customization guard: Setup Agent checks for user changes before overwriting
  - Same-version check to avoid unnecessary updates

- **Setup Version in Agent** (`setup-version-in-agent`)
  - Version tracking moved into `syspilot.setup.agent.md` frontmatter (`version:` field)

### 📋 Change Requests

| Change Document | Scope |
|----------------|-------|
| `pm-cm-role-boundary` | PM/CM guardrails, CR intent stays high-level |
| `qm-merge-gate` | Merge Gate process (CM waits for PM approval) |
| `qm-auditor-only` | QM is pure auditor (Findings Reports only) |
| `setup-preserve-tools` | Setup Agent preserves instance tools: frontmatter |
| `cm-merge-confirmation` | CM post-merge confirmation to PM |
| `skill-installed-path` | SKILL.md references installed path |
| `skill-owns-scripts` | Self-contained skill folders with scripts |
| `skill-script-convention` | scripts/ subdir + .github/ scope rule |
| `setup-user-changes-check` | Customization guard + same-version check |
| `setup-version-in-agent` | Version tracking in agent frontmatter |

---

## v0.5.1 - 2026-04-27

### Summary
Three workflow improvements and housekeeping: Setup Manager added as a 4th manager role with prompt specification, Release workflow fixed for correct development-first prep and back-merge, Impact Analysis mandated as a required step in the CM and Design workflows.

### ✨ New Features

- **Setup Manager as 4th Manager** (CR15, `agent-prompts-perspective`)
  - Setup Manager (`@syspilot.setup`) formally added as a 4th user-invocable manager role alongside PM, CM, QM
  - Prompt specification added: only user-invocable agents (managers) SHALL have prompt files
  - Agent Frontmatter and Prompt Frontmatter established as qualified terms in the spec hierarchy
  - Engineer User Story perspective corrected from "As a syspilot user, I want to have a [Agent]..." to "...I want my agentic managers to have a [Agent] that..."

### 🔧 Fixes & Improvements

- **Release Workflow Fix** (CR16)
  - Prep steps (archive, version bump, release notes, sphinx validation) now run on `development` first — not on `main`
  - Back-merge (`development ← main`) added as explicit step after tagging to sync the squash commit
  - Conflict guidance: `-X theirs` strategy documented for squash-merge conflicts (development wins)

- **Mandatory Impact Analysis** (CR17)
  - Impact Analysis is now a required step (SHALL) in the CM workflow before dispatching to System Designer
  - Impact Analysis is now a required step (SHALL) in the System Designer workflow before analysis
  - Acceptance Criterion AC-5 language corrected from MUST to SHALL for consistency

### 🏠 Housekeeping

- `.gitignore` updated: installed product copies (agents, prompts, skills, scripts) are now gitignored in consumer workspaces
- `docs/changes/` structure flattened: archives live directly at `docs/changes/vX.Y.Z/` (no `archive/` subfolder)
- v0.5.0 release notes backfilled on `development` branch

### 📋 Change Requests

| CR | Change Document | Scope |
|----|----------------|-------|
| CR15 | `agent-prompts-perspective` | Setup Manager, Prompt Specification, Engineer US perspective |
| CR16 | (workflow fix) | Release workflow prep + back-merge + conflict guidance |
| CR17 | (workflow fix) | Mandatory Impact Analysis in CM and Design workflows |

---

## v0.5.0 - 2026-04-16

### Summary
Major architecture overhaul: complete green-field Agent Architecture v2 with new `SYSP_` prefix, Git-Flow branching model, impact analysis skill, and full spec coverage for all 11 agents plus the Verify Engineer. Includes 14 Change Requests (CR1–CR14).

### ⚠️ Breaking Changes

- **Agent Architecture v2** (CR1–CR7) — All specifications migrated from `SYSPILOT_` to `SYSP_` prefix. Old RST files removed. New traceability chain covers all 11 agents with Soul/Duties/Workflow/Frontmatter structure.
- **Instance Layer Removed** (CR5) — `docs/inst/syspilot/` eliminated; single product layer architecture.

### ✨ New Features

- **Agent Architecture v2** (CR1–CR7, `agent-architecture-v2`)
  - Full specification set (US → REQ → SPEC) for all 11 agents: PM, CM, QM, Design, Implement, UAT, Docu, MECE, Trace, Release, Setup
  - Meta-level architecture spec (`SYSP_US_AGENT_ARCH`, `SYSP_REQ_AGENT_ARCH_*`, `SYSP_SPEC_AGENT_ARCH_*`)
  - Agent structure: Soul (immutable identity), Duties (customizable), Workflow (customizable)
  - YAML frontmatter configuration specified per agent (CR5)
  - Agents distributed as product artifacts in `syspilot/agents/` and `syspilot/prompts/`

- **Skill Specifications** (CR2, `skill-specs-and-branching`)
  - Full spec chain for `syspilot.ask-questions`, `syspilot.orchestration`, `syspilot.branching` skills
  - Skills follow VS Code folder format: `.github/skills/<name>/SKILL.md`

- **Git-Flow Branching Model** (CR8, `git-flow-and-modes`)
  - Permanent `development` integration branch replaces chained branching
  - Feature branches created from and squash-merged back to `development`
  - Change Manager modes: `autonomous` and `user-guided`
  - CM-completion notification triggers QM targeted checks

- **Impact Analysis Skill** (CR9, `impact-analysis-skill`)
  - New `syspilot.impact-python` skill wrapping `get_need_links.py`
  - System Designer queries full dependency tree before analysis
  - Spec chain: `SYSP_US_SKILL_IMPACT` → `SYSP_REQ_SKILL_IMPACT_*` → `SYSP_SPEC_SKILL_IMPACT_*`

- **Verify Engineer Specs** (CR14, `verify-agent-specs`)
  - Full spec set (US → REQ → SPEC) for the Verify Engineer agent
  - `SYSP_US_VERIFY` → `SYSP_REQ_VERIFY_*` → `SYSP_SPEC_VERIFY_*`

- **Main Branch Protection** (CR4, `main-branch-protection`)
  - Only `@syspilot.release` may commit to, merge to, or push to `main`
  - All agents receive guardrail preventing direct `main` commits

### 🔧 Fixes & Improvements

- **ID Rename** (CR10) — `CHANGE` role slug renamed to `DESIGN` across all specs
- **Documentation Update** (CR12+CR13) — `docs/architecture.md`, `docs/workflows.md`, `docs/methodology.md`, `docs/namingconventions.md` updated for v2 architecture and skills-authoring principle
- **Branching & Completion Reporting** (CR3) — CM workflow Step 0 branch creation; orchestration skill completion reporting rule
- **Phase 2 Cleanup** (CR6) — Removed 27 superseded `SYSPILOT_` RST files, updated toctree indexes, cleaned dangling references

### 📋 Change Requests

| CR | Change Document | Scope |
|----|----------------|-------|
| CR1–CR7 | `agent-architecture-v2` | Agent Architecture v2 green-field |
| CR2 | `skill-specs-and-branching` | Skill specs + branching skill |
| CR3 | `branching-and-reporting` | CM branch step + completion reporting |
| CR4 | `main-branch-protection` | Main branch guardrail |
| CR5 | `frontmatter-and-instance-cleanup` | Frontmatter specs + instance removal |
| CR6 | `phase2-cleanup` | Old SYSPILOT_ file removal |
| CR8 | `git-flow-and-modes` | Git-Flow model + change modes |
| CR9 | `impact-analysis-skill` | Impact analysis skill |
| CR10 | (within CR9) | ID rename CHANGE→DESIGN |
| CR12+CR13 | (within docs) | Documentation updates |
| CR14 | `verify-agent-specs` | Verify Engineer specs |

---

## v0.4.0 - 2026-04-07

### Summary
Two workflow improvements that make the development loop tighter and safer: the Change Agent now runs `@syspilot.mece` as an automatic subagent after each level write for advisory validation, and the Setup Agent now creates a git baseline commit after a successful fresh install or adoption.

### ✨ New Features

- **MECE Agent as Subagent in Change Agent** (SYSPILOT_SPEC_CHG_LIVE_RST_PER_LEVEL)
  - After each level write `@syspilot.change` automatically invokes `@syspilot.mece` as a subagent
  - MECE results are shown as advisory findings — non-blocking, but surfaced before moving on
  - Requires the `agents:` frontmatter field in the agent file (SYSPILOT_SPEC_AGENT_FRAMEWORK)
  - Replaces manual per-level write process; RST files are written immediately after approval

- **Git Baseline Commit after Fresh Install / Adoption** (#11, SYSPILOT_SPEC_INST_INSTALL_COMMIT)
  - `@syspilot.setup` now stages and commits all placed files after successful sphinx-build validation
  - Commit message: `chore: install syspilot v{version}` (new project) or `chore: adopt syspilot v{version}` (existing project)
  - Confirmation-gated: user approves commit before it is created
  - Handles pre-existing uncommitted changes: offers to commit only syspilot files separately, or skip
  - Graceful skip if git is not initialized or identity is not configured (informational message)
  - Does not run in update mode (that is handled by the update branch workflow)

### 🔧 Fixes & Improvements

- `@syspilot.change` writes RST per level immediately after approval (`:status: draft`), enabling live link traversal via `get_need_links.py` during analysis
- Change Document is always a lean decision log from the start, not a verbose RST dump

### 📋 Specs

- New: `SYSPILOT_REQ_INST_INSTALL_COMMIT`, `SYSPILOT_SPEC_INST_INSTALL_COMMIT`
- Modified: `SYSPILOT_SPEC_INST_SETUP_AGENT` (Section 8: Git Baseline Commit)
- Modified: `SYSPILOT_US_INST_NEW_PROJECT`, `SYSPILOT_US_INST_ADOPT_EXISTING` (AC-6 added)
- Modified: `SYSPILOT_SPEC_CHG_LIVE_RST_PER_LEVEL` (MECE subagent step)
- Modified: `SYSPILOT_SPEC_AGENT_FRAMEWORK` (`agents:` frontmatter field documented)

---

## v0.3.1 - 2026-04-03

### Summary
Safety improvement to the update workflow: the Setup Agent now creates a dedicated `update/v{version}` branch before performing any updates, detects project-specific extensions that would be silently lost when replacing methodology-owned files, and creates a change document summarizing what was updated.

### ✨ New Features

- **Update Branch Workflow** (#16, SYSPILOT_SPEC_INST_UPDATE_BRANCH)
  - `@syspilot.setup` (update mode) now creates `update/v{version}` branch before any file changes
  - All update work is committed on the dedicated branch
  - A change document `docs/changes/update-v{version}.md` is created summarizing replaced/skipped files
  - User reviews the branch diff and merges when ready

- **Post-Update Extension Review** (#16, SYSPILOT_SPEC_INST_POST_UPDATE_REVIEW)
  - After replacing methodology-owned files, compares old vs new content using `git show HEAD:<path>`
  - If a file had project-specific additions that are missing in the new version, the user is alerted
  - Per-file options: accept new version / merge back manually / restore old version
  - Silent skip if no custom extensions are detected

### 🔧 Fixes & Improvements

- Resolves silent data loss when updating syspilot if methodology-owned files had been customized (e.g., extra verification steps in `syspilot.verify.agent.md`)

### 📋 Specs

- New: `SYSPILOT_REQ_INST_POST_UPDATE_REVIEW`, `SYSPILOT_REQ_INST_UPDATE_BRANCH`
- New: `SYSPILOT_SPEC_INST_POST_UPDATE_REVIEW`, `SYSPILOT_SPEC_INST_UPDATE_BRANCH`
- Modified: `SYSPILOT_SPEC_INST_UPDATE_PROCESS` (Steps 0a, 3/4a, 6/7 added)
- Modified: `SYSPILOT_US_INST_UPDATE` (AC-7 and AC-8 added)

---

## v0.3.0 - 2026-04-02

### Summary
Structural improvements: local install support, skill format migration to VS Code standard, new architecture and workflows documentation pages with Mermaid diagrams, and branching strategy documentation.

### ⚠️ Breaking Changes

- **Skill Format Migration** (#12, SYSPILOT_SPEC_AGENT_SKILL_FORMAT)
  - Skills now use folder format: `.github/skills/<name>/SKILL.md`
  - Old format `.github/skills/<name>.skill.md` is no longer recognized
  - Run `@syspilot.setup` to migrate existing installations
  - YAML frontmatter with `name`/`description` enables automatic skill discovery

### ✨ New Features

- **Local Install Support** (#9, SYSPILOT_REQ_INST_LOCAL_SOURCE)
  - Setup agent detects `syspilot/` directory and offers local vs GitHub install
  - Enables testing agent changes before pushing (dogfooding workflow)
  - File ownership rules apply equally to local install

- **Architecture Documentation** (#15, SYSPILOT_REQ_DOC_ARCHITECTURE)
  - New `docs/architecture.md` — explains Product/Instance separation concept
  - 7 chapters: Why, What (Product + Instance), How They Relate, Concrete Example, Update Safety

- **Workflows Documentation** (#15, SYSPILOT_REQ_DOC_WORKFLOWS)
  - New `docs/workflows.md` — central syspilot process description
  - Covers all 3 workflows: Change, Quality, Release
  - Agent decision guide, workflow diagrams, branching strategy

- **Mermaid Diagram Support**
  - Added `sphinxcontrib-mermaid` to Sphinx extensions
  - All ASCII diagrams replaced with Mermaid flowcharts across docs and specs
  - Client-side rendering via mermaid.js (no build-time dependency)

- **Branching Strategy** (SYSPILOT_SPEC_DOC_WORKFLOWS_STRUCTURE)
  - Documented chained feature branches model
  - Main = releases only, squash merge during `@syspilot.release`

### 🔧 Improvements

- **Housekeeping**
  - Removed version tracking from memory agent scope (SYSPILOT_SPEC_MEM_SCOPE)
  - Archived v0.2.2 change documents to `docs/changes/archive/v0.2.2/`

- **Traceability**
  - Added outgoing links from SPEC_DOC_WORKFLOWS_STRUCTURE to agent design specs
  - Impact analysis now catches documentation when agent specs change

### 📋 Issues Closed

- #9 — Setup Agent: Support local install from syspilot/ directory
- #12 — Migrate skills to VS Code standard format
- #15 — Documentation: Architecture page for Product/Instance concept


## v0.2.3 - 2026-03-30

### Summary
Agent Family Framework with product/instance architecture, plus setup agent update process with file ownership model. Specs are now organized around agent families with independent spec trees. Instance-level specs capture project-specific decisions for release and implement agents. The setup agent bootstraps itself first, then uses a 3-category ownership model (methodology/project/user) to decide which files to update.

### ✨ New Features

- **Agent Family Framework** (SYSPILOT_US_CORE_SPEC_AS_CODE, SYSPILOT_REQ_CORE_FAMILY_ARCH)
  - Product/Instance two-layer spec architecture
  - Product specs define WHAT (generic), instance specs define HOW (project-specific)
  - Family-based naming: `SYSPILOT_*` (product), `INST_SYSPILOT_*` (instance)
  - Framework-level docs separated from family-specific docs
  - `docs/syspilot/` = product specs, `docs/inst/syspilot/` = instance specs

- **Instance Spec Tree** (SYSPILOT_US_INST_AGNOSTIC, SYSPILOT_REQ_INST_CUSTOM_PRESERVE)
  - 14 new INST spec elements across all 3 levels (US → REQ → SPEC)
  - Release agent instance config: version file, tag format, archive policy, validation
  - Implement agent instance config: language, framework, testing conventions

- **Setup Agent Self-Update** (SYSPILOT_US_INST_UPDATE, SYSPILOT_REQ_INST_BOOTSTRAP_SELF)
  - Bootstrap Step 0: setup agent updates itself first before updating anything else
  - 3-category file ownership model: methodology (always replace), project (copy once), user (never touch)
  - Template banner on generic release/implement agents prompting customization

### 🐛 Bug Fixes

- **Release Agent** (INST_SYSPILOT_SPEC_REL_AGENT_CONFIG)
  - Replaced 441-line v0.2.1 fossil with customized KISS template (~60 lines)
  - Fixed: agent still contained `git rm` (delete) instead of `git mv` (archive)
  - Added squash merge step per SYSPILOT_SPEC_REL_WORKFLOW

- **Stale Path References**
  - Fixed 12× `templates/` → `syspilot/` in spec_release.rst, spec_change.rst
  - Moved `change-document.md` to `syspilot/templates/`

### 📦 Migration

- 130 spec IDs renamed with `SYSPILOT_` prefix
- 6 directory moves: `docs/{userstories,requirements,design}` → `docs/syspilot/`
- ~510 cross-reference updates across all RST files
- `copilot-instructions.md` updated with instance-level architecture

---

## v0.2.2 - 2026-03-17

### Summary
Two agent fixes: The release agent is refactored from a ~425-line syspilot-specific playbook into a ~45-line KISS template with an embedded decisions table. The setup agent now detects existing sphinx-needs installations before offering to install.

### 🐛 Bug Fixes

- **Release Agent Template** (US_REL_AGENT_TEMPLATE, REQ_REL_PROCESS_DOC, SPEC_REL_AGENT)
  - Fixed: agent was syspilot-specific, hard-coded paths like `templates/version.json`
  - Fixed: agent deleted change documents instead of archiving (violated REQ_CHG_CHANGE_DOC AC-5)
  - Refactored from ~425 to ~45 lines — KISS template with embedded decisions table
  - First `@syspilot.release` invocation bootstraps decisions by asking user
  - Closes [#5](https://github.com/enthali/syspilot/issues/5)

- **Setup Agent Dependency Detection** (US_INST_BOOTSTRAP, REQ_INST_AUTO_SETUP, SPEC_INST_SETUP_AGENT)
  - Fixed: setup agent installed sphinx-needs without checking if already available
  - Now detects existing sphinx-needs and offers A/B/C options
  - Skips installation step when sphinx-needs already available

---

## v0.2.1 - 2026-03-16

### Summary
Internal improvement to the Implement Agent workflow. Adds a systematic Acceptance Criteria completeness check between Code Implementation and Quality Gates, preventing implementation gaps from reaching the Verify Agent. Based on real-world findings from Issue #4.

### 🔧 Internal Changes

- **Implementation Completeness Check** (US_CHG_IMPLEMENT, REQ_CHG_IMPL_AGENT AC-7)
  - New Step 4 in Implement Agent: AC-by-AC verification before quality gates (SPEC_IMPL_COMPLETENESS_CHECK)
  - Updated Quality Gate Workflow with completeness check prerequisite (SPEC_IMPL_QUALITY_GATES)
  - Common gap detection: modified REQs with new ACs, multi-condition specs, cross-component integration
  - Applied to both active agent (`.github/agents/`) and distributable template (`templates/agents/`)

---

## v0.2.0 - 2026-03-16

### Summary
Major architecture update introducing template-first distribution, curl-based installation, and documentation-as-implementation-artifact. The `templates/` directory is now the single source for all distributed files, replacing the previous auto-detect + init-script approach with a simple curl/Invoke-WebRequest bootstrap. Documentation maintenance is integrated into the implement and setup agents via per-document chapter structure SPECs. Comprehensive MECE quality review across all three specification levels.

### ✨ New Features

- **Template-First Architecture** (US_INST_AGNOSTIC, US_INST_CROSS_PROJECT, REQ_INST_TEMPLATE_SOURCE)
  - `templates/` directory as single source for distribution (SPEC_INST_TEMPLATE_LAYOUT)
  - `.github/` is consumer installation, may diverge from templates
  - Language-agnostic skeleton implement agent with TODO placeholders (REQ_INST_IMPL_SKELETON)
  - Self-install validation during release (SPEC_INST_SELF_INSTALL)
  - 8 agents, 8 prompts, 1 skill, 1 script distributed via templates

- **Curl-Based Setup** (US_INST_BOOTSTRAP, REQ_INST_AUTO_SETUP, REQ_INST_NEW_PROJECT)
  - Single curl command downloads setup agent from GitHub main (SPEC_INST_CURL_BOOTSTRAP)
  - Setup agent fetches all files from `templates/` via GitHub API (SPEC_INST_SETUP_AGENT)
  - Intelligent AI-driven merge for updates (SPEC_INST_FILE_OWNERSHIP)
  - Version tracking via `.syspilot/version.json` (SPEC_INST_VERSION_MARKER)
  - Init scripts removed — no local syspilot repo needed

- **Documentation Scope** (US_DOC_MAINTAIN, REQ_DOC_SCOPE)
  - Documentation as implementation artifact, not a separate workflow step
  - Per-document requirements: REQ_DOC_README, REQ_DOC_METHODOLOGY, REQ_DOC_NAMING, REQ_DOC_RELEASE_NOTES, REQ_DOC_PROCESS, REQ_DOC_INDEX
  - Per-document chapter structure SPECs (SPEC_DOC_*_STRUCTURE)
  - Template documentation scope for new projects (SPEC_DOC_SCOPE_TEMPLATE)

- **Verification Report Persistence** (US_CHG_VERIFY, REQ_CHG_VERIFY_AGENT)
  - Verification reports saved as `docs/changes/val-<name>.md` (SPEC_VERIFY_REPORT)
  - Change Documents archived after merge to `docs/changes/archive/`

### 🔧 Internal Changes

- **MECE Quality Review — all 3 levels**
  - US level: Remove stale doc agent references, add 4 missing links
  - REQ level: Scope clarity (release notes generation vs structure, dependency declaration vs automation), documentation as implementation artifact, 12 horizontal links added
  - SPEC level: Stale doc agent reference fixed, 10 cross-links added, `spec_doc_agent.rst` renamed to `spec_doc_scope_template.rst`

- **4-step workflow** (change → implement → verify → memory)
  - Doc agent removed from workflow chain
  - Documentation maintained by implement agent guided by chapter structure SPECs

### 📊 Specification Counts

| Level | Count | Status |
|-------|-------|--------|
| User Stories | 24 | 23 implemented, 1 draft |
| Requirements | 47 | 46 implemented, 1 approved |
| Design Specs | 47 | 45 implemented, 2 approved |

---

## v0.1.0 - 2026-02-11

### Summary
First stable release of syspilot. Adds consistent agent interaction UX via VS Code selection menus, restricts auto-detection to the project directory for security, and completes a full MECE quality review across all three specification levels (US → REQ → SPEC).

### ✨ New Features

- **Agent Interaction via Selection Menus** (US_DX_AGENT_INTERACTION, REQ_DX_AGENT_SELECTION_MENUS, REQ_DX_AGENT_SKILL_FILES)
  - All agents use VS Code's `ask_questions` tool for presenting choices (SPEC_AGENT_INTERACTION)
  - New shared skill file mechanism: `.github/skills/syspilot.ask-questions.skill.md`
  - Change Agent level transitions confirm save before navigation (SPEC_CHG_LEVEL_PROCESSING)

- **Auto-Detect Restricted to Project Directory** (REQ_INST_AUTO_DETECT, SPEC_INST_AUTO_DETECT)
  - `Find-SyspilotInstallation` no longer searches above the project root
  - GitHub Release download offered as fallback when syspilot not found locally (SPEC_INST_GITHUB_FALLBACK)
  - Updated acceptance criteria for US_INST_NEW_PROJECT, US_INST_ADOPT_EXISTING

### 🔧 Internal Changes

- **Memory Agent rewritten for compactness** (SPEC_MEM_UPDATE_PROCESS, SPEC_MEM_CONTENT_CATEGORIES, SPEC_MEM_INSTRUCTIONS_STRUCTURE)
  - Core principle: "If agents can discover it, don't put it in copilot-instructions.md"
  - copilot-instructions.md trimmed from ~325 to ~177 lines
  - Size target: 150–180 lines, cut if >200

- **MECE Quality Review — all 3 levels**
  - US level: 5 missing horizontal links added
  - REQ level: 8 missing horizontal links added, REQ_CORE_ASPICE removed (orphan)
  - SPEC level: 4 missing horizontal links added
  - US_CHG_RECOVERY set to `draft` (no REQ/SPEC exists)
  - A-SPICE reduced to optional documentation (aspice_alignment.rst kept, references cleaned)

### 📊 Specification Counts

| Level | Count | Status |
|-------|-------|--------|
| User Stories | 22 | 21 implemented, 1 draft |
| Requirements | 38 | 37 implemented, 1 approved |
| Design Specs | 37 | all implemented |

---

## v0.1.0-rc.3 - 2026-02-06

### Summary
Workflow handoff corrections: The agent chain now correctly routes verify→memory→change/release instead of verify→release→memory. Both the change workflow and release workflow exit points are now fully specified at all three levels (US → REQ → SPEC).

### 🐛 Bug Fixes

- **Workflow Handoff Order** (memory-handoff)
  - Agent chain corrected: verify→memory instead of verify→release (SPEC_AGENT_WORKFLOW)
  - Memory agent now hands off to change or release (SPEC_MEM_UPDATE_PROCESS)
  - New acceptance scenario: after memory, user chooses next change or release (US_WF_CHANGE, REQ_WF_CHANGE_SEQUENCE)

- **Release Workflow Exit Point** (release-exit)
  - Release workflow now defines what happens after publish: new change or end (US_WF_RELEASE, REQ_WF_RELEASE_SEQUENCE)
  - Release workflow diagram updated with exit point (SPEC_REL_WORKFLOW)

### 🔧 Internal Changes

- Verify agent handoff changed from "Create Release" to "Update Memory"
- Memory agent gained handoffs to change and release agents
- Implement agent removed unused release handoff
- copilot-instructions.md updated with agent handoff chain diagram

---

## v0.1.0-rc.2 - 2026-02-06

### Summary
Major specification architecture improvement: monolithic design spec file decomposed into 9 per-component files with 16 reverse-engineered specs from agent implementations. File organization methodology and core workflows formally integrated into the specification chain (US → REQ → SPEC). Total specification count: 4 new User Stories, 5 new Requirements, 18 new Design Specs.

### ✨ New Features

- **L2 Split by Component** (split-l2-specs)
  - Monolithic `spec_syspilot.rst` decomposed into 9 per-component spec files
  - 16 new Design Specs reverse-engineered from agent `.md` files covering Change, Implement, Verify, MECE, Trace, and Memory agents
  - Each agent now has complete design documentation with traceability to requirements

- **File Organization Methodology** (US_CORE_FILE_ORG, REQ_CORE_DOMAIN_ORG, REQ_CORE_L1_MIRROR)
  - Formalized problem-domain vs solution-domain file organization into spec chain
  - L0/L1 organized by stakeholder theme, L2 by technical component
  - 1:1 mapping rule between `us_<theme>.rst` and `req_<theme>.rst` formally specified
  - SPEC_DOC_STRUCTURE expanded with domain-type organization section

- **Core Workflow Stories** (US_WF_CHANGE, US_WF_QUALITY, US_WF_RELEASE)
  - End-to-end Change workflow: Change → Implement → Verify → Memory (SPEC_AGENT_WORKFLOW)
  - Independent Quality checks: standalone @mece and @trace usage (SPEC_TRACE_QUALITY_WORKFLOW)
  - Release workflow: Version → Validate → Publish (SPEC_REL_WORKFLOW)

### 📚 Documentation

- `methodology.md` updated with actual per-component spec file names
- `namingconventions.md` extended with WF (Workflows) theme abbreviation

### 🔧 Internal Changes

- `spec_syspilot.rst` renamed to `spec_setup.rst` (retained Setup Agent specs only)
- Quality Gates and Pre-Check specs moved from shared framework to `spec_implement.rst`
- MECE + Trace agents consolidated in `spec_traceability.rst`

### 📊 Specification Counts

| Level | Before | After | Delta |
|-------|--------|-------|-------|
| User Stories | 14 | 18 | +4 |
| Requirements | 23 | 28 | +5 |
| Design Specs | 18 | 36 | +18 |

---

## v0.1.0-rc.1 - 2026-02-06

### Summary
Major structural refactoring preparing syspilot for public review. All specification files reorganized from monolithic per-level files into themed domain files. All IDs renamed from sequential (`US_SYSPILOT_001`) to descriptive format (`US_CORE_SPEC_AS_CODE`). New methodology guide, naming conventions, project logo, and rewritten documentation landing page.

### ⚠️ Breaking Changes

- **All sphinx-needs IDs renamed** from sequential to descriptive format
  - User Stories: `US_SYSPILOT_*` → `US_CORE_*`, `US_CHG_*`, `US_TRACE_*`, `US_INST_*`, `US_DX_*`, `US_REL_*`
  - Requirements: `REQ_SYSPILOT_*` → `REQ_CORE_*`, `REQ_CHG_*`, `REQ_TRACE_*`, `REQ_INST_*`, `REQ_DX_*`, `REQ_REL_*`
  - Design Specs: `SPEC_SYSPILOT_*` / `SPEC_RELEASE_*` → `SPEC_AGENT_*`, `SPEC_DOC_*`, `SPEC_INST_*`, `SPEC_REL_*`
- **Monolithic spec files removed**: `us_syspilot.rst`, `req_syspilot.rst` replaced by themed files
- Projects referencing old IDs must update their links

### 🔧 Refactoring

- **User Stories** split into 6 themed files by problem domain:
  `us_core.rst`, `us_change_mgmt.rst`, `us_traceability.rst`, `us_installation.rst`, `us_developer_experience.rst`, `us_release.rst`
- **Requirements** split into 6 matching files (1:1 mapping with US themes):
  `req_core.rst`, `req_change_mgmt.rst`, `req_traceability.rst`, `req_installation.rst`, `req_developer_experience.rst`, `req_release.rst`
- **Design Specs** kept as solution-domain files (intentional asymmetry), IDs renamed
- All `:links:` directives updated across 35 files
- Agent files, workflow, and traceability indices updated for new IDs

### 📚 Documentation

- **New**: methodology.md — File organization guide (problem vs solution domain, scaling rules)
- **New**: namingconventions.md — Descriptive ID naming convention (`<TYPE>_<THEME>_<SLUG>`)
- **New**: Project logo (light & dark mode SVG)
- **Rewritten**: README.md — concise, centered logo, link to full docs
- **Rewritten**: docs/index.rst — engaging landing page with Getting Started, FAQ
- **Updated**: copilot-instructions.md — new ID examples, file organization section

### 📝 Migration Notes

Previous releases used sequential IDs (`US_SYSPILOT_001`, `REQ_SYSPILOT_007`). All historical release notes preserve the original IDs for accuracy. New development should use the descriptive ID format documented in namingconventions.md.

---

*For detailed traceability, see the [documentation](https://enthali.github.io/syspilot/)*

## v0.1.0-beta.3 - 2026-01-31

### Summary
Bugfix release improving installation UX. Setup Agent now auto-detects syspilot location instead of requiring manual path input, fixing the primary installation scenario where users extract release ZIPs with nested directory structures.

### 🐛 Bug Fixes

- **Auto-Detection for Setup** (US_SYSPILOT_012-013)
  - Setup Agent no longer asks for syspilot path (REQ_SYSPILOT_019, AC-4/AC-5)
  - Find-SyspilotInstallation function searches parent directories (REQ_SYSPILOT_024, SPEC_SYSPILOT_014)
  - Parses version.json to find syspilot installations (REQ_SYSPILOT_024, AC-1/AC-2)
  - Semantic version comparison selects newest (REQ_SYSPILOT_024, AC-3)
  - Supports pre-release versions (beta.2 vs beta.3) (REQ_SYSPILOT_024, AC-3)
  - Logs all found versions for transparency (REQ_SYSPILOT_024, AC-6)
  - Graceful error with helpful instructions on failure (REQ_SYSPILOT_024, AC-5)

- **Update Workflow Implementation** (US_SYSPILOT_014)
  - Setup Agent detects existing installation via .syspilot/version.json (SPEC_SYSPILOT_010)
  - Automatic GitHub latest release fetch via API (REQ_SYSPILOT_021, SPEC_SYSPILOT_010)
  - Semantic version comparison (current vs latest) (REQ_SYSPILOT_021, AC-5)
  - Backup/rollback mechanism (.syspilot → .syspilot_backup) (SPEC_SYSPILOT_010)
  - Download and extract release ZIP automatically (SPEC_SYSPILOT_010)
  - Intelligent merge for user-modified agent files (SPEC_SYSPILOT_009)
  - Validation via sphinx-build with automatic rollback on failure (SPEC_SYSPILOT_010)

### 📚 Documentation

- A-SPICE alignment extended with agent responsibilities
- Coverage table showing which A-SPICE process areas are supported
- Test pyramid documented (current: generic TEST_*, planned: UNIT/INTEG/ACCEPT types)
- Clear separation of agent responsibilities (Change=specs, Implement=code, Verify=validation)

### 🔧 Technical Details

- New requirement: REQ_SYSPILOT_024 (Auto-Detection via version.json)
- New design spec: SPEC_SYSPILOT_014 (PowerShell Find-SyspilotInstallation)
- Updated: REQ_SYSPILOT_019, REQ_SYSPILOT_020, REQ_SYSPILOT_021 (use auto-detection)
- Updated: SPEC_SYSPILOT_008 (Setup Agent), SPEC_SYSPILOT_010 (Update Process)
- Algorithm: Search 3 parent levels, recursive file search depth 3, semantic version sort

### 📝 Known Limitations

- Auto-detection and update workflow tested on Windows PowerShell (Bash versions need testing)
- GitHub repo URL hardcoded as TODO in Setup Agent (needs configuration mechanism)

---

*For detailed traceability, see the [documentation](https://enthali.github.io/syspilot/)*

## v0.1.0-beta.2 - 2026-01-30

### Summary
Second beta release adding installation/update system and complete release automation. This release introduces a robust two-step installation workflow, automated GitHub release pipeline, and the Release Agent for guided release management. These improvements transform syspilot from a prototype into a maintainable, distributable toolkit.

### ✨ New Features

- **Installation & Update System** (US_SYSPILOT_012-014)
  - Two-step install: Minimal bootstrap script → Interactive Setup Agent (REQ_SYSPILOT_018, SPEC_SYSPILOT_007)
  - Dependency checking with user confirmation (REQ_SYSPILOT_019, SPEC_SYSPILOT_008)
  - Version tracking via version.json (REQ_SYSPILOT_021, SPEC_SYSPILOT_009)
  - Backup/rollback mechanism for safe updates (REQ_SYSPILOT_021, SPEC_SYSPILOT_010)
  - Intelligent merge for user-modified agent files (REQ_SYSPILOT_021, SPEC_SYSPILOT_010)
  - Single source of truth: .github/ directory (REQ_SYSPILOT_022, SPEC_SYSPILOT_009)
  - Bootstrap scripts for Windows (init.ps1) and Linux/Mac (init.sh) (REQ_SYSPILOT_023, SPEC_SYSPILOT_004)

- **Release Automation** (US_SYSPILOT_015-017)
  - Semantic versioning with pre-release support (REQ_RELEASE_001, SPEC_RELEASE_001)
  - GitHub Releases with automatic source archives (REQ_RELEASE_002, SPEC_RELEASE_002)
  - Structured release notes with traceability (REQ_RELEASE_003, SPEC_RELEASE_003)
  - Pre-release validation checklist (REQ_RELEASE_004, SPEC_RELEASE_004)
  - GitHub Actions workflow for automated publishing (REQ_RELEASE_005-006, SPEC_RELEASE_005-006)
    - Validates version.json matches tag
    - Builds Sphinx documentation
    - Publishes to GitHub Pages
    - Creates GitHub Release with release notes
  - Release Agent for guided release workflow (REQ_RELEASE_007-008, SPEC_RELEASE_007)
    - Pre-flight check with merge guidance
    - Change Document analysis for release note generation
    - Interactive validation and tagging
    - Required cleanup of processed Change Documents

### 📚 Documentation

- Installation process documented in US_SYSPILOT_012-014
- Release process fully documented in US_SYSPILOT_015-017
- 8 new requirements (REQ_RELEASE_001-008), 7 new design specs (SPEC_RELEASE_001-007)
- docs/releasenotes.md created as canonical release history
- .github/workflows/release.yml documented with inline comments

### 🔧 Internal Changes

- Implement Agent: Clarified NOT to change spec statuses (only Verify Agent does)
- Verify Agent: Added post-verification status update (approved → implemented)
- Verify Agent: Added handoff to Release Agent after verification
- Setup Agent: Enhanced with Section 2 "Check Dependencies (Interactive)"
- All core syspilot specs (US_001-017, REQ_001-027, SPEC_001-013) updated to status: implemented

### 🔨 Technical Details

- GitHub Actions: peaceiris/actions-gh-pages@v4, softprops/action-gh-release@v1
- Release workflow: 4 jobs (validate, build-docs, publish-docs, create-release)
- Release Agent: 8-step workflow with YAML frontmatter for agent handoffs
- Bootstrap scripts: Minimal (28 lines PS, 27 lines Bash) - logic moved to Setup Agent
- Atomic feature branch workflow: Everything in branch → squash merge → immediate release

### 📝 Known Limitations

- First test of complete release automation (experimental)
- Graphviz integration still not working on Windows (optional feature)
- No test suite yet (coming in future releases)

---

*For detailed traceability, see the [documentation](https://enthali.github.io/syspilot/)*

## v0.1.0-beta - 2026-01-30

### Summary
Initial beta release of syspilot, a requirements engineering toolkit using sphinx-needs traceability for AI-assisted development. Includes core agent system, documentation framework, and installation workflows.

### ✨ Features

- **Agent System** (US_SYSPILOT_001-009)
  - Setup Agent: Install/update syspilot in projects (REQ_SYSPILOT_001-006)
  - Change Agent: Analyze requests level-by-level (REQ_SYSPILOT_007-012)
  - Implement Agent: Execute changes with traceability (REQ_SYSPILOT_013-016)
  - Verify Agent: Check implementation matches specs (REQ_SYSPILOT_017)
  - MECE Agent: Validate completeness (REQ_SYSPILOT_019)
  - Trace Agent: Follow links through levels (REQ_SYSPILOT_020)
  - Memory Agent: Keep instructions current (REQ_SYSPILOT_021)

- **Installation & Updates** (US_SYSPILOT_012-014)
  - Bootstrap scripts for Windows/Linux (REQ_SYSPILOT_022-024)
  - Backup/rollback mechanism (REQ_SYSPILOT_025)
  - Intelligent merge for user-modified agents (REQ_SYSPILOT_026)
  - Single source of truth in .github/ (REQ_SYSPILOT_027)

- **Documentation Framework** (US_SYSPILOT_010-011)
  - Sphinx with sphinx-needs traceability (SPEC_SYSPILOT_001)
  - Three-level hierarchy: User Stories → Requirements → Design (SPEC_SYSPILOT_002)
  - Link discovery utility (SPEC_SYSPILOT_009)
  - A-SPICE process alignment (SPEC_SYSPILOT_010)

- **Change Management** (US_SYSPILOT_005-009)
  - Change Document template (SPEC_SYSPILOT_003)
  - Level-by-level analysis workflow (SPEC_SYSPILOT_004)
  - Horizontal MECE checks (SPEC_SYSPILOT_005)

### 📚 Documentation

- Self-documentation using dogfooding approach
- 14 User Stories, 27 Requirements, 13 Design Specs
- Automotive SPICE alignment documentation
- Installation guide and agent reference

### 🔧 Dependencies

- sphinx >= 7.0.0
- sphinx-needs >= 2.0.0
- furo >= 2024.0.0 (theme)
- myst-parser >= 2.0.0
- graphviz >= 0.20.0 (optional, for diagrams)

### 📝 Known Limitations

- No automated release process yet (manual tagging)
- Graphviz integration not working on Windows (optional feature)
- No test suite (coming in future releases)

---

*For detailed traceability, see the [documentation](https://enthali.github.io/syspilot/)*
