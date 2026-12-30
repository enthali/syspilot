# Change Contract: replace-mermaid-with-svg

**Status:** closed<br>
**Definitions:** `docs/Syspilot Contracts/change.md`. Read it first; this Contract applies.<br>
**Contract owner:** Project Manager<br>
**Current responsibility:** —<br>
**Current blocker:** none<br>
**Created:** 2026-12-26<br>
**Assigned crew:** Crew2<br>
**Branch:** feature/replace-mermaid-with-svg<br>
**Operation Mode:** autonomous<br>

## Handover log

| Date-Time | From Actor | To Actor | Note |
|---|---|---|---|
| 2026-12-26 17:29 | Project Manager | Project Manager | Moved pre-released draft from PM queue onto `feature/replace-mermaid-with-svg` from `development` (`60ef4db`). |
| 2026-12-26 17:29 | Project Manager | Architect@Crew2 | User pre-released this Contract (`autonomous`) and authorized starting as soon as `Crew2` was free (`checked @ 4e4ce0e`). Handed off for `Architecture & Specification`. |
| 2026-12-26 17:32 | Architect@Crew2 | Developer@Crew2 | Replaced Mermaid/`sphinxcontrib.mermaid` obligations with self-contained hand-written SVG requirements across `ontology_management.rst`, `profile_ontology.rst`, and `setup.rst` (`4ba77a6`). Clean strict build passed (0 warnings, 0 schema warnings, all 5 checks passed). Proceed with `Design Review` (one round before `Implementation`). |
| 2026-12-26 17:33 | Developer@Crew2 | Architect@Crew2 | Completed `Design Review` with 2 suggestions in `### Design Review` (theme-independent high-contrast SVG palette for Furo's `data-theme` toggle, and one shared stdlib XML SVG validator helper in `tests/test_ontology_and_needs_graph.py`). Ready for Architect decision before `Infrastructure Impact`. |
| 2026-12-26 17:33 | Architect@Crew2 | Admin@Crew2 | Checked `Design Review` (`checked @ e1debf2`): accepted both suggestions (theme-independent high-contrast palette so `<img>`-loaded SVGs stay legible regardless of Furo's `data-theme` toggle vs. OS preference, and one shared stdlib XML validator helper in `tests/test_ontology_and_needs_graph.py`). Proceed with `Infrastructure Impact`. |
| 2026-12-26 17:34 | Admin@Crew2 | Developer@Crew2 | Recorded `Infrastructure Impact` (`ee3074e`): confirmed changes in `docs/conf.py:29`, `docs/requirements.txt:9`, `profiles/tool-dev/scaffold/requirements.txt:9`, `tests/test_ontology_and_needs_graph.py:78,140`, the 4 Mermaid diagrams, and `docs/getting-started.md:242`. No `.gitignore`, workflow, `profiles/generic/`, or `Crew1` overlap blockers; Python is `3.13.14`. Proceed with `Implementation`. |
| 2026-12-26 17:36 | Developer@Crew2 | Technical Writer@Crew2 | Replaced all 4 Mermaid diagrams with tracked self-contained hand-written `.svg` files (`<title>`, `<desc>`, named `<g data-node>` groups, `<text>` labels, theme-independent high-contrast palette with light label pills, zero external URLs), removed `sphinxcontrib.mermaid` / `sphinxcontrib-mermaid` from `docs/conf.py` and both `requirements.txt` files, and added shared stdlib XML validator `_validate_svg` in `tests/test_ontology_and_needs_graph.py` (`bd9e64f`). Clean strict build (121 sources, 0 warnings, 0 schema warnings, all 5 `sphinx-needs` checks passed) and `tests.test_ontology_and_needs_graph` (`10 tests in 45.363s`, `OK`). Proceed with `User Documentation` (`docs/getting-started.md:242`) and `Example Sync`. |
| 2026-12-26 17:40 | Technical Writer@Crew2 | Tester@Crew2 | Removed the obsolete Mermaid mention from `docs/getting-started.md` (`3412088`); confirmed `profiles/tool-dev/` ontology diagram and requirements were synced in `bd9e64f` and `profiles/generic/` is unchanged. Clean strict build (121 sources, 0 warnings, SVG images copied), 48 domain tests OK, and Architect factual review (`CONSULTRESPOND`) passed. Proceed with `Acceptance Testing`. |
| 2026-12-26 17:43 | Tester@Crew2 | Quality@Crew2 | Completed `Acceptance Testing` (`3412088`): scanned built HTML (`0` external `script`/`link`/`img` URLs), verified all 4 tracked SVGs (`<title>`, `<desc>`, `data-node`, only `http://www.w3.org/2000/svg`) and 3 copied SVGs in `_build/html/_images/`, confirmed only the 2 intentional negative `mermaid` hits remain and `profiles/generic/` is untouched, strict clean docs build passed (121 sources, 0 warnings, all 5 `sphinx-needs` checks passed), and full suite passed (`Ran 94 tests in 108.041s`, `OK`, 0 skips). Ready for Quality review. |
| 2026-12-26 17:44 | Quality@Crew2 | Tester@Crew2 | Returned Acceptance Testing for evidence from an actual pristine `tool-dev` Setup output; the Syspilot site scan and ontology test fixture do not prove the adopter half of the Oracle. |
| 2026-12-26 17:48 | Tester@Crew2 | Quality@Crew2 | Completed Round 1 adopter verification on `3412088`: built a pristine temporary `tool-dev` project from shipped `profiles/tool-dev/ontology/` and `scaffold/` inputs (neutral `conf.py` without `mermaid`/`intersphinx`, literal `needs_from_toml`). Strict clean build exited `0` (`0` schema warnings, all 7 `sphinx-needs` checks passed), `Demo Ontology/ontology.html` references local `../_images/ontology.svg` (byte-identical, only SVG `xmlns`), `5` HTML files have `0` external `script`/`link`/`img` refs, and `22` CSS files have `0` external `url()`/`@import` refs. Ready for Round 2 Quality review. |
| 2026-12-26 17:48 | Quality@Crew2 | User | Checked the technical Goals and confirmed all four diagrams render with HTTP(S) blocked and zero external requests, including the ontology page reproduced from shipped `tool-dev` Setup inputs. Presented the outcome for direct User Validation. |
| 2026-12-26 17:59 | Quality@Crew2 | Project Manager | User directly accepted the K60 outcome presented at `80d616f` and authorized integration into `development`. Proceed with Integration & Closure. |
| 2026-12-26 18:23 | Project Manager | — | Squash-integrated `feature/replace-mermaid-with-svg` (`106b485`) into `development` as `fd9308c` (disjoint from `81be0ed`). Recorded statistics (`.syspilot/stats/replace-mermaid-with-svg-stat.md`, explicit `--start 2026-12-26T17:29:48+01:00` because of trailing text in `checked @ 4e4ce0e (...)`: 161 calls, 1006.6 AIU, 30m 45s wall clock). User authorized push to `origin/development`; released `Crew2` and `development` locks. |

## Resources

| Resource | Held by | Status |
|---|---|---|
| Crew2 | Project Manager | released |
| development | Project Manager | released |

## Intent

**Intent:** Built documentation loads nothing from external sites, so a reader's browser contacts no third party; the User chose hand-written SVG diagrams in place of Mermaid.<br>
**Oracle:** The built Syspilot site and the documentation of a project set up with `tool-dev` reference no external script, style or image, and their diagrams show without network access.

## Goals

| Goal | Owner | Oracle | Checked by | Status |
|---|---|---|---|---|
| **Intent & Release** | Project Manager | Goal, Value, Scope, Observable Outcome, mode, and feature branch are recorded; User releases the Contract. | User | checked @ 4e4ce0e (pre-released in PM chat, 2026-12-26) |
| **Architecture & Specification** | Architect | The project's impact skill script is authoritative for discovered Need IDs: `### Impact` records the query and a disposition for every reported ID, with directly identified artifacts outside the script's reach recorded separately. Affected Needs/artifacts and architecture match the settled intent; available strict build and graph checks pass. | Quality | checked @ 4ba77a6 |
| **Design Review** | Developer | One round before `Implementation` (independent of `Infrastructure Impact`, sequential under single-writer `Current responsibility`): `### Design Review` records up to 3 simpler alternatives (or one row reading `"none"` when none are proposed) with what each drops, and Architect records accept/reject decisions with reasons. `n/a (reason)` is reserved for skipping the Goal itself. Exception: checked by Architect rather than Quality. | Architect | checked @ e1debf2 |
| **Infrastructure Impact** | Admin | `### Infrastructure & Tooling` records directly confirmed changes or no-change assessments for affected infrastructure and tooling. | Quality | checked @ ee3074e |
| **Implementation** | Developer | Code/templates realize the specification. | Quality | checked @ bd9e64f |
| **User Documentation** | Technical Writer | Affected guides and `doc`/`includes` links are coherent, reviewed, and build cleanly; rendered guides contain no Needs markup. | Quality | checked @ 3412088 |
| **Example Sync** | Technical Writer | Applicable `profiles/tool-dev/` and `profiles/generic/` artifacts are synchronized within clone-and-own boundaries. | Quality | checked @ bd9e64f |
| **Acceptance Testing** | Tester | Domain checks, adversarial Markdown walkthroughs, and one full-suite gate prove the outcome. | Quality | checked @ 3412088 |
| **User Validation** | Quality | Observable outcome is presented from the crew worktree and accepted directly by User. | User | checked @ 80d616f (direct User acceptance in Quality chat, 2026-12-26) |
| **Integration & Closure** | Project Manager | All other active Goals are checked; feature is squash-integrated, pushed, statistics recorded, and locks released. | — | done @ fd9308c |

## Records

### Impact

Impact query: `uv run python .github/skills/syspilot.impact-python/scripts/get_need_links.py <ID> --direction both --depth 1 --flat --no-build` for `<ID>` in `{SYSP_REQ_TD_ONTOLOGY_LOCATION, SYSP_REQ_TD_PROFILE_TOOL_DEV_ONTOLOGY, SYSP_REQ_TD_SETUP_DOCS}`.

| Artifact or Need | Disposition | Rationale | Commit |
|---|---|---|---|
| `SYSP_REQ_TD_ONTOLOGY_LOCATION`, `SYSP_VC_TD_ONTOLOGY_LOCATION_3` | updated | Replace Mermaid diagram requirement with self-contained hand-written SVG link diagram (`<title>`, `<desc>`, named `<g>` node groups, `<text>` labels, light/dark legible, no external resources). | `4ba77a6` |
| `SYSP_VC_TD_ONTOLOGY_LOCATION_1`, `SYSP_VC_TD_ONTOLOGY_LOCATION_2` | unchanged | Bindings and non-generated `ontology.md` rule remain unchanged. | `4ba77a6` |
| `SYSP_REQ_TD_PROFILE_TOOL_DEV_ONTOLOGY`, `SYSP_VC_TD_PROFILE_TOOL_DEV_ONTOLOGY_2` | updated | Replace ``{mermaid}`` requirement with self-contained hand-written SVG link diagram. | `4ba77a6` |
| `SYSP_VC_TD_PROFILE_TOOL_DEV_ONTOLOGY_1`, `SYSP_VC_TD_PROFILE_TOOL_DEV_ONTOLOGY_3` | unchanged | Ontology TOML schema and isolated Sphinx build checks remain unchanged. | `4ba77a6` |
| `SYSP_REQ_TD_SETUP_DOCS`, `SYSP_VC_TD_SETUP_DOCS_5` | updated | Remove `sphinxcontrib.mermaid` extension/requirements obligation; require self-contained SVG diagram with no external resource references. | `4ba77a6` |
| `SYSP_VC_TD_SETUP_DOCS_1`, `SYSP_VC_TD_SETUP_DOCS_2`, `SYSP_VC_TD_SETUP_DOCS_3`, `SYSP_VC_TD_SETUP_DOCS_4` | unchanged | Generated config, navigation, additive edits, and literal binding rules unchanged. | `4ba77a6` |
| `SYSP_DOC_SYSPILOT_ONTOLOGY`, `SYSP_DOC_PROFILE_TOOL_DEV`, `SYSP_DOC_GETTING_STARTED`, `SYSP_DOC_CUSTOMIZATION`, `SYSP_DOC_UPGRADE`, `SYSP_DOC_PROFILES` | updated (3) / unchanged (3) | Replaced Mermaid diagrams in `docs/Syspilot Ontology/ontology.md` and `profiles/tool-dev/ontology/ontology.md` (`bd9e64f`); removed Mermaid mention from `docs/getting-started.md` (`3412088`); verified `customization.md`, `upgrade.md`, and `profiles.md` have zero Mermaid mentions. | `3412088` |
| `SYSP_US_TD_ONTOLOGY_MANAGEMENT`, `SYSP_US_TD_PROFILE_TOOL_DEV`, `SYSP_REQ_SETUP` | unchanged | Stories and Core bootstrap requirement do not prescribe Mermaid. | `4ba77a6` |
| *Outside script reach:* `docs/Syspilot Ontology/ontology.md`, `profiles/tool-dev/ontology/ontology.md`, `docs/branching.md`, `docs/change-contract.md` | updated | Replaced the four ```` ```{mermaid} ```` blocks with tracked hand-written `.svg` files (`ontology.svg`, `branching.svg`, `change-contract.svg`) using `<title>`, `<desc>`, named `<g data-node>` groups, `<text>` labels, theme-independent high-contrast palette, and zero external resources. | `bd9e64f` |
| *Outside script reach:* `docs/conf.py`, `docs/requirements.txt`, `profiles/tool-dev/scaffold/requirements.txt` | updated | Removed `'sphinxcontrib.mermaid'` and `sphinxcontrib-mermaid>=1.0.0`. | `bd9e64f` |
| *Outside script reach:* `tests/test_ontology_and_needs_graph.py` | updated | Removed `'sphinxcontrib.mermaid'` from fixture `conf.py`; added shared stdlib `xml.etree.ElementTree` helper `_validate_svg` validating all 4 SVGs and exact ontology node/edge triples. | `bd9e64f` |
| *Historical records:* `docs/changes/**`, `docs/releases/**`, `docs/releasenotes.md` | unchanged (historical) | Past records describing when Mermaid was active. | `4ba77a6` |

### Architecture Decision Records (ADR)

| Decision | Rationale | Commit |
|---|---|---|
| Store each hand-written diagram as a tracked `.svg` file beside its Markdown page (referenced via standard Markdown/MyST image syntax) rather than raw inline HTML/SVG blocks, or inline SVG only if needed for Sphinx theme variables. | Separate `.svg` files stay directly readable, diffable, and valid in standalone GitHub/VS Code Markdown previews as well as Sphinx HTML builds, with `<title>`, `<desc>`, named `<g>` groups per node, and real `<text>` labels. Theme legibility works cleanly via `prefers-color-scheme: dark` inside the SVG's `<style>` block (or neutral high-contrast palette legible on both light and dark backgrounds) without external scripts or styles. | `4ba77a6` |
| Remove `sphinxcontrib.mermaid` / `sphinxcontrib-mermaid` completely from both Syspilot's own `docs/` and `profiles/tool-dev/scaffold/requirements.txt`. | Eliminates third-party CDN/browser requests in both Syspilot's built site and adopting `tool-dev` projects. | `4ba77a6` |

### Design Decision Records (DDR)

| Decision | Rationale | Commit |
|---|---|---|
| Input (User): write each SVG by hand with `title`/`desc`, one named group per node and real text labels. | An Actor can read the diagram as unambiguously as Mermaid source. | `60ef4db` |
| Input (PM): diagrams stay legible in light and dark theme. | The site offers both. | `60ef4db` |

### Design Review

| Suggestion | Drops | Architect decision | Reason | Commit |
|---|---|---|---|---|
| 1. Use a theme-independent high-contrast palette in the 4 tracked `.svg` files (opaque light node fills, dark text, mid-slate arrows, light pills behind labels) instead of relying on `@media (prefers-color-scheme: dark)` inside `<img>`-referenced SVGs. | Automatic dark-mode recoloring driven by OS preference. (Furo's light/dark toggle sets HTML `data-theme`, which `<img>`-loaded SVGs do not inherit, so OS-only media queries break when toggle and OS differ.) | accept | Furo's `data-theme` toggle does not propagate into `<img>`-loaded SVGs; a theme-independent high-contrast palette (opaque light node fills, dark text, mid-slate arrows, light label pills) guarantees legibility in both light and dark modes regardless of toggle/OS mismatch. | `e1debf2` |
| 2. Validate all 4 `.svg` files via one shared stdlib `xml.etree.ElementTree` helper in `tests/test_ontology_and_needs_graph.py` (checking `<title>`, `<desc>`, named `<g>` groups, `<text>` labels, zero external refs other than the SVG `xmlns`, and ontology edge triples for the 2 ontology SVGs) instead of per-file regexes. | Per-diagram duplicate test logic and fragile regex parsing of XML. | accept | Single authoritative stdlib XML validator avoids regex fragility and test duplication (Coding Guideline #3). | `e1debf2` |

### Infrastructure & Tooling

| Surface | Change or assessment | Rationale | Commit |
|---|---|---|---|
| `docs/conf.py` (line 29), `docs/requirements.txt` (line 9), `profiles/tool-dev/scaffold/requirements.txt` (line 9) | Changed (Developer) | Removed `'sphinxcontrib.mermaid'` and both `sphinxcontrib-mermaid>=1.0.0` entries. | `bd9e64f` |
| `tests/test_ontology_and_needs_graph.py` (lines 78, 140) | Changed (Developer) | Removed `'sphinxcontrib.mermaid'` from fixture `conf.py`; added shared stdlib XML validator helper `_validate_svg` covering all 4 SVGs and exact ontology triples. | `bd9e64f` |
| `docs/Syspilot Ontology/ontology.md` (line 30), `profiles/tool-dev/ontology/ontology.md` (line 30), `docs/branching.md` (line 41), `docs/change-contract.md` (line 16), `docs/getting-started.md` (line 242) | Required follow-up (Developer / Technical Writer) | Replace the four Mermaid blocks with tracked hand-written `.svg` files using a theme-independent high-contrast palette (Design Review #1) and update `getting-started.md:242`. | — |
| Tracked `.svg` destinations (`docs/branching.svg`, `docs/change-contract.svg`, `docs/Syspilot Ontology/ontology.svg`, `profiles/tool-dev/ontology/ontology.svg`) | No blocker (not ignored) | `git check-ignore -v` confirmed none of the four SVG paths are ignored by `.gitignore`. | — |
| `.github/workflows/`, `scripts/`, `docs/docs-build.py`, `docs/test_docs_build.py`, `profiles/generic/` | No change | Grep confirmed zero references to `mermaid` or `sphinxcontrib-mermaid`. Local `uv run python --version` is `Python 3.13.14` (matches CI `3.13` floor). `release.yml` and `pages.yml` pick up the updated `docs/requirements.txt` automatically. | — |
| Concurrent `Crew1` (`feature/syspilot-update-v0.14.0`) | No overlap | `git -C Crew1 diff --name-only development...HEAD` lists only `docs/changes/syspilot-update-v0.14.0.md`; zero shared files with `feature/replace-mermaid-with-svg`. | — |

### Verification

| Owner | Command, walkthrough, or review | Outcome | Commit |
|---|---|---|---|
| Architect | Repo-wide grep for `mermaid` (excl. `docs/changes/`, `docs/releases/`); `get_need_links.py` on `SYSP_REQ_TD_ONTOLOGY_LOCATION`, `SYSP_REQ_TD_PROFILE_TOOL_DEV_ONTOLOGY`, `SYSP_REQ_TD_SETUP_DOCS`; `uv run python docs/docs-build.py clean` (filtered); `git diff --check -- docs/syspilot/` | Confirmed all 4 diagrams and all active Mermaid references. Spec edits committed at `4ba77a6`. Clean build passed (`0` warnings, `0` schema warnings, all 5 `sphinx-needs` checks passed); `git diff --check` clean. | `4ba77a6` |
| Developer | `uv run python docs/docs-build.py clean; git diff --check`; `uv run python -m unittest tests.test_ontology_and_needs_graph -v`; `git grep -in 'mermaid' -- ':!docs/changes' ':!docs/releases' ':!docs/releasenotes.md'` | Strict HTML build passed (121 sources, 0 warnings, 0 schema warnings, all 5 `sphinx-needs` checks passed, images copied); `git diff --check` clean; `Ran 10 tests in 45.363s` (`OK`); remaining active `mermaid` hits are only `docs/getting-started.md:242` (Technical Writer), `docs/syspilot/tool-dev/setup.rst:857` (negative spec sentence), and `tests/test_ontology_and_needs_graph.py:175` (negative test assertion). | `bd9e64f` |
| Technical Writer | `uv run python docs/docs-build.py clean; uv run python -m unittest tests.test_contracts_and_actors tests.test_flight_profiles; git diff --check; git grep -in 'mermaid' -- ':!docs/changes' ':!docs/releases' ':!docs/releasenotes.md'`; `CONSULT` factual review by `Architect@Crew2` | Strict HTML build passed (121 sources, 0 warnings, schema 0 warnings, all 5 `sphinx-needs` checks passed, SVG images copied); `Ran 48 tests in 26.975s` (`OK`); `git diff --check` clean; only the 2 intentional negative `mermaid` hits remain (`setup.rst:857`, `test_ontology_and_needs_graph.py:175`); no Needs markup in realized guides; `Architect@Crew2` confirmed `3412088` factually accurate against `4ba77a6` / `bd9e64f` (`CONSULTRESPOND`). | `3412088` |
| Tester | `git diff --stat development...HEAD`; `git grep -in 'mermaid' -- ':!docs/changes' ':!docs/releases' ':!docs/releasenotes.md'`; `git diff --name-only development...HEAD -- profiles/generic/`; `uv run python docs/docs-build.py clean; git diff --check`; built HTML external `script`/`link`/`img` scan + SVG metadata/URL check; `uv run python -m unittest discover -s tests -v` | Strict clean HTML build passed (`121` sources, `0` warnings, schema `0` warnings, all 5 `sphinx-needs` checks passed). External HTML `script`/`link`/`img` refs: `0`. All 4 tracked SVGs contain `<title>`, `<desc>`, `data-node`, and only `http://www.w3.org/2000/svg`; `_build/html/_images/` contains `branching.svg`, `change-contract.svg`, `ontology.svg`. Only the 2 intentional negative `mermaid` hits remain; `profiles/generic/` untouched. Full suite `Ran 94 tests in 108.041s` (`OK`, 0 failures, 0 errors, 0 skips). | `3412088` |
| Tester | Round 1 pristine `tool-dev` adopter check: temp project using shipped `profiles/tool-dev/ontology/{ontology.toml,ontology.md,ontology.svg}` + `scaffold/{docs-build.py,requirements.txt}`, neutral `conf.py` (`extensions = ["sphinx_needs", "myst_parser"]`, literal `needs_from_toml = "Demo Ontology/ontology.toml"`, `suppress_warnings = ["needs.deprecated"]`, `html_theme = "furo"`), minimal `AREA_CORE` graph; `docs/docs-build.py clean`; HTML/CSS/SVG external-ref scan | Adopter strict clean build exited `0` (0 schema warnings, all 7 `sphinx-needs` checks passed, `copying images... Demo Ontology/ontology.svg`). Note: without `suppress_warnings = ["needs.deprecated"]`, Sphinx-Needs emits 3 pre-existing TOML deprecation warnings unrelated to K60. `Demo Ontology/ontology.html` references `../_images/ontology.svg` (byte-identical to shipped SVG; only URL is `http://www.w3.org/2000/svg`). Scanned `5` HTML files (`0` external `script`/`link`/`img` refs) and `22` CSS files (`0` external `url()`/`@import` refs). `scaffold/requirements.txt` contains zero `mermaid`/`intersphinx`. Live headless-browser offline render was not executed; static asset verification proves zero external references. | `3412088` |
| Project Manager | `git merge-tree --write-tree development 106b485`; `contract_stats.py replace-mermaid-with-svg --start 2026-12-26T17:29:48+01:00`; push to `origin/development` (User-authorized) | Clean disjoint squash (`fd9308c`). Statistics saved locally to `.syspilot/stats/replace-mermaid-with-svg-stat.md` (161 calls, 1006.6 AIU, 30m 45s wall clock; explicit `--start` needed because of trailing parenthetical in `Intent & Release` status). | `fd9308c` |

### Quality Review

- Same-document MECE started from the 23 recorded Impact Needs and examined 109 distinct Needs; three roots had no same-document peers, and structured coverage data was unavailable. Bidirectional depth-1 Trace from those roots reached 86 distinct Needs with no unresolved targets. The three Impact query neighborhoods are fully dispositioned. Neither structural check establishes browser behavior.
- Compared the converted workflow diagrams with their Mermaid sources and confirmed that the Syspilot build references all three local SVGs from the intended pages. An independent scan found no external `url()` or `@import` declarations in 23 built stylesheet files. The 94-test gate covers `3412088`, but the isolated ontology fixture writes its own `conf.py` and does not exercise the configuration produced by Setup.

- Re-check on `3412088`: the pristine `tool-dev` reproduction exercised documentation installation and configuration, not Actor provisioning or repository integration. Verified the shipped strict build invocation, literal ontology binding, and matching SHA-256 of the copied SVG. The fixture retained the existing `needs.deprecated` warning suppression. Headless Edge loaded the adopter ontology page and three Syspilot diagram pages from `file:` with cache disabled and HTTP(S) blocked. Each local SVG decoded and rendered at nonzero size; DevTools recorded zero HTTP(S) requests on those pages. The static scans covered the broader built outputs.

### Findings & Final Approval

| Round | Severity | Goal | Owner | Finding or approval | Commit |
|---|---|---|---|---|---|
| 1 | major | Acceptance Testing | Tester | The released Oracle covers both Syspilot and a `tool-dev` adopter. The original asset scan and isolated ontology fixture did not exercise the shipped Setup documentation path. The scoped pristine reproduction and independent browser check now cover the relevant Setup outputs; see Quality Review. Guideline 1 applies to verification traceability. | `resolved @ 23ad3f5` |
| 2 | — | Technical Goals | Quality | No open findings. The strict builds, 94-test gate, asset scans, and independent offline diagram check support proceeding to User Validation. | `3412088` |
