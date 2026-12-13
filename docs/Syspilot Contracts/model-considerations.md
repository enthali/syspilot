# Model Considerations Process

This process applies the [Contract Documents](contract-documents.md) method and
has two parts. Part 1 (this document up to the template) defines the process
once. Part 2 is the slim runtime template at the end of this file; a refresh
starts as a copy of it and names this file in its `Process` header field.

This process keeps the model recommendation aligned with the actors' minimum
index requirements and the currently available models. It names no model in
this document: a recommendation ages with every price or offering change, the
required capability does not.

## Index

`Min Index` is the lowest Artificial Analysis Intelligence Index an actor's
model should have. Set by the User; changed only by the User.

| Actor | Min Index | Why |
|---|---:|---|
| Research | 55 | Open-ended investigation; lower for bounded lookups. |
| Architect | 55 | Specification boundaries and traceable links. |
| Admin | 50 | Broad-impact tooling and configuration. |
| Project Manager | 55 | Scoping, handoffs, User dialogue. |
| Quality | 50 | Independent review of specification, code and tests. |
| Technical Writer | 50 | User-facing prose with strict source fidelity. |
| Developer | 50 | Specification-driven implementation. |
| Tester | 50 | Requirement-based tests. |
| Subagents | 35 | Short, bounded helper runs. |

## Goal

The `model:` line of every `<actor>.agent.md` (root and worktree files) holds
the recommended model, and the User has confirmed it. Subagents have no agent
file; their model is set through `/subagents`. A refresh is due monthly and
when the GitHub Copilot model offering changes; the User's request starts it.

## Definitions

- **Min Index:** the Artificial Analysis Intelligence Index above which an
  actor's model is eligible, per the table above. It carries the margin for a
  lower effort, because `model:` cannot set an effort.
- **Index:** the headline Artificial Analysis Intelligence Index of a model at
  its highest effort, from the Free API route
  `https://artificialanalysis.ai/api/v2/language/models/free` (key in the
  `x-api-key` header, from the environment, never committed; see
  <https://artificialanalysis.ai/data-api/docs>) or the leaderboard page
  <https://artificialanalysis.ai/leaderboards/models>. The source used is
  recorded. A model without an index is not eligible. Artificial Analysis is
  attributed wherever its data is shown.
- **Offering:** the GitHub Copilot models the User can select, with their
  prices in AICs per million tokens, read from VS Code's cached model metadata
  (`state.vscdb` in `%APPDATA%\Code\User\globalStorage`, `ItemTable` key
  `chat.cachedLanguageModels.v2`, entries with `vendor` `copilot` and
  `isUserSelectable`). Deprecated models (named in the `tooltip` text) and
  unpriced models are not part of it.
- **Cost:** the price of an actor's observed token mix (uncached input, cache
  read, cache write, output) from the Contract statistics in the main checkout
  (git-ignored), list prices where an actor has no statistics.
- **Recommendation:** per actor the eligible model of the offering with the
  lowest cost; at equal cost the higher index. Quality's model comes from a
  different family than Architect's, Developer's and Tester's.
- **Decision:** the Recommendation table of a refresh, one row per actor.
- **Applied:** per agent file, the `model:` value before and after the write.

## Oracles

- Every actor has a Decision row; every row names a model of the offering with
  an index of at least its Min Index.
- No agent file changed before the User confirmed the Decision.
- Every Decision row has an Applied row for each of its agent files, and each
  After equals the Decision model. Before and After are read from the file,
  not from memory. A file left unwritten is listed with the reason.
- The agent files are git-ignored, so the Decision and Applied tables are the
  only record of the previous and the new model.

## Responsibility

The Project Manager opens and closes the Contract, Admin fills Decision and
Applied, the User confirms. There is no Quality review and no start gate. The
Contract is closed when every Decision row has its Applied rows or the User
declined it.

## Template (Part 2)

# Model Considerations Contract: {DATE}

**Status:** proposed | active | review | closed<br>
**Process:** docs/Syspilot Contracts/model-considerations.md. Read it first; its rules apply to this Contract.<br>
**Process owner:** Project Manager<br>
**Current responsibility:** Project Manager | Admin | User<br>
**Current blocker:** none | {decision or action currently needed}<br>
**Created:** {DATE}<br>

## Handover log

| Date | Actor | Notes |
|---|---|---|

## Decision

| Actor | Model | Index | Input | Output | Cache read | Cache write | Notes |
|---|---|---:|---|---|---|---|---|

## Applied

| Agent file | Before | After |
|---|---|---|
