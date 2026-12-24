# Pristine Syspilot Setup: Bootstrap

## Intent

**Intent:** Install Syspilot from the start prompt's source repository into this workspace and hand off profile installation to a root Admin Actor.<br>
**Oracle:** Bootstrap records, Setup branch, selected Flight Profile entry, and Admin handoff prompt are committed and reported.

## Setup Procedure

Materialize this file as `.syspilot/bootstrap.md` at the target project root.
The initiating Copilot session owns every Goal and records pre-handoff progress
here. `Admin Handoff` remains open in the committed record; report its outcome
in the initiating session without changing that record afterward.

Use the source repository from the start prompt and resolve the supplied tag,
or the latest published SemVer tag if none was supplied, to its full commit SHA.

Shipped Flight Profiles are under `profiles/<id>/` in the pinned Core source.
Profiles conform to the package interface in
`docs/syspilot/core/flight-profiles/flight_profiles.rst` in that source.

## Goals

| Goal | Oracle | Status |
|---|---|---|
| **Git Workspace** | Git is available; new repositories start on `main`. The User approves initialization of existing non-Git project files and, before committing changes, continuation with an existing `.syspilot/project.toml`. Uncommitted project changes, respecting `.gitignore`, are committed separately before Setup records. | open |
| **Setup Branch** | The current branch is `setup/syspilot-<tag>`. | open |
| **Jarvis Core and Jarvis Flow Installation** | `enthali.jarvis-core >= 0.42.0` and `enthali.jarvis-flow` are available in this VS Code profile; this session can list models and create Actors. | open |
| **User Selects Flight Profile** | The User selects one Flight Profile from the pinned Core source or an explicitly supplied external source. | open |
| **Admin Setup Contract** | The selected profile's `entry` is committed as `.syspilot/setup-admin-contract.md` on the Setup branch. | open |
| **Admin Handoff** | The handover and Setup Decision Records are committed. A new Admin is created through Jarvis with a listed Terra or Sonnet model and the initial prompt; for an approved existing Admin, the User receives that prompt. The creation path and model, manual handoff, or blocker are reported. | open |

## Handover log

| Date-Time | From | To | Note |
|---|---|---|---|
| pending | Initiator | Admin | Stage 2 continuation |

### Initial prompt

Use the User's language, or English if ambiguous, preserving paths and names.

> In `<project-root>`, verify the handover in `.syspilot/bootstrap.md` at
> `<handover-commit>`, then execute `.syspilot/setup-admin-contract.md`.

## Setup Decision Records

| Record | Value |
|---|---|
| Source repo | pending |
| Core tag & full SHA | pending |
| Setup branch | pending |
| Flight Profile | pending |
| Profile source | pending |
| Next Contract | `.syspilot/setup-admin-contract.md` (from the selected profile's `entry`) |
| Existing actors before | pending |
