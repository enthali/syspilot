# Model Considerations Contract: 2026-12-14

**Status:** closed<br>
**Process:** docs/Syspilot Contracts/model-considerations.md. Read it first; its rules apply to this Contract.<br>
**Process owner:** Project Manager<br>
**Current responsibility:** Project Manager<br>
**Current blocker:** none<br>
**Created:** 2026-12-14<br>

## Handover log

| Date | Actor | Notes |
|---|---|---|
| 2026-12-14 | Project Manager | Contract opened on branch `model-considerations-2026-12-14` (Crew2), responsibility to Admin. |
| 2026-12-14 | Admin@Crew2 | Populated `Decision` from the `2026-12-14` VS Code Copilot offering (`20` active models), Artificial Analysis headline Intelligence Index v5.0.2 scores, and `7` main-checkout Contract statistics files (`0` `.agent.md` files modified); presented to User for `Decision` acceptance. |
| 2026-12-14 | User | Accepted `Decision` table as recommended and instructed to update the `15` active Jarvis actor files and remove the `5` obsolete pre-crew root files; responsibility to Admin. |
| 2026-12-14 | Admin@Crew2 | Read `Before` from all `21` `.agent.md` files on disk, wrote confirmed `Decision` `model:` lines to all `15` active Jarvis actor files across root, `Crew1`, `Crew2`, and `Lab`, removed the `5` obsolete pre-crew root files (`Architect`, `Developer`, `Quality`, `Technical Writer`, `Tester`), left retired `Release.agent.md` unwritten, read `After` back from disk into `Applied`, and presented to User for final acceptance of `Applied` and `Agent files`. |
| 2026-12-14 | User | Accepted `Applied` and `Agent files` for closure; all three Contract goals reached and accepted. |
| 2026-12-14 | Admin@Crew2 | Handed Contract to `Project Manager` for closure. |
| 2026-12-14 | Project Manager | Verified the `model:` lines by read-back (15 written, `Release.agent.md` unset), closed the Contract. Process findings: (1) the Admin found Offering, Index and statistics from the definitions alone; none of the six findings of the first refresh recurred. (2) A removed or retired agent file has no `After` value; Admin listed it with the reason, the template does not name this case. (3) `Release.agent.md` is a retired role and remains on disk. |

## Goals

The Contract is closed when every goal is reached and the User has accepted it.

| Goal | Owner | Oracle | Checked by |
|---|---|---|---|
| **Decision:** the Decision table holds, for every actor, the Recommendation with its index and prices. | Admin | Per actor: the model, the index against the Min Index, the cost, and for Quality the family. | User |
| **Applied:** the Applied table lists every agent file with the `model:` value before and after, read from the file; a file left unwritten is listed with the reason. | Admin | Per agent file: the before and after values against the Decision. | User |
| **Agent files:** the `model:` line of every `<actor>.agent.md` (root and worktree files) holds the Decision model, and nothing was written before the User accepted the Decision. Subagents have no agent file; their model is set through `/subagents`. | Admin | The `model:` lines in the agent files. | User |

## Records

### Decision

Sources (`2026-12-14`):
- **Index:** headline Intelligence Index v5.0.2 at highest effort from [Artificial Analysis](https://artificialanalysis.ai/) (`https://artificialanalysis.ai/leaderboards/models` and per-model pages `https://artificialanalysis.ai/models/<slug>`, read `2026-12-14`; no API key used). All Intelligence Index figures below are attributed to [Artificial Analysis](https://artificialanalysis.ai/).
- **Offering:** VS Code cached model metadata (`%APPDATA%\Code\User\globalStorage\state.vscdb`, `ItemTable` key `chat.cachedLanguageModels.v2`, `vendor: "copilot"`, `isUserSelectable: true`, priced, non-deprecated on `2026-12-14`; prices in AICs per `1M` tokens). Of `31` `copilot` entries, `5` non-selectable (`gpt-4o-mini`, `4` utility/dictation models), `1` unpriced (`auto`), and `5` deprecated (`claude-haiku-4.5`, `gemini-3.8-flash`, `gemini-4-argon`, `kimi-k3`, `mai-code-1.1-flash`) are excluded. Of the `20` active Offering models, `5` have no Artificial Analysis headline index (`claude-sonnet-5`, `gpt-5.3-codex`, `gpt-5.6-sol`, `mai-code-2`, `mai-code-2-flash`) and are ineligible, leaving `15` indexed Offering models (`gpt-5.6-luna` `24`, `gpt-6-luna` `28`, `claude-haiku-5.5` `37`, `gpt-6-sol` `44`, `gpt-6.1-terra` `51`, `gemini-4-hydrogen` `54`, `gpt-6.1-sol` `55`, `claude-sonnet-5.5` `55`, `gpt-6.2-sol` `57`, `gpt-6-astra` `57`, `claude-opus-5.5` `59`, `gemini-4-carbon` `60` [doubled to `400/2000/20/0`], `gemini-4-neon` `62`, `gpt-6.2-astra` `62`, `gpt-6.3-astra` `64` [new]).
- **Cost:** observed per-role token mix (`uncached_input = input_tokens - cache_read - cache_write`, `cache_read`, `cache_write`, `output_tokens`) aggregated across all `7` Contract statistics files in the main checkout (`C:\workspace\syspilot\.syspilot\stats\*-stat.md`), or list prices (`Input / Output / Cache read / Cache write` in AICs per `1M` tokens) where an actor has no statistics.

| Actor | Model | Index | Input | Output | Cache read | Cache write | Notes |
|---|---|---:|---|---|---|---|---|
| Research | `gpt-6.2-sol` | 57 | 200 | 1000 | 10 | 250 | Min Index `55` (`57.3 >= 55`, [Artificial Analysis](https://artificialanalysis.ai/)); OpenAI; list prices (no stats in main checkout); ties `claude-sonnet-5.5` (`54.7 -> 55`) and `gpt-6.1-sol` (`54.7 -> 55`) on list rates, wins on higher index. |
| Architect | `gpt-6.2-sol` | 57 | 200 | 1000 | 10 | 250 | Min Index `55` (`57.3 >= 55`, [Artificial Analysis](https://artificialanalysis.ai/)); OpenAI; observed mix cost `21.50 AIC/1M` (`3 007.6 AIC` across `6` contracts, `139.9M` tokens); ties `claude-sonnet-5.5` on cost, wins on higher index. |
| Admin | `gpt-6.1-terra` | 51 | 100 | 500 | 5 | 125 | Min Index `50` (`51.4 >= 50`, [Artificial Analysis](https://artificialanalysis.ai/)); OpenAI; observed mix cost `16.74 AIC/1M` (`336.5 AIC` across `4` contracts, `20.1M` tokens); lowest cost above Min Index. |
| Project Manager | `gpt-6.2-sol` | 57 | 200 | 1000 | 10 | 250 | Min Index `55` (`57.3 >= 55`, [Artificial Analysis](https://artificialanalysis.ai/)); OpenAI; observed mix cost `28.40 AIC/1M` (`3 087.2 AIC` across `7` contracts, `108.7M` tokens); ties `claude-sonnet-5.5` on cost, wins on higher index. |
| Quality | `gemini-4-hydrogen` | 54 | 150 | 750 | 7.5 | 0 | Min Index `50` (`54.1 >= 50`, [Artificial Analysis](https://artificialanalysis.ai/)); Google Gemini family (differs from OpenAI family of `Architect`, `Developer`, `Tester`); observed mix cost `9.23 AIC/1M` at `cacheWriteCost = 0`, or `13.96 AIC/1M` billing historical cache-write tokens as uncached input (`570.8` / `863.2 AIC` across `7` contracts, `61.9M` tokens). |
| Technical Writer | `gpt-6.1-terra` | 51 | 100 | 500 | 5 | 125 | Min Index `50` (`51.4 >= 50`, [Artificial Analysis](https://artificialanalysis.ai/)); OpenAI; observed mix cost `10.34 AIC/1M` (`787.8 AIC` across `7` contracts, `76.2M` tokens); lowest cost above Min Index. |
| Developer | `gpt-6.1-terra` | 51 | 100 | 500 | 5 | 125 | Min Index `50` (`51.4 >= 50`, [Artificial Analysis](https://artificialanalysis.ai/)); OpenAI; observed mix cost `7.47 AIC/1M` (`1 701.7 AIC` across `6` contracts, `227.7M` tokens); lowest cost above Min Index. |
| Tester | `gpt-6.1-terra` | 51 | 100 | 500 | 5 | 125 | Min Index `50` (`51.4 >= 50`, [Artificial Analysis](https://artificialanalysis.ai/)); OpenAI; observed mix cost `9.13 AIC/1M` (`1 031.2 AIC` across `6` contracts, `112.9M` tokens); lowest cost above Min Index. |
| Subagents | `claude-haiku-5.5` | 37 | 10 | 50 | 1 | 12.5 | Min Index `35` (`36.5 >= 35`, [Artificial Analysis](https://artificialanalysis.ai/)); Anthropic; list prices (no separate subagent token split in stats); configured via `/subagents` (no `.agent.md` file). |

### Applied

| Agent file | Before | After |
|---|---|---|
| `syspilot/.github/agents/Admin.agent.md` | `(unset)` | `gpt-6.1-terra` |
| `syspilot/.github/agents/Project Manager.agent.md` | `(unset)` | `gpt-6.2-sol` |
| `syspilot.worktrees/Crew1/.github/agents/Admin@Crew1.agent.md` | `(unset)` | `gpt-6.1-terra` |
| `syspilot.worktrees/Crew1/.github/agents/Architect@Crew1.agent.md` | `(unset)` | `gpt-6.2-sol` |
| `syspilot.worktrees/Crew1/.github/agents/Developer@Crew1.agent.md` | `(unset)` | `gpt-6.1-terra` |
| `syspilot.worktrees/Crew1/.github/agents/Quality@Crew1.agent.md` | `(unset)` | `gemini-4-hydrogen` |
| `syspilot.worktrees/Crew1/.github/agents/Technical Writer@Crew1.agent.md` | `(unset)` | `gpt-6.1-terra` |
| `syspilot.worktrees/Crew1/.github/agents/Tester@Crew1.agent.md` | `(unset)` | `gpt-6.1-terra` |
| `syspilot.worktrees/Crew2/.github/agents/Admin@Crew2.agent.md` | `(unset)` | `gpt-6.1-terra` |
| `syspilot.worktrees/Crew2/.github/agents/Architect@Crew2.agent.md` | `(unset)` | `gpt-6.2-sol` |
| `syspilot.worktrees/Crew2/.github/agents/Developer@Crew2.agent.md` | `(unset)` | `gpt-6.1-terra` |
| `syspilot.worktrees/Crew2/.github/agents/Quality@Crew2.agent.md` | `(unset)` | `gemini-4-hydrogen` |
| `syspilot.worktrees/Crew2/.github/agents/Technical Writer@Crew2.agent.md` | `(unset)` | `gpt-6.1-terra` |
| `syspilot.worktrees/Crew2/.github/agents/Tester@Crew2.agent.md` | `(unset)` | `gpt-6.1-terra` |
| `syspilot.worktrees/Lab/.github/agents/Research@Lab.agent.md` | `(unset)` | `gpt-6.2-sol` |
| `syspilot/.github/agents/Release.agent.md` | `(unset)` | `(unset) — unwritten: retired Release role, not in Decision or Jarvis actors` |
| `syspilot/.github/agents/Architect.agent.md` | `(unset)` | `(removed — unwritten: obsolete pre-crew root file removed per User instruction)` |
| `syspilot/.github/agents/Developer.agent.md` | `(unset)` | `(removed — unwritten: obsolete pre-crew root file removed per User instruction)` |
| `syspilot/.github/agents/Quality.agent.md` | `(unset)` | `(removed — unwritten: obsolete pre-crew root file removed per User instruction)` |
| `syspilot/.github/agents/Technical Writer.agent.md` | `(unset)` | `(removed — unwritten: obsolete pre-crew root file removed per User instruction)` |
| `syspilot/.github/agents/Tester.agent.md` | `(unset)` | `(removed — unwritten: obsolete pre-crew root file removed per User instruction)` |

`Subagents` has no `.agent.md` file; its accepted `Decision` model (`claude-haiku-5.5`) is configured via `/subagents`.
