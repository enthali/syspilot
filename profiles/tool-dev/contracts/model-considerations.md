# Model Considerations Contract

This Contract follows the [Contract Documents](contract-documents.md) method.
It keeps model recommendations aligned with actor minimum-index requirements
and the current GitHub Copilot offering. Refresh regularly, especially when
the offering changes.

## Definitions

- **Min Index:** Artificial Analysis Intelligence Index required for each
  actor. It is set or changed only by the User.

| Actor | Min Index | Why |
|---|---:|---|
| Research | 55 | Open-ended investigation; lower for bounded lookups. |
| Architect | 55 | Specification boundaries and traceable links. |
| Admin | 50 | Broad-impact tooling and configuration. |
| Project Manager | 55 | Scoping, handoffs, and User dialogue. |
| Quality | 50 | Independent review of specification, code, and tests. |
| Technical Writer | 50 | User-facing prose with strict source fidelity. |
| Developer | 50 | Specification-driven implementation. |
| Tester | 50 | Requirement-based tests. |
| Subagents | 30 | Short, bounded helper runs. |

- **Index:** recorded headline Artificial Analysis index at highest effort.
  A model without an index is ineligible; no API key is committed.
- **Offering:** User-selectable GitHub Copilot models and AIC prices per million
  tokens in VS Code; deprecated and unpriced models are excluded.
- **Cost:** observed token-mix cost from Contract statistics in the main
  checkout; use list prices when statistics are unavailable.
- **Recommendation:** lowest-cost eligible model per actor, higher index on
  ties. Quality uses a different family from Architect, Developer, and Tester.
- **Decision:** one Recommendation row per actor for the refresh.
- **Applied:** before/after `model:` values for git-ignored agent files.

## Template (Part 2)

# Model Considerations Contract: {DATE}

**Status:** proposed | active | review | closed<br>
**Definitions:** `docs/<Project name> Contracts/model-considerations.md`. Read it first; this Contract applies.<br>
**Contract owner:** Project Manager<br>
**Current responsibility:** Project Manager | Admin | User<br>
**Current blocker:** none | {decision or action currently needed}<br>
**Created:** {DATE}<br>

## Handover log

| Date-Time | From Actor | To Actor | Note |
|---|---|---|---|

## Intent

**Intent:** Keep every actor on the most cost-effective current GitHub Copilot option that meets its Min Index. Refresh regularly, especially when the offering changes.<br>
**Oracle:** Every actor's Decision model meets Min Index and cost rules (Quality uses a different family) and every `<actor>.agent.md` matches Applied and Decision.

## Goals

| Goal | Owner | Oracle | Checked by | Status |
|---|---|---|---|---|
| **Decision:** every actor has the eligible lowest-cost Recommendation with index and prices. | Admin | Each model meets Min Index and cost rules; Quality uses a different family. | User | open |
| **Agent files:** every `<actor>.agent.md` holds its Decision model and Applied records each edit; Subagents are set via `/subagents`. | Admin | Each `model:` line matches Applied and Decision. | User | open |

## Records

### Decision

| Actor | Model | Index | Input | Output | Cache read | Cache write | Notes |
|---|---|---:|---:|---:|---:|---:|---|

### Applied

| Agent file | Before | After |
|---|---|---|
