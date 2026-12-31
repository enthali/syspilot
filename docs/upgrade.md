# Upgrading an Existing Project

This checklist is for a project that already works with actors, Contracts, and
skills from an earlier Syspilot setup, or from a comparable earlier setup, and
wants to adopt the Contract-driven actor model described here. The
Bootstrap (`profiles/bootstrap.md`) starts installation in pristine projects
only, so there is no automated upgrade path.
Check the [release notes](releasenotes.md) before starting your upgrade.

The checklist is distilled from one completed migration. The adopter who made
that migration reviewed it for accuracy. That review did not include running
the migrated skills, and nobody who has not migrated has read it cold, so treat
it as a guide, not as a proven procedure. It informs the separate Update
Contract described in [Operations](operations.md) under "Updates Are Separate
Changes"; it does not replace the Contract or authorize target edits. Use only checklist
steps applicable to the approved delta.

## Before You Start

1. Follow [Operations](operations.md) to establish the Update Contract's
   governing references and open an instance on its own branch. If either local
   governing file is missing, the guide explains how the User can approve a
   pinned read-only pair. An independently maintained profile chooses its own
   update policy.
2. Record the installed baseline and the exact target pin from the configured
   trusted repository (tag and 40-character commit, or an approved untagged pin
   with `source_tag = ""` and verified containing branch/ref). Read baseline
   sources from their commit objects (`git show` / `git archive`). Inventory
   what the old setup placed in the repository: agent files, role and process
   definitions, skills, instructions, actor memory, and ontology configuration.
   Start the delta with `git diff --stat <baseline> <target> -- profiles/<id>`
   and compare installed artifacts, target additions, and `project-owned
   equivalent` items, including dependent checks, in the Contract's delta table.
3. After Admin walks through any non-mechanical decisions in chat, record the
   User's approval at `Delta and Pin Check` = `checked @ <sha>` before target
   edits.

## Steps

The order below is the one the field migration followed, except that agent files
leave before new actors arrive, for the reason given under Pitfalls.

1. **Clean actor memory.** Move active next steps and process rules out of
   actor memory. A next step that belongs to a piece of work goes into that
   work's Contract; a rule that belongs to a role goes into the role card. An
   item that belongs to neither, such as a backlog entry, a watch item, or a
   deferred finding, goes into the Project Manager's memory.
2. **Take an inventory.** Map, merge, or drop each old role against the eight
   Syspilot roles in the [actor registry](Syspilot%20Actors/index.md). In the
   field migration, a change-manager role was carried by the Contract, a
   setup-engineer role was dropped, and a quality-manager and a
   verification-engineer role were merged into Quality. For every item in the
   list from *Before You Start*, decide whether to drop it, move it into a
   Contract, or move it into actor memory. The table under "Put Knowledge in
   the Right Place" in [Customization](customization.md) shows where each kind
   of knowledge belongs.
3. **Remove old agent files and tailoring files.** Tailoring files are the
   files in which the old setup kept a project's role-specific adaptations; in
   the earlier agent-based setup they were the `syspilot.<name>.tailoring.md`
   files. Do this before creating any of the new actors.
4. **Prepare the worktree layout.** Use Jarvis Core 0.42.0 or newer. Keep
   the main checkout on the integration branch and `Crew1` in
   `<repo>.worktrees/Crew1`. Use an existing shared or external documentation
   environment unchanged if `Crew1` can use it directly; otherwise prepare the
   crew environment as described under "Worktree Crew and Resource Locks" in
   [Operations](operations.md).
   Check each Actor directory under `jarvis.actors.folder` (`.jarvis/actors/`
   by default) in its actual enclosing Git worktree, even if it is physically
   inside the main checkout. If the enclosing worktree is the main checkout,
   add an ignore entry only if needed and verify the directory is ignored.
   If it is outside all Git worktrees, add no entry. If it is inside another
   worktree, including a nested repository or `Crew1`, verify it is already
   ignored there. Stop and resolve any
   unignored path before continuing; do not silently change another
   worktree's ignore policy. Verify the
   Resource Mutex entries for `Crew1`, the distinct branch names, and
   `release-slot`; use the main VS Code window for all Actors.
5. **Create missing Actors in the right checkout.** Keep root Project Manager
   and Admin in the main checkout. Put `Research@Lab` in
   `<repo>.worktrees/Lab` (no `Lab` mutex or docs env), and put the six
   execution Actors in `Crew1`, addressed as `Role@Crew1`. Check deferred tools
   before blocking on any missing Jarvis tool. If the creation tool is
   unavailable, **ACTORS** `+` can create only root Actors (`Admin` and
   `Project Manager`). Enable `jarvis_core_createActor` in the tool picker
   before creating `Research@Lab` and crew Actors.
   Check registered Actor addresses and metadata separately from
   `Crew1`'s registration in `git worktree list --porcelain`. Neither
   listing shows a live session's working directory. If configuring the
   Technical Writer's model after `Crew1` exists, check only the canonical path
   `<repo>.worktrees/Crew1/.github/agents/Technical Writer@Crew1.agent.md`.
   If absent, create it with `name: "Technical Writer@Crew1"` and the model
   agreed for the upgrade. If present without a `model:` line, add only that
   line. If it already has a `model:` line, leave it unchanged. Do not use
   the main checkout as a fallback. This check does not reproduce Jarvis
   agent discovery; reading the file back verifies its contents, not the
   model a live session used.
   Both Admin instances use the same role card. Use the selected Flight
   Profile's starter texts (`profiles/tool-dev/seeds/index.md` or
   `profiles/generic/seeds/index.md`) with your project
   paths, replacing `{skills relpath}` with `../skills` for root Actors and
   `../../skills` for crew Actors. Confirm your coding guidelines first; if you
   do not have any, use the
   selected profile's `scaffold/coding-guidelines.md` as a starting point.
   Syspilot's [guidelines](coding-guidelines.md) are its own working copy. Each new actor's
   `context.md` points to its role card. Only the Project Manager seed points
   to the Contract registry; the Developer, Tester, and Quality seeds point to
   the coding guidelines. Enter each rendered starter paragraph on one line;
   use paths without backticks or control characters. Leave existing actor
   memory to its owner.
6. **Derive your Contracts and role cards** from the selected Flight Profile in
   `profiles/<id>/contracts/` and `profiles/<id>/actors/` (`profiles/tool-dev/`
   for Sphinx-Needs SDD, or `profiles/generic/` for ontology-free CDD).
   Syspilot's own `docs/Syspilot Contracts/` and `docs/Syspilot Actors/` stay
   its working artifacts. Copy the Contracts you use, each under its own file
   name, and start with the Change Contract and the Contract Documents method it
   links to; the others can follow later. Process Change needs the Change
   Contract; Release and Model Considerations need only the method. An upgrade
   runs no Setup, so write your project's Contract registry yourself, in the
   Contracts folder you chose (Setup names it `docs/<Project name> Contracts/`
   after the project): list exactly the Contracts you copied, with the text of
   `profiles/<id>/contracts/index.md` above its
   `Processes` heading as the preamble, which is what Setup does. Install
   the actors' registry the same way, in the folder you chose for the role cards
   (Setup: `docs/<Project name> Actors/`). Use project-root-relative paths in
   Actor memory, regardless of the folder names you choose. Install
   `syspilot.contract-handling.instructions.md`, record `flight_profile` in
   `.syspilot/project.toml`, and keep project-specific
   knowledge in actor memory or in the project-owned levels that
   [Customization](customization.md) describes.
7. **Replace old skills** with the selected Flight Profile's skills
   (`profiles/tool-dev/skills/` for impact, MECE, trace, the ontology, need
   authoring, Contract statistics, Retro, and optional Needs-Check;
   `profiles/generic/skills/` for Contract statistics, Migration Map, and
   Retro). Install them under `<jarvis-actors-folder>/skills/` (default
   `.jarvis/actors/skills/`) so `.github/skills/` stays free of profile skills,
   and remove any superseded workspace copies from `.github/skills/`. Copy
   each skill's `SKILL.md` (and runtime scripts where present) only. You can copy them before
   step 8; Impact, MECE, Trace, and Needs-Check run only once that step's binding exists
   (resolved from `Path.cwd()` or `--project-root`), or when you pass
   `--ontology` with a path to an existing TOML file. The
   [statistics skill](contract-statistics.md) instead reads the local Copilot
   session store and Git history; its record goes in the ignored
   `.syspilot/stats/` folder. This upgrade runs no Setup, so include preparation
   of that folder and its additive Git ignore entry in the Update Contract.
8. **Move the ontology** (when using `tool-dev`) out of `conf.py` into its own
   TOML file that `conf.py` reads through a top-level literal string
   `needs_from_toml` binding.
   Each `needs_<name>` setting in `conf.py`, such as `needs_types`,
   `needs_statuses`, `needs_extra_links`, and `needs_extra_options`, maps to the
   current `sphinx-needs` 7+ TOML schema under `[needs]` (`[[needs.types]]`,
   `[needs.fields.status.schema]` with `enum`, `[needs.links.<option>]`, and
   `[needs.fields.<name>]`). Tooling still reads legacy `[[needs.statuses]]`,
   `[[needs.extra_links]]`, and `extra_options` with a deprecation warning on
   `stderr` only, so already-configured legacy projects are not forced to
   migrate. Keeping the file in `docs/<Project name> Ontology/` beside your
   specifications matches what Setup does; the selected release's
   `profiles/tool-dev/ontology/` is a ready starting point if you want a `design`
   level.
   The ontology skill describes the format. The Impact, MECE,
   Trace, and Needs-Check scripts read `docs/conf.py`, take the ontology path from that
   literal, and resolve a relative path against the directory of `conf.py`. If
   your binding is computed, pass `--ontology` explicitly; `--ontology` always
   bypasses the discovery. The first check below proves that the move changed
   nothing.
9. **Reduce `copilot-instructions.md`** to facts about the project itself.
10. **Remove the old in-repo actor memory.** Then squash-integrate the branch
    into your development branch. Commits made to the old in-repo memory on the
    development branch while the migration ran produce modify/delete conflicts
    at the merge; resolve them by deleting the files.
11. **Run a check-in.** Ask each actor to state its role in one sentence and to
    report every contradiction between its memory and its role card. Say in the
    request who receives the reports. Confirm that every actor answered,
    because silence reads as no contradictions. Act on what the actors report.

## Checks

- Run the strict documentation build after the ontology move, and compare the
  exported Needs with a baseline taken before the move. The exported Needs file
  carries `created` timestamps at the top level and per version; remove both
  before comparing. Nothing else should differ.
- Run `git check-ignore` on the ontology file, the instruction files, and the
  skill folders.
- Read each actor's memory against its role card. The check-in in step 11
  surfaces real contradictions, so do not skip it.
- Run an impact analysis for specifications that describe the old process as
  product behavior. Those need their own Change.
- Search for scripts that still copy old templates.

## Pitfalls

- **Agent files bind by name.** A leftover agent file can give a new actor the
  old persona. Remove old agent files before you create the new actors.
- **Ignore rules can hide required files.** A broad pattern such as a shared
  name prefix can exclude the ontology file. To keep files under an otherwise
  ignored directory, ignore its contents with `dir/*`, because Git cannot
  re-include a file whose parent directory is excluded with `dir/`. The Setup
  Contract treats an ignore rule that silently excludes a generated destination
  as a blocker.
- **Occupied destinations.** Setup copies Syspilot's files alongside unrelated
  files that already sit in `.github/instructions/` or `.github/skills/`. A
  different file at a path Syspilot needs is integrated only with the User's
  approval, and otherwise blocks Setup. Existing role or agent files are not
  covered, so step 3 and step 6 are yours.
- **Typed links and `doc` Needs may be missing.** An SDD project without them
  can add an `Ontology Binding` note under `### Architecture Decision Records
  (ADR)` in its Change Contract, mapping artifacts to its own kinds.
- **Old negations and next steps survive cleanup.** The check-in found them
  after the cleanup had missed them. A check-in answered by a weaker model gives
  a weaker check, so run it with the model you use for real work.
- **Process content inside product specifications outlives the migration.**
  Plan its removal as a separate Change right after the merge. Specifications
  can also prescribe the content of `copilot-instructions.md`; one migration
  found five such elements. Step 9 makes them false, so include them in the
  impact analysis of that follow-up Change.

## Let Your Actors Help

You do not have to do this alone. Pick a capable model — such as Opus or Astra —
and give your Project Manager, or your Admin if you already have one, this guide
and the release you want to move to. Ask them to help bring your project up to
date. You already have actors for this kind of work. 😉
