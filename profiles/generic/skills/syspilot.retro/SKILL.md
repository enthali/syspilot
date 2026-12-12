---
name: syspilot.retro
description: >
  One-round crew Retrospective for the Project Manager: dispatches one
  parallel message to all participating crew Actors, captures durable own-memory
  lessons, runs same-role peer sync across crews, and consolidates replies and
  cross-role rule proposals for the User. USE FOR: User-requested Retrospectives
  or after closing a batch of Changes.
requirements: [SYSP_REQ_PROFILE_TOOL_DEV_RETRO, SYSP_REQ_PROFILE_GENERIC_RETRO]
---

# Crew Retrospective

Run a Retrospective as the root `Project Manager` when the `User` requests one or after closing a batch of Changes.

## One-Round Dispatch

Send **one** `jarvis_sendMessage` whose `session` array lists all participating crew Actors (`<Role>@<Crew>`, for example `Architect@Crew1`, `Developer@Crew1`, ..., `Quality@Crew2`) across all participating `<Crews>` so every Actor runs in one parallel message round and no second `Project Manager` broadcast is needed.

## Reference Prompt (Two or More Crews)

Replace `<Changes>` with the reviewed Change names and `<Crews>` with the participating crews, and send this prompt in one `jarvis_sendMessage`:

> RETRO (Project Manager) after `<Changes>` across `<Crews>`. Please: (1) Record the lessons of these Changes in your `context.md` or `memory/` and commit them (durable items only, one concise line each; replace outdated entries rather than appending logs). (2) Peer sync with every same-role counterpart across the other participating crew(s) (`K - 1` counterparts when `K >= 2` crews participate, for example `Quality@Crew1` <-> `Quality@Crew2`): immediately after step (1) (even if you had no own-memory edit), send one `jarvis_sendMessage` to all `K - 1` counterparts with your current-Retro lessons/commit (or `no new lessons`) and any contradictions spotted; end your turn without polling if any counterpart message has not arrived yet; once all `K - 1` counterpart messages have arrived, read their post-step-(1) memories read-only (`git pull --no-rebase` first when shared Git is used) and reconcile missing durable peer lessons or reported contradictions in only your own `context.md` / `memory/` (persisting any own-memory change; send a direct note if a newly arrived peer lesson contradicts settled state; only the owner modifies its own memory). (3) Only after step (2) completes across all `K - 1` counterparts, reply to me briefly (at most 4 sentences): reconciled durable lessons, open contradictions if any, and proposals for cross-role rules (name them only; implementing them would be a Process Change). No handoff and no Contract change needed.

Include the applicable memory-persistence discipline from the section below in the message when Actors share a versioned memory repository.

## Single-Crew Variant

When only one crew participates, address all Actors of that crew in one `jarvis_sendMessage` and **omit step (2)** (same-role peer sync); keep steps (1) and (3).

## Memory Persistence Discipline

- **Shared Git memory repository (for example an external `actor-context` repo):** Instruct Actors to run `git pull --no-rebase` before reading or editing, stage only their own Actor directory (`git add -- "<own Actor directory>"`, never bare `git add -A` or `git add .`) so newly created `memory/` files are included while excluding other Actors' modified, staged, or untracked files, commit path-scoped (`git commit --only -m "..." -- "<own Actor directory>"`), and `git push` immediately (retrying `git pull --no-rebase` and `git push` if rejected by a concurrent push).
- **Unversioned local Actor folder (for example the default ignored `.jarvis/actors/` directory):** Actors omit Git commands (omit "and commit them" in step (1) and `git pull` in step (2)) and update only their own Actor directory in place.

## Outcome Locations And Consolidation

- **Role-specific lessons and peer-reconciled updates** live only in each Actor's own `context.md` or `memory/`, never in repository source or Contract files.
- **Consolidation:** `Project Manager` collects the replies, merges duplicate lessons, and presents the consolidated lessons, any open contradictions, and any cross-role rule proposals to the `User`.
- **Binding rules boundary:** Cross-role rules become binding only through a separate Process Change Contract, never through chat agreement or a Retrospective reply alone.
