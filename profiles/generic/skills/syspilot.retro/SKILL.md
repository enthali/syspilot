---
name: syspilot.retro
description: >
  One-round crew Retrospective for the Project Manager: dispatches one
  parallel message to root Admin and participating crew Actors, captures durable
  own-memory lessons, reconciles peers across crews, consolidates replies for
  the User, and dispatches compaction to idle recipient sessions after the Retro.
  USE FOR: User-requested Retrospectives or after closing a batch of Changes.
requirements: [REQ_TD_PROFILE_TOOL_DEV_RETRO, REQ_GEN_PROFILE_GENERIC_RETRO]
---

# Crew Retrospective

Run a Retrospective as the root `Project Manager` when the `User` requests one or after closing a batch of Changes.

## One-Round Dispatch

Determine the participating `<Crews>` and retain the exact recipient set for the whole Retro. Send **one** `jarvis_sendMessage` whose `session` array lists root `Admin@` and all participating crew Actors (`<Role>@<Crew>`, for example `Architect@Crew1`, `Admin@Crew1`, ..., `Quality@Crew2`). Do not include the dispatching Project Manager. Every recipient runs in one parallel message round; no second Project Manager broadcast is needed.

## Reference Prompt

Replace `<Changes>` with the reviewed Change names and `<Crews>` with the participating crews, and send this prompt in one `jarvis_sendMessage`:

> RETRO (Project Manager) after `<Changes>` across `<Crews>`. Please: (1) Record the lessons of these Changes in your `context.md` or `memory/` and commit them (durable items only, one concise line each; replace outdated entries rather than appending logs). (2) Form your counterpart set: root `Admin@` exchanges with every participating crew Admin; each crew Admin exchanges with root `Admin@` and every other participating crew Admin; every other crew Actor exchanges with every same-role Actor on the other participating crews. Omit step (2) only if your counterpart set is empty. Immediately after step (1), even when you made no memory edit, send one `jarvis_sendMessage` to your entire counterpart set with your current-Retro lessons/commit (or `no new lessons`), any outdated or contradictory entries spotted, and any newly created or modified private skills (including content-only edits whose `## Actor-Skills` line did not change). End your turn without polling if any current-Retro counterpart message has not arrived. Once messages from every counterpart have arrived, read their post-step-(1) memories read-only (`git pull --no-rebase` first when shared Git is used), compare their `## Actor-Skills` entries and reported skill changes without reading unchanged skills in full, and reconcile missing durable lessons or reported contradictions in only your own `context.md` / `memory/`, persisting any own-memory change. For any private skill reported in step (2): (a) **Promotion (announcing Actor owns the outcome)** — the Actor that announced the skill always sends **one terminal outcome** via `jarvis_sendMessage` to its counterparts before waiting on any other outcome: if it is the unique authorized writer and promotes `<actors-folder>/skills/<name>/` (in shared Git, a separate commit/push strictly for `<actors-folder>/skills/<name>/`, keeping own-directory memory commits strictly scoped to your own folder; in an unversioned local folder, updating `<actors-folder>/skills/<name>/` in place), send `published` with the pushed commit SHA (shared Git, only after push succeeds) or updated content/hash (local); otherwise (missing write authorization, same-name collision where multiple peers announce `<name>`, failed push, or not warranted for sharing), send `pending: <reason>` without writing on missing authorization or collision and without reporting publication on failed push, and flag promotion blockers in your Retro reply. (b) **Adoption** — wait without polling only for terminal outcomes owed by Actors that announced a candidate skill; once an outcome arrives, on `pending: <reason>` do not link and report it in your Retro reply; on `published`, verify the reconciled revision at `<actors-folder>/skills/<name>/` before linking it only from your own `context.md` (never copy per actor or edit another Actor's files): in shared Git, run `git pull --no-rebase` and verify against the upstream tracking ref (`@{u}`) that the reported commit SHA is an ancestor of `@{u}` and `@{u}:<actors-folder>/skills/<name>/` holds the reconciled content (local checkout files or local history alone do not prove publication after a failed push); in an unversioned local folder, confirm the file matches the reported updated content/hash. If verification fails or only an older copy exists upstream/locally, leave adoption pending and report it in your Retro reply. Send a direct note if a newly arrived peer lesson contradicts settled state; only the owner modifies its own memory. (3) Only after step (2) completes for every counterpart, or is omitted, reply to me briefly (at most 4 sentences): reconciled durable lessons, open contradictions, pending/unauthorized/colliding skill promotions or adoptions if any, and proposals for cross-role rules (name them only; implementing them would be a Process Change). No handoff and no Contract change needed.

Include the applicable memory-persistence discipline from the section below in the message when Actors share a versioned memory repository.

## Single-Crew Variant

When only one crew participates, still include root `Admin@` in the same dispatch. Root Admin and that crew's Admin exchange and reconcile with each other; other crew Actors have no same-role counterpart and omit step (2).

## Memory Persistence Discipline

- **Shared Git memory repository (for example an external `actor-context` repo):** Instruct Actors to run `git pull --no-rebase` before reading or editing, stage only their own Actor directory (`git add -- "<own Actor directory>"`, never bare `git add -A` or `git add .`) so newly created `memory/` files are included while excluding other Actors' modified, staged, or untracked files, commit path-scoped (`git commit --only -m "..." -- "<own Actor directory>"`), and `git push` immediately (retrying `git pull --no-rebase` and `git push` if rejected by a concurrent push). Only the unique authorized writer promoting a shared skill uses a separate path-scoped `git add`/`git commit --only`/`git push` strictly for `<actors-folder>/skills/<name>/`.
- **Unversioned local Actor folder (for example the default ignored `.jarvis/actors/` directory):** Actors omit Git commands (omit "and commit them" in step (1) and `git pull` in step (2)) and update only their own Actor directory in place (except the unique authorized writer updating `<actors-folder>/skills/<name>/` for a shared skill promotion).

## Outcome Locations And Consolidation

- **Role-specific lessons and peer-reconciled updates** live only in each Actor's own `context.md` or `memory/`, never in repository source or Contract files.
- **Consolidation:** `Project Manager` collects the replies, merges duplicate lessons, and presents the consolidated lessons, any open contradictions, and any cross-role rule proposals to the `User`.
- **Binding rules boundary:** Cross-role rules become binding only through a separate Process Change Contract, never through chat agreement or a Retrospective reply alone.

## Post-Retro Compaction Dispatch

After final replies from every recipient have arrived and consolidation is complete, dispatch only to the retained recipients' existing sessions, including root Admin and excluding the Project Manager:

1. Use `list_sessions` to identify each Actor's unique existing session in the expected workspace and working directory. Do not guess among ambiguous matches, look up nested chats, or create or unarchive sessions. Report unresolved targets.
2. Once the listing shows a recipient's session is idle, pass its returned `session` identifier unchanged to native `send_message` with the literal message `/compact` and queued delivery; never steer. Defer non-idle sessions.
3. Report dispatch failures and deferred recipients. Describe successful sends as dispatched or queued, not as completed compaction: the idle listing is a snapshot and dispatch does not prove execution.
