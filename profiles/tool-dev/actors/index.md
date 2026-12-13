# Tool Development Actors

Neutral cards for the profile's eight persistent roles. Setup copies them into an adopting project's Actors folder, `docs/<Project name> Actors/`, named after the project, where the project owns and adapts them. This file is not installed; Setup generates the target registry.

Each card here is identical to its counterpart in `docs/Syspilot Actors/` after line-ending normalization, unless the table below declares a deviation with its reason. A test fails on an undeclared difference and on a declared deviation whose cards do not differ.

## Deviations

| Card | Reason |
|---|---|
| Admin | Publication uses the adopting project's release branch rather than Syspilot's `main`. |
| Project Manager | Crew branching and Release closure use the adopting project's branch names and distinguish single-branch closure. |
| Technical Writer | The adopting project sets the release-notes path and maintains only its selected profile when it adopts profile-delivered content. Model-recommendation maintenance applies through the project's Model Considerations Contract when installed. |

## Roster

The eight cards serve nine instances at Setup: root `Project Manager`,
`Research`, and `Admin`, plus `Architect@Crew1`, `Admin@Crew1`,
`Developer@Crew1`, `Technical Writer@Crew1`, `Tester@Crew1`, and `Quality@Crew1`.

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
