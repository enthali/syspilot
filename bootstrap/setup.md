# Pristine Syspilot Setup: Bootstrap

**Status:** preparing | blocked | handed off<br>
**Executor:** initiating Copilot session<br>
**Current responsibility:** initiating Copilot session | Admin<br>
**Current blocker:** none | {unmet condition and required action}<br>
**Target project root:** {path}<br>
**Setup branch:** {branch name}<br>
**Provided release tag:** {exact SemVer tag}<br>
**Pinned Core revision:** pending | {full SHA}<br>
**Flight Profile:** pending | {selected profile id or external profile}<br>
**Profile source:** pending | {pinned Core commit for a shipped profile, or validated external source identity}<br>
**Next Contract:** pending | `profiles/<id>/setup-admin.md` or {external profile entry path}<br>

This is the initiating session's single-run Contract. Materialize it as
`.syspilot/setup-contract.md`. It verifies the Core source and Jarvis host,
selects one Flight Profile, creates the Admin, and transfers to that profile's
Stage 2 Contract. It provisions no project content and creates no Actor other
than Admin.

## Handover log

Append one line in the commit that changes `Current responsibility` to `Admin`.

| Date | Time | From | To | Note |
|--|--|--|--|--|

## Phase 1: Short Preflight

1. Verify a writable Git project and read `.syspilot/project.toml` if present.
   A confirmed Syspilot baseline blocks pristine Setup. Other Syspilot-like
   paths require a specific preserve/integrate/stop question only when found.
2. Verify that `.syspilot/setup-contract.md` is the only working-tree change.
   Automatically select the latest published SemVer tag when this record was
   entered without a tag; block only when tags cannot be queried. Verify the
   tag identifies exactly one full Core commit and record that SHA.
3. Create `setup/syspilot-<tag>` from the verified current `HEAD` without a
   separate approval. Open this record in the User's editor. Stop only for an
   existing branch, dirty precondition, or creation failure.
4. Identify the VS Code instance and profile hosting this session from its
   process ancestry, then read the extension list there. Reuse
   `enthali.jarvis-core >= 0.42.0`; if absent or older, include its purpose,
   identifier, Marketplace source, target instance/profile, and consent in the
   one Bootstrap confirmation below. Do not install before confirmation.
5. Reuse an installed `enthali.jarvis-flow`. If absent, include it in the same
   confirmation with default action `install`; refusal or install failure never
   blocks Bootstrap.
6. Read `jarvis.actors.folder` (default `.jarvis/actors`) and record every
   `actor.yaml` below it. Do not edit User or project Jarvis settings.
7. Discover `profiles/*/profile.toml` from the pinned Core tree. Validate each
   manifest's `schema_version`, `id`, `title`, `summary`, `entry`, and `card`.
   Accept an external local/repository profile only after the same validation
   and source-identity recording. Read each validated `profile.md` Card and
   present it in the confirmation. Propose `tool-dev`; retain `generic` and
   validated external profiles as explicit choices.
8. Record the tools actually offered by this ordinary session, including the
   callable tool names `jarvis_createActor` and `jarvis_listModels`; recognize
   `#jarvis_core_createActor` and `#jarvis_core_listModels` as Chat tool-picker
   labels, not callable names.

## Phase 2: One Bootstrap Confirmation

Present one plan in the User's editor with:

- the pinned Core tag/commit and detected target path;
- the automatic Setup branch;
- the missing/installed Jarvis Core state and, only when needed, explicit Core
  installation consent;
- Jarvis Flow `reuse` or default `install`;
- the available profiles and their `profile.md` Cards, with `tool-dev`
  proposed by default and the selected profile's recorded source;
- the concrete next Contract; and
- any unresolved conflict from the preflight.

Ask one confirmation. On confirmation, install consented extensions in the
identified host, require Core `>= 0.42.0`, and continue. Refusal blocks only the
affected required item; normal-path findings are not asked again.
Re-read the same host installation and the session's offered tools after every
installation. If Core was installed in this run and a needed Jarvis tool is
still unavailable, end the turn and ask for VS Code **Reload Window** with a
prompt to read and resume `.syspilot/setup-contract.md`. Resume with the
recorded before scan, then repeat the version and tool checks.

## Phase 3: Create Admin And Transfer

1. Inspect whether root `Admin` exists.
2. If Admin exists, show that disposition and ask once whether Bootstrap may use
   it. Refusal leaves `Current responsibility` with the initiating session,
   preserves every Admin file, and ends without a transfer or request. If Admin
   is absent, continue with a new Admin.
3. Record the target, pinned Core SHA, selected profile and source, next
   Contract, branch, and selected model plan if Admin is new. Set
   `Current responsibility` to `Admin`, append the handover log, and commit the
   record before creating Admin or publishing any continuation request.
4. For a new Admin, call `jarvis_listModels`, select the newest suitable Terra
   model (base `gpt-<ver>-terra` before `-pro`/`:batch` at equal version), or the
   recorded Sonnet fallback. Block only if no suitable model exists or the
   selection is ambiguous. Call
   `jarvis_createActor(..., model=...)` directly with the `Admin` name and
   continuation request as `initialMessage`.
   When `jarvis_listActors` is not offered, verify ordinary-chat
   `{ created: true, path }`, read back `<path>/actor.yaml`,
   `<path>/context.md`, and `.github/agents/Admin.agent.md`, and record
   `name: "Admin"` plus the selected model. When `jarvis_listActors` is
   actually offered, wait about five seconds and check at most three times. If
   Admin remains unlisted, end the turn and ask for VS Code **Reload Window**
   and chat confirmation; after confirmation, resume at that exact listing
   check and allow at most three more checks.
5. For a pre-existing Admin, send through an offered Actor-bound messaging tool
   if available. Otherwise ask once for permission to publish the continuation
   request. If consent is granted, publish one JSON file under
   `.jarvis/messages/inbox/` through a hidden `.tmp` file plus atomic `rename`,
   then read it back. If consent is refused, write no inbox file, preserve the
   committed transfer, and give the User the manual continuation prompt,
   record path, and refresh route. A `created: false` result is treated as
   pre-existing and never as proof of a queued request.
6. For a new Admin, pass the continuation request as `initialMessage` exactly
   once; do not write an inbox file. The request contains only: continuation purpose; target and
   `.syspilot/setup-contract.md` paths; selected profile, profile source, next
   Contract, and pinned Core SHA; and instructions to verify the committed
   authority, materialize `.syspilot/setup-admin-contract.md` from the recorded
   profile source, record acknowledgement, and continue. When Admin pre-existed,
   also instruct it to perform the deferred role-card self-check after the
   Admin role card is installed, preserving its memory.
7. Never edit `.jarvis/messages/delivery-paused.json`,
   `jarvis.actors.openSessionOnCreate`, or `jarvis.messages.deliveryMode`.
   Diagnose `inbox/` (and `archive/` when logging exists) without claiming
   delivery. Admin's committed acknowledgement is the continuation proof.
8. End without waiting. Tell the User to open the Admin chat, enable Jarvis tools
   there when needed, and continue from its inbox message.

## Failure And Resume

- Missing required host/tool/version leaves status `blocked` with an exact
  action; a model ambiguity or actor-verification failure is not hidden.
- Missing `jarvis_createActor` gives the tool-picker open-window guidance. For
  root Admin only, offer ACTORS `+` as a manual fallback with the exact `Admin`
  name and rendered Bootstrap summary. Require explicit name-by-name User
  confirmation, before-scan absence, and path readback; ambiguity, collision,
  or missing context blocks.
- An atomic publish failure leaves the committed Admin handoff unchanged and
  records the manual request path.
- Cleanup is Git-only: discard the Setup branch. Do not delete pre-existing or
  User-owned files or Actor paths.

## Evidence Summary

| Area | Result | Evidence or blocker |
|---|---|---|
| Prerequisites | pending | pending |
| Core source and Setup branch | pending | pending |
| Flight Profile | pending | pending |
| Jarvis Core instance and installation | pending | pending |
| Jarvis Flow | pending | pending |
| Jarvis tools and version | pending | pending |
| Actors folder scan before | pending | pending |
| Admin bootstrap model | pending | pending |
| Admin creation and request publish | pending | pending |
| Continuation receipt | pending | pending |
