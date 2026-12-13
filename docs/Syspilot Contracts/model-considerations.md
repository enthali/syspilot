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

## Refresh

The goal of a refresh is one result: the `model:` line of every
`<actor>.agent.md` (root and worktree files) holds the confirmed
recommendation. Everything else only serves that.

Run monthly and when the GitHub Copilot model offering changes. The Project
Manager opens the Contract, Admin runs the refresh, the User confirms, Admin
writes. There is no Quality review and no start gate: the User's request starts
the Contract. The agent files are git-ignored, so the Decision table is the
only record of the previous and the new model.

1. **Copilot models:** read the current GitHub Copilot models with their
   prices from VS Code's cached model metadata (`state.vscdb` in
   `%APPDATA%\Code\User\globalStorage`, `ItemTable` key
   `chat.cachedLanguageModels.v2`, entries with `vendor` `copilot` and
   `isUserSelectable`); prices are AICs per million tokens. Leave out
   deprecated models (named in the `tooltip` text) and unpriced models.
2. **Index:** read the Artificial Analysis Intelligence Index for those models,
   either from the Free API route `GET https://artificialanalysis.ai/api/v2/language/models/free`
   (key in the `x-api-key` header, taken from the environment and never
   committed; documentation: <https://artificialanalysis.ai/data-api/docs>) or
   from the leaderboard page <https://artificialanalysis.ai/leaderboards/models>.
   Record which way was used. A model without an index is not recommended.
   The index is taken at the model's highest effort, because `model:` cannot
   set an effort; the `Min Index` values carry the margin for lower effort.
   Attribute <https://artificialanalysis.ai/> wherever the data is shown.
3. **Recommendation:** for each actor pick the cheapest model whose index is at
   least its `Min Index`. Cost is the observed token mix of the actor from the
   Contract statistics once they exist, list prices until then. The statistics
   are git-ignored; read them in the main checkout.
4. **Quality** uses a model family that differs from the one chosen for
   Architect, Developer and Tester.
5. **Agreement and write:** Admin enters the recommendation in the Decision
   table and hands the Contract to the User; on the User's confirmation in the
   chat Admin writes it to the `model:` lines of the agent files. Without
   confirmation nothing changes. Subagents have no agent file; the confirmed
   model is set through `/subagents`.
6. **Applied:** Admin lists every agent file in the Applied table with the
   `model:` value before and after. Before is read before writing and After is
   read back after writing, both from the file, not from memory. A file that
   was deliberately not written is listed with the reason.
7. **Closure:** the Project Manager closes the Contract when every Decision row
   has at least one Applied row or the User declined it.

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
