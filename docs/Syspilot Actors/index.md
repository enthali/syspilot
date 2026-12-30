# Syspilot Actors

Actor definitions for Syspilot. Each file describes one actor's identity, guardrails, and operational facts.

## Actor Model

Every Syspilot actor inherits memory, messaging, escalation, and culture from the Jarvis Actor Kernel. Syspilot adds the method-specific role: a public role card defines the actor's domain, responsibilities, character, and perspective, and each actor's starter `context.md` carries the role-specific authority paths defined in Tool Development Actor Memory Seeds (`profiles/tool-dev/seeds/index.md`).

Processes assign artifact ownership, and each Contract Document records current responsibility. Actors use that current state to decide what must become true; Syspilot does not prescribe an actor sequence or duplicate kernel behavior in role-specific workflow prose.

## Roster

The root Actors `Project Manager` and `Admin` run in the main checkout, and `Research@Lab` runs in the `Lab` worktree. The other six Actors run in the default worktree crew `Crew1` and are addressed `Role@Crew1`; the Admin role card serves both the root `Admin` and `Admin@Crew1`.

| Actor | Domain |
|---|---|
| [Project Manager](Project%20Manager.md) | Strategy, intake, portfolio management |
| [Architect](Architect.md) | Technical architecture, design guidelines |
| [Developer](Developer.md) | Implementation, unit testing |
| [Tester](Tester.md) | Adversarial testing |
| [Quality](Quality.md) | Quality review |
| [Research](Research.md) | Investigation, technical due diligence |
| [Technical Writer](Technical%20Writer.md) | User-facing product documentation |
| [Admin](Admin.md) | Tools, repository infrastructure, process change |

```{toctree}
:hidden:

Project Manager
Architect
Developer
Tester
Quality
Research
Technical Writer
Admin
```
