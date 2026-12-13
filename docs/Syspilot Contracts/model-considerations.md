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

## Definitions

- **Min Index:** the Artificial Analysis Intelligence Index above which an
  actor's model is eligible, per the table above. It carries the margin for a
  medium  effort.
- **Index:** the headline Intelligence Index of a model at its highest effort,
  from [Artificial Analysis](https://artificialanalysis.ai/). The source used
  is recorded. A model without an index is not eligible. Artificial Analysis
  is attributed wherever its data is shown. An API key is never committed.
- **Offering:** the GitHub Copilot models the User can select in VS Code, with
  their prices in AICs per million tokens. Deprecated and unpriced models are
  not part of it.
- **Cost:** the price of an actor's observed token mix (uncached input, cache
  read, cache write, output) from the Contract statistics in the main checkout
  (git-ignored), list prices where an actor has no statistics.
- **Recommendation:** per actor the eligible model of the offering with the
  lowest cost; at equal cost the higher index. Quality's model comes from a
  different family than Architect's, Developer's and Tester's.
- **Decision:** the Recommendation table of a refresh, one row per actor.
- **Applied:** per agent file, the `model:` value before and after the write.

## Goals

A refresh is due monthly and when the GitHub Copilot model offering changes;
the User's request starts it. The Contract is closed when every goal is
reached.

| Goal | Oracle |
|---|---|
| **Decision:** the Decision table holds, for every actor, the Recommendation with its index and prices. | User reviews, per actor, the model, the index against the Min Index, the cost, and for Quality the family. |
| **Applied:** the Applied table lists every agent file with the `model:` value before and after, read from the file; a file left unwritten is listed with the reason. | User reviews, per agent file, the before and after values against the Decision. |
| **Agent files:** the `model:` line of every `<actor>.agent.md` (root and worktree files) holds the Decision model, and nothing was written before the User accepted the Decision. Subagents have no agent file; their model is set through `/subagents`. | User reviews the `model:` lines in the agent files. |

The agent files are git-ignored, so the Decision and Applied tables are the
only record of the previous and the new model.

## Responsibility

The Project Manager opens and closes the Contract, Admin fills Decision and
Applied and writes the agent files, the User is the oracle of every goal.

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
