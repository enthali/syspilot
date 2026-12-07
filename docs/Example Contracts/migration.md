# Migration Process

Use this process to move a codebase from one programming language to another while the whole team stays accountable for the result. The old program is the measure: the port is finished when a mechanical judge says it behaves like the original, not when someone feels it is done.

This is an optional example Contract. It requires the [Change process](change.md) and the [Contract Documents](contract-documents.md) method, and it binds an adopting project only after that project has set it up and adapted it. It follows the shared rules of every Contract kind and adds no actor: each row below is owned by one of the nine existing Syspilot actors or by the User.

## Purpose And Scope

A migration is long, repetitive and easy to get subtly wrong. The process therefore separates four concerns and gives each its own phase and its own User sign-off:

- deciding whether to migrate at all, and how (feasibility);
- building a judge that answers "are we done" with a command (judge);
- fixing the order of the work and the policy for translating before any file is translated (map and rules, stress test);
- doing the bulk work, then making it build and then making it behave (translation, compile, run and match behavior), and finally settling what was deferred (post-parity).

**Prerequisite.** The project works inside a Syspilot checkout that provides the skills `syspilot.migration-map`, `syspilot.migration-check` and `syspilot.contract-statistics` (the closure record). When a skill is absent, the work it replaces is done by hand and the hand computation is recorded as evidence.

**What stays outside.** Extracting edges from source code depends on the language, so each migration writes its own extraction. Work on parts of the product that are not migrated goes through a Change Contract (see `Relation To Change`).

## Process Definition

- **Applicability:** A move of a codebase from a source language to a target language, in one repository or in two, where the original program stays available as a reference until its behavior is matched.
- **Canonical template:** The `Migration Contract: {NAME}` section at the end of this document.
- **Concrete instances:** `docs/changes/migration-{name}.md`; an adopting project may choose a different location.
- **Process owner:** Project Manager.
- **Initial responsibility:** Project Manager, who agrees the intent and the operation mode with the User and prepares the User-owned `Contract release` gate.
- **First handoff:** Research, after the User sets `Contract release` and `Gate 0` to `approved`.
- **Closure responsibility:** Project Manager.
- **Closure conditions:** The checklist in the template's `Closure` section.
- **Inherited fields and rules:** The header fields, the Handover log, the scope-change rule, the single ownership statement, the presentation of the Contract for a User-owned gate and the refresh on acknowledgement are the shared rules of every Contract kind. The template carries them in its own wording.

## Phases And Gates

The eight phases, in order, are: feasibility, judge, map and rules, stress test, translation, compile, run and match behavior, post-parity. Each phase starts only after its own User-owned gate row is `approved`, and that gate row stands directly in front of the phase row. `Gate N` is the User's acceptance of the outcome of phase N-1 and the permission to start phase N; `Gate 0` needs only `Contract release`. `Contract release` never replaces a phase gate.

| Phase | Purpose | What it produces | What ends it |
|---|---|---|---|
| 0 Feasibility | Decide whether and how to migrate | A report that cites files and counts: a census of the source, the migration mode (structure preserving or redesign), how many existing tests survive through the public surface, bands for cost and duration (an order of magnitude, never an exact number), the model plan, the intentional drops, and one verdict: migrate, do not migrate, or build the judge first | The report is committed; the User answers at Gate 1 and, when the source is small enough, also whether the small-migration profile applies |
| 1 Judge | Give "are we done" a mechanical answer | One harness that runs the original program and the port through the same external interface (the two command lines are settings, recorded in the evidence); the portable part of the existing tests; a scenario list; a file `divergences.tsv` with the expected divergences | The harness is validated against the original code and against deliberately defective variants, and its result is accepted; validation runs ignore the divergence list |
| 2 Map and rules | Fix the order and the policy before translating | Edge list and node list, written per language; the order and cycle files and the work manifest from the skill; the `mark` rows; the translation rulebook; the gap inventory | Two skeptical reviews of the edge extraction with disjoint samples are done; the audit of rulebook and inventory is done; no `UNKNOWN` inventory row is unseen by the User; counts and the conflict list are shown |
| 3 Stress test | Prove the rulebook before the bulk work | Two independent translations of one sample (one follows the rulebook, one does not know it exists), their differences, an amendment queue and a second round | The amendment queue is applied. The phase is not applicable for a redesign and may be not applicable in the small-migration profile |
| 4 Translation | Produce every target file | One file for each manifest unit, translated in manifest order, unresolved cases marked; reviews; an amendment queue | The queue reported by `status` is empty |
| 5 Compile | Get the target to build | One survey build, an error queue, fixes with review | A clean build. The phase is not applicable when the target has no build step; the reason is recorded |
| 6 Run and match behavior | Make the port behave like the original | Judge results for both programs, fix loops, the original test suite run again on the original code | Every judge test passes or is skipped as `hidden`, the original suite has no inherited failure, and the counts are recorded |
| 7 Post-parity | Settle what translation deferred | The inventory of markers, each classified as fix now, document and close, or obsolete; fixes as single reviewed changes | No marker is open, and open policy rows are closed by a recorded User answer |

Each gate row names its own evidence in the artifact table of the instance. Quality reads the evidence before the Project Manager presents a gate request; the User alone sets the gate.

## Standing Rules

These six rules hold in every phase. They are the part of the process an actor may not trade for speed.

1. **The rulebook is read-only inside a phase loop.** While a batch loop runs, nobody edits the rulebook; the Architect may amend it between batches, on evidence. Someone who wants a change sends the case and its evidence to the Architect.
2. **A unit is finished only through a file on disk.** A manifest row is done only when its target file exists; the `status` command reads exactly that, and nothing else counts as progress.
3. **A repeated failure is a rule defect.** When the same failure appears twice more after its first sighting, stop repairing single files: queue an amendment of the rule that allowed it, and consider regenerating the affected slice.
4. **Reviewers are adversarial, separate and read-only.** A reviewer assumes the work is wrong, works in a context apart from the author, and changes nothing. When one agent fills several roles, each role gets a fresh session and its rows are marked `single-agent`.
5. **Expensive operations run only in their phase.** The expensive classes are compilers, long test runs and mutating version control (an adopter may add classes). Outside the phase that needs a class, the environment blocks it, and a block counts only if it refuses the class by its effect; a block that refuses only by command name is no block. The Admin proves the blocks with a harmless probe (a disposable copy, or a command without effect): one command of each class is tried, a bypass is tried as well (an absolute path or an alias), and the refusal is recorded as an Evidence Manifest row whose procedure starts with `probe: gate N`; the row names the bypass tried and its refusal. The first proof is made before the Gate 3 request (before the Gate 4 request when Gate 3 is `not applicable`, as in a redesign) and the second before the first phase 6 fix loop. The second proof also shows that the compiler block lifts for the build owner in phase 5 and returns after it; for a target without a build step only that lift and return fall away, and the `limits` field says so. Quality reads the row against the probe. A proof holds only at the time of the probe. The gate stays the User's row, and a proof does not replace it. A probe in which a command is not refused records `failed`, and the phase does not start; a retry after `failed` names the commit of the failed row in its `limits`. A waiver is a Deviation Log entry `rule 5 waiver gate N` for that gate only, with a reason, confirmed by the User at the gate, and the row's result is `not verified`; a waiver never stands in for a missing row, and a silent omission is an error. The build owner's rebuild and a commit at the end of a batch are not inside a blocked loop. An arrangement that covers only the processes started through it is a block only for those processes; the `limits` field says how the commands of the agents are routed through the block and whether anything forces that routing. The proof is text only and names no tool or settings file.
6. **The old code is the specification.** The original program stays runnable until behavior matching is done, and where it and any document disagree, the program wins. A case the rulebook does not cover takes the most conservative form and is marked with the greppable marker `TODO(port):`, so that it is found again in phase 7.

## Phase Procedures

One procedure for each phase row. Every procedure names the owner of the phase row and the steps that produce the outputs listed in `Phases And Gates`. Evidence goes into the `Phase Evidence` table of the instance with the exact command or procedure, the commit, the result and the limits.

### Phase 0: Feasibility

Owner: Research.

1. Take a census of the source: units, size, languages, external dependencies, build and test tooling. Cite files and counts, not impressions.
2. Choose the mode with reasons. Structure preserving keeps the shape of the original and fits the stress test; redesign rebuilds the structure and makes phase 3 not applicable.
3. Count how many existing tests survive. A test survives when it reaches the program through an external interface that both the original and the port can answer. Too few surviving tests means there is no exit condition, and the verdict is "build the judge first".
4. Estimate cost and duration as bands. Give no exact number: an exact figure here is a guess presented as a fact. Add a model plan: for each later phase, the model class to use and one line of reason. The cost of a wrong answer decides the class: the rulebook and its amendments need the strongest model, because one error is copied into every translated file; reviewers need a strong or a middle one; translators and fixers can use a middle or a small one when reviewers and the build stand behind them. The User decides the plan at Gate 1, and the Project Manager records it as a Decisions row. An agent that runs on a model the plan does not name, or on a default nobody chose, is a Deviation Log entry. When the tools of the environment cannot select a model class, one Deviation Log entry says so for the whole run and names the model that ran.
5. List the intentional drops (behavior the port will not carry) before the judge exists. Run the original program on at least one input for each drop and record what it does; a drop that rests on a guess about the original is not listed. The User confirms them at Gate 1.
6. State the verdict: migrate, do not migrate, or build the judge first. When the count qualifies for the small-migration profile, put that question to the User with the Gate 1 request.

### Phase 1: Judge

Owner: Tester.

1. Build the judge while the original code still runs and before anything is translated.
2. Sort the existing tests. A portable test makes an external call that both programs answer. An internal-bound test depends on internals; leave it behind and note the behavior it covered in the description file of the judge.
3. List behavior that the external interface cannot observe, each with its reason.
4. Write the harness: it runs both programs through the same external interface, and the two command lines are settings recorded in the evidence. Write the scenario list and start `divergences.tsv`. The scenarios cover at least: normal input, empty input, every option and every documented value of it, every error exit of the original, and the input classes of each intentional drop. The scenario format must be able to carry arguments and input as bytes, for example hex encoded, so that a case with invalid text can be written down; a harness that reads them as text cannot test this behavior. A behavior that the scenarios leave out is listed under the behavior that the interface cannot observe, with its reason. State the coverage as a table: for each command, each option and each documented value of it, the scenario that covers it or the reason none does. A proposal for a new expected divergence that is found while the judge is built is listed as a proposal in the description file of the judge; it enters `divergences.tsv` only after the User confirms it.
5. Validate the harness on the original code and on deliberately defective variants of it. A defective variant must make the judge fail; the original must pass. Validation runs ignore the divergence list, with one exception: a row whose reason is a nondeterminism of the original stays in force during validation, and the evidence names it. Record how the defective variants were chosen (by source file and by class of branch); a variant that changes no behavior is marked equivalent with its reason.
6. If a judge test fails to complete on the original code, the judge is faulty; that is not a behavior difference.

### Phase 2: Map and rules

Owner: Architect.

1. Write the edge extraction for this language and its output as `edges.tsv` and, when files without edges matter, `nodes.txt` (formats in `Tools`). Compute the order, the cycles and, where useful, the group cycles with the skill, or by hand when the skill is absent and record the hand computation.
2. Have two reviewers check the extraction. Each takes k = min(20, floor(n/2)) files of n. Adversarial picks come first, at most half of k: files where an extractor most likely misses an edge. Adversarial picks may come from any of the n files, and the two reviewers pick different files. The rest are random, drawn with a recorded seed from that reviewer's half of the files and never including an adversarial file of either reviewer. If fewer files remain than a reviewer needs, the reviewer reviews all that remain and the report states this. A unit is a manifest row with a source path, normally one file. Edge review has its own cap of three rounds.
3. Create the work manifest with `manifest`, and write the naming rules as `--sub` rules. `mark` is a duty in this phase: it writes the rows with target `none` and the rows for scaffold and support files.
4. Create the rulebook from the template and the gap inventory from its template. Then audit the rulebook and the gap inventory together: a reviewer reads both and looks for a row that the rules would translate wrongly and for a rule that no row uses. Each conflict names the rule, the row and the concrete translation that goes wrong; a claim without such an example is dropped. Conflicts in the inventory are fixed by the Architect now; a conflict that needs a rulebook change goes to the amendment queue. The inventory lists each input channel that the source reads (arguments, standard input, files and environment); a channel that nobody has classified is an `UNKNOWN` row. Every `UNKNOWN` row is shown to the User before Gate 3, or before Gate 4 when Gate 3 is `not applicable`.
5. Show counts and the conflict list: files per batch, cycles, unmapped nodes, naming conflicts.
6. The Admin's first proof of the standing rule 5 blocks is recorded before the Gate 3 request (Gate 4 for a redesign).

### Phase 3: Stress test

Owner: Architect.

1. Pick a sample that covers the hard constructs of the inventory.
2. Have two translators work on it independently. The baseline translator does not know the rulebook exists: its scratch directory lies outside the working tree of the migration (inside an ignored folder beside the sources when the run folder is the whole project, recorded in the Deviation Log), it holds only copies of the source files and one instruction, and the baseline translator's prompt names no path of the Contract, the rulebook or the inventory.
3. Compare the two results after both are put through the same formatter, so that style does not count as a difference. A third reader, who sees everything, writes one row for each difference: the lines of both versions, the rulebook section it concerns or the gap where the rulebook says nothing, and a verdict with evidence: rulebook right, native right, native wrong, both defensible, or both wrong. Each gap, each `both wrong` and each `native right` queues an amendment. A report in which every difference blames a rule is as suspect as a report with no difference at all: the rulebook is the one examined, not the judge, and `native wrong` must stay a possible verdict. Also run the same sample once through the production loop of phase 4 (translator, two reviewers, fixer, the same briefs) and give every reviewer one more question: did the translator follow the rulebook, citing the section for every departure. A result that is right because the translator ignored the rules is a failed pilot.
4. Apply the amendments, then run a second round. It is no larger than the first and follows the amendments.
5. Stop rule: when one rule has been amended twice since this phase started, stop and take that rule to the User. Extending an earlier amendment counts as one more amendment of the same rule. Phase 2 has its own cap of three review rounds.

### Phase 4: Translation

Owner: Developer.

1. Produce the scaffold and support files first, each from the brief in its inventory row. Their rows stand last in the manifest, because `mark` appends them; the order of work is not the order of the rows.
2. Translate the units in manifest order, one file for each unit. Every agent reads the rulebook, and nobody edits it inside the loop; a change that anyone wants goes to the Architect with the evidence.
3. Mark unresolved cases with `TODO(port):`. The rulebook defines a status line that closes every translated unit file; scaffold and support files carry no such line.
4. Review each batch: two reviewers in separate contexts assume the work is wrong and touch nothing; a third rules on any disagreement and defaults to "not confirmed". Whether the third reviewer runs as referee inside the loop is the User's decision at Gate 4, recorded in the evidence column of the Gate 4 row. Review reports are kept in the phase evidence.
5. Track progress with `status --manifest migration/manifest.tsv --root DIR`; its counts go in the Gate 5 request. The status column of the manifest and inventory carries the status word and nothing else.
6. The phase ends when the queue shown by `status` is empty. An empty target file is not a result of this phase: it stays in the queue as `empty` until it holds a translation.

### Phase 5: Compile

Owner: Developer.

1. The compiler block lifts for the build owner in this phase only.
2. Run one survey build and sort its errors into a queue. Fix them with review.
3. When the same class of error appears in two successive builds, it is a rulebook defect: queue the amendment and consider regenerating the slice.
4. The phase ends with a clean build. For a target without a build step, record why the phase is not applicable; the second proof of the blocks stays required.

### Phase 6: Run and match behavior

Owner: Tester.

1. Before the first fix loop, the Admin proves the standing rule 5 blocks again, and the proof is recorded as an Evidence Manifest row.
2. Run the judge on both programs and sort the failures. Cover the input channels of the program, including arguments and input that are not valid text; when the operating system or the harness cannot send one, record it as a limit of the evidence. When all tests, or nearly all, fail, suspect the judge before the port: check how outputs are compared (white space, encoding, number and null forms) and repair the judge under step 3 before any port file is touched. Sort every failure by its cause: a defect of the port, or a difference for the User to decide (step 4); a difference has no other label, and it is not closed as `platform`, `better` or `more correct`.
3. Fix in loops. The Developer edits the port, because the Developer owns it; the Tester runs the judge and sorts the failures, and edits no port file. Changing the judge in this phase needs a new validation run and a Deviation Log entry. A difference that only a rulebook change can remove goes to the Architect as an amendment request.
4. A difference whose cause is a quirk of the original program or a limit of the target language that the port cannot remove is class `hidden`: it is entered in `divergences.tsv` with its reason and decided by the User. A difference that is neither stays a port defect and is fixed.
5. Run the original test suite again on the original code, so that no failure is inherited unseen.
6. The phase ends when every judge test passes or is skipped as `hidden`, and the original suite shows no inherited failure; the judge reports a `hidden` case as skipped. Record the judge counts (passed, failed, skipped), the count of the original suite on the original code, and the count of its portable tests on the port, each with its own total; the count for the port never uses the total of the whole suite. A later fix that changes judged behavior needs an expected-divergence entry.

### Phase 7: Post-parity

Owner: Developer.

1. List every marker left by translation (`TODO(port):`, `BUG(port)` and `PERF(port)`).
2. Classify each marker with one line of reasoning: fix now, document and close, or obsolete. A marker that is closed without a fix is rewritten in place so that `grep` for `TODO(port)`, `BUG(port)` and `PERF(port)` no longer finds it: the line then has the form `NOTE(port): <reason> [ID]`, where `ID` is the Decisions row or the inventory row that settled the case, for example `NOTE(port): refuses non-ASCII digits [D3]`.
3. Make an expected-divergence entry only when the fix of a `BUG(port)` marker makes the port differ from the original. A `BUG(port)` marker that stays means that the port repeats a defect of the source; it needs no entry, because the port equals the original there.
4. Make every fix one reviewed change, a marker that only needs a comment included. When a marker exists because the rulebook said nothing on the case, the fix is an amendment request for the rulebook. The evidence of the phase holds the review of every marker edit, including an edit that only rewrites a comment, and, for each `BUG(port)` marker that stays, one command that shows the same result of the original and the port on its reproduction.
5. After the User answers an open policy row, the Project Manager adds the answer as a Decisions row, the Architect amends the rulebook and the inventory, and the Developer closes the markers that name that row. When the phase ends, no `UNKNOWN` row stays open without a Decisions row or a Deviation Log entry.
6. When the last marker is closed, the Developer hands the Contract to the Project Manager, who checks that `Intent and outcome` is `approved` and sets `Migration Facts` to `complete` before the final review of Quality; a licence that nobody has decided is written as open.

## Evidence Manifest

The Evidence Manifest of an instance is its `Phase Evidence` table together with its `Migration Facts` block. Both live in the template below.

Each row of the `Phase Evidence` table has five fields: the phase, the command or procedure, the commit, the result and the limits. The commit is the commit of the artifact that the row is about; a row cannot name the commit that stores it. A result is one of `passed`, `failed`, `unsupported` and `not verified`. A phase counts as complete only when its last evidence row that is not a probe row is `passed`, or when a Deviation Log row names the phase and sanctions another result. The `limits` field says what the evidence does not show.

The `Migration Facts` block records, besides the per-phase fields:

- the source language and the target language;
- the migration mode, structure preserving or redesign, as decided in phase 0;
- the environment, with the version of every toolchain item used;
- the licence of every generated artifact;
- whether the small-migration profile applies.

## Small-Migration Profile

A migration with few units can carry less ceremony, but not less control. This section is the only place that states the profile; any clause elsewhere that mentions a small size refers here and states no threshold of its own.

- **Threshold.** A migration of 19 source units or fewer by the phase 0 count is small; 20 units is not.
- **Who and when.** The User chooses the profile at Gate 1, on the Research report. The migration fact `Small-migration profile` holds the choice.
- **What counts.** A manifest row with target `none` counts as a unit. Scaffold and support rows do not.
- **End.** The profile ends at the first gate after phase 2 that is not `not applicable`, if the manifest then holds 20 units or more: Gate 3, or Gate 4 when Gate 3 is `not applicable`. When Gate 3 is `not applicable`, the end is decided at Gate 4.
- **Relaxed.** Phase 3 may be set `not applicable` while the profile holds, with the reason recorded. When the one sample would be the whole program, the stress test is a full early translation; set the phase `not applicable` then, or, if it was run, keep its rulebook translation as the base of phase 4 and say so in the evidence. Rulebook and gap inventory sections with nothing to say may be reduced to one line stating `none`.
- **Not relaxed.** No gate, no standing rule, no judge validation, no part of the proof of the rule 5 blocks, and none of the three commands `mark`, `status` and `check`, because each command costs less than the hand work it replaces.

## Tools

The skills work on plain files, so the same formats can be written and checked by hand. All paths are relative to the repository, with `/` as separator.

**Edge list `edges.tsv`.** Tab-separated, with the header line `from` and `to`. A row says that `from` depends on `to`. A duplicate row counts once, and an edge from a path to itself is ignored.

**Node list `nodes.txt`.** One path per line. With it, files without edges are part of the order; without it, the nodes are the paths named in the edges. When it is given, an edge that names an unlisted path is an error.

**Groups file.** Tab-separated, one `path` and `group` for each row, covering every node. It adds the cycles between groups, ignoring edges inside one group.

**Order file `order.txt`.** The first line is `# migration order, a batch on each line, prerequisites before dependents`. Then one batch per line: its paths, sorted and joined by a tab. A batch is a strongly connected component, so a cycle is one batch. A batch comes after every batch it depends on; batches that do not depend on each other are ordered by their first path, so the same input always gives the same bytes.

**Cycle files.** `cycles.txt` starts with `# strongly connected components > 1 file: N` and lists each batch of more than one path, sorted as in `order.txt`. With a groups file, `group-cycles.txt` has the same form for groups and starts with `# strongly connected components > 1 group: N`.

**Work manifest `manifest.tsv`.** Tab-separated, header `source` and `target`, one row for each path in order. Each `--sub OLD=NEW` is a plain string replacement; the rules apply one after the other, in the order given, and must not overlap. A target equal to its source is refused. The rules together encode the naming rules of the rulebook.

**The commands.**

- `order --edges FILE --out DIR [--nodes FILE] [--groups FILE]` writes `order.txt` and `cycles.txt` inside the directory `DIR`; `DIR` is a folder, never a file name.
- `manifest --order FILE --out FILE --sub OLD=NEW [--sub ...]` writes the manifest from `order.txt`.
- `mark --manifest FILE [--none SOURCE ...] [--scaffold TARGET ...] [--support TARGET ...]` sets a unit row's target to `none`, or appends a scaffold or support row; it applies all options or none.
- `status --manifest FILE --root DIR` prints `done N`, `missing M` and one `missing` line for each missing target, in manifest order. A target that is an empty file is not done: `empty E` and one `empty` line for each such target follow, and stay out when there is none. A row with target `none` is done; any other row is done when its target is a regular file under the root that is not empty.
- `check --contract FILE [--request-gate N]` reads an instance and reports violations of the gate order, the status values, the evidence, the probe rows and the Deviation Log.

The skills live in `.github/skills/syspilot.migration-map/` and `.github/skills/syspilot.migration-check/`; their `SKILL.md` files hold the exact command lines.

**The three commands are a duty.**

- In phase 2 the Architect uses `mark` to write the rows for target `none`, `scaffold` and `support`.
- In phase 4 `status` is the queue, and its counts go in the Gate 5 request. `status` alone never supports Gate 5: it reads that a file exists, not that it is finished. The request also shows `missing 0` and no `empty` line, the phase 4 review evidence, and a Deviation Log reason for every `none` row.
- Before every gate request the Project Manager runs `check --contract PATH --request-gate N`, puts its result in the request, and a failing check stops the request.
- When a skill is absent, the hand computation is the recorded fallback for all three commands.

**Blocking an expensive class.** A block by effect is enforced by the operating system or the environment on the process itself, for example a sandbox profile that denies running the toolchain files, a container image without the toolchain, or a read-only mount. A wrapper blocks only the processes that are started through it. The Admin therefore says in the `limits` field of each proof row how the commands of the agents are routed through the block, and a proof that shows only that a block is possible, not that it is in force for every command, says so there. This paragraph is guidance; the proof itself stays text only and names no tool.

**What `check` does not read.** It does not read who set a gate and does not read the User's confirmation of expected divergences; both stay with Quality and the commit history. It reads only that a probe row exists and that its fields are filled, not what it proves. It replaces no gate.

The procedure of every evidence row that proves the blocks of standing rule 5 starts with `probe: gate 3`, `probe: gate 4` or `probe: gate 6`, written as plain text, so that `check` can bind the row to its gate. Markdown marks around the text hide it from the check. The `Phase` cell of the row is `2` for the proof of Gate 3 or Gate 4 and `5` for the proof of Gate 6; `check` reads that cell. The first proof belongs to Gate 3, or to Gate 4 when Gate 3 is `not applicable`; the second belongs to Gate 6.

## Relation To Change

A Change Contract for work on parts of the product that are not migrated has its own owner and gates, and changes no phase or gate of the migration. The migration instance records such a Change by name where it affects an input, for example a file of the original that moves while the migration runs; the migration does not take over its gates.

## Rulebook Template

The rulebook is the one document the translators share. The Architect creates it from this template in phase 2, and it is read-only inside every loop. Copy the sections that apply, replace the braces, and give each section a number if the project wants one.

```markdown
# Translation Rulebook: {NAME}

## Scope And Posture

{Source and target language, the migration mode, what is in and out of scope, and the posture on style: literal, idiomatic, or a stated mix.}

## Ecosystem Adoption

{For each source dependency: the target library that replaces it, or "own code", with the reason.}

## Constructs With No Equivalent

{Each source construct with no direct counterpart and the chosen form. Name the rule, an example, and the most conservative form to use when in doubt.}

**Defects of the source.** {When the original behaves wrongly (broken output, a crash), the port repeats the behavior and marks the place `BUG(port):` with a way to reproduce it. The judge asserts the defective behavior; a fix is a separate change in phase 7.}

**One value, two failures.** {Where the source uses one value for two kinds of failure (for example no memory and invalid input), the port handles the kinds in two different ways, and each gap inventory row at such a site says which kind it is.}

## Escape Hatch

{The markers for a deferred case: `TODO(port):` followed by the reason for an unresolved case, `BUG(port):` for a defect of the source that the port repeats, and `PERF(port):` for a faithful but slow form, with one line on the faster form. Where each may stand, and what the code does at that point. The marker text is fixed, so that `grep` finds every one.}

## Naming And Output Paths

{How a source path becomes a target path (these rules become the `--sub` rules), and how identifiers are renamed.}

## Gap Inventory

{Where the gap inventory lives and how an `UNKNOWN` row is closed.}

## Per-File Obligations

{What every translated unit file contains, including the status line that closes it, and what scaffold and support files may omit. Give the exact form of the status line, for example a comment with a confidence word and the number of `TODO(port):` markers in the file. A reviewer counts the markers with `grep` and compares; a status line that gives a different number is a finding.}
```

## Gap Inventory Template

The gap inventory lists every construct of the source that the rulebook does not handle by a general rule. It is a table with one row for each case, kept in a file of the migration.

| `file` | `symbol` | `source_construct` | `classification` | `target_translation` | `evidence` | `status` |
|---|---|---|---|---|---|---|
| {path} | {symbol} | {the construct} | mapped / adapted / no equivalent / `UNKNOWN` | {the form to write} | {test, reference or decision} | open / decided / closed |

A row classified `UNKNOWN` is a question for the User. The Project Manager adds the answer as a Decisions row; after that the Architect amends the row.

## Divergence List Template

`divergences.tsv` lists the differences between the original and the port that the User accepts. It is tab-separated, with the header `case`, `class` and `reason`, and one row for each judge case. The `case` is the name of the judge case; the `class` is `hidden` for a quirk of the original or a limit of the target language, `stderr-text` for a difference only in the text on standard error, or a class that the project adds, defined in the description file of the judge in phase 1 (the rulebook does not exist yet); the `reason` says why. A row relaxes only what its class names: `stderr-text` skips the comparison of standard error for that case, and everything else stays compared. `hidden` names the whole case: the judge reports it as skipped, because the port is meant to differ from the original on it. A project that wants less relaxation adds its own class. The User confirms each row; validation runs of the judge ignore the file, except for a row that step 5 of Phase 1 keeps in force.

## Initialization And Handoffs

The Project Manager initializes a migration as one consistent version-controlled state:

1. Choose a lowercase, hyphenated migration name.
2. Create the feature branch from `{integration branch}` using that name.
3. Copy the canonical template, from `# Migration Contract: {NAME}` through the end of this file, to `docs/changes/migration-{name}.md`.
4. Select the agreed Operation Mode, remove the template note and the two other mode rules, replace the placeholders, reduce every status cell that lists choices (such as `pending / approved / not applicable`) to the one value that holds now, which is the first one for a new instance, tailor the artifact set, and complete the header and `Intent And Outcome`.
5. Record the evidence that the intent and outcome text is settled, and set its status to `approved`.
6. Present the Contract to the User for review by opening the document in the User's editor, and in the same step ask the User to set `Contract release` and `Gate 0` to `approved`. No other actor sets these gates.
7. Commit the branch and the initialized Contract.
8. Hand responsibility to Research.

From then on, each phase owner completes the phase evidence, commits the Contract and the artifacts as one consistent state, and hands the Contract to the owner who can progress it, mostly to Quality for the review and to the Project Manager for the gate request. Before every gate request the Project Manager runs `check --request-gate N`, puts the result in the request, and presents the Contract to the User in the same step in which the gate is requested. The receiving actor reads its own memory, its role card and the Contract, and verifies the committed `Current responsibility` before acknowledging.

## Canonical Template

# Migration Contract: {NAME}

**Status:** proposed | approved | active | blocked | review | accepted | closed<br>
**Process owner:** Project Manager<br>
**Current responsibility:** Project Manager<br>
**Current blocker:** none | {decision or action currently needed}<br>
**Created:** {DATE}<br>
- **Operation Mode**: user-guided (default) | autonomous | unattended; select one with the User before Contract release

*(Template note - delete this line and the two non-applicable mode bullets once the mode is picked.)*

- **user-guided** - every actor involves the user in its decision-making before proceeding.
- **autonomous** - every actor decides on its own; when genuinely unsure, it asks the user directly and pauses only its own step until answered.
- **unattended** - the user is not reachable. When unsure, the actor flags `USER REVIEW REQUIRED` in this document, takes the simplest KISS path that is cheapest to reverse or amend, and keeps the migration moving. The PM reviews flagged points once reachable again; decision ownership remains with the actor that made the decision.

## Handover log

Owned by: Project Manager

The handing-over actor appends one line as the last act before handing over, in the same commit that changes `Current responsibility`, taking `Date` as `YYYY-MM-DD` and `Time` as `HH:MM` in 24-hour local time from the system clock at that moment. The note states what the owner did and the facts that change the next owner's situation; evidence stays in the owner's section and remaining work in the open rows. The handover goes to the next actor that follows from the logical flow of the migration. The log explains transitions; the header stays authoritative.

| Date | Time | From | To | Note |
|--|--|--|--|--|

## Intent And Outcome

**Status:** draft | approved<br>
**Approval evidence:** pending | {evidence that the intent and outcome text is settled}

### Goal

{The source and the target, and what should become true once the port is done.}

### Value

{Who benefits from the move, and why now?}

### Scope

{The source paths that are migrated, the parts that stay out, and the original program that stays runnable until behavior matching is done.}

### Observable Outcome

{The evidence that shows the port is done: the judge result on both programs, the clean build, and the closed marker inventory.}

## Artifacts, Ownership And Process Gates

**Applicability:** Each artifact owner decides and updates its own row.<br>
**Scope change:** When the approved intent widens after a row reached a terminal status, `Intent and outcome` returns to `draft` until it is approved again, and each owner whose terminal row the wider intent may affect reassesses it: the owner sets the row back to `pending` or records in the row why its evidence still holds.<br>
**Ownership:** The `Owner` column of this table is the only statement of artifact and gate ownership in the Contract; section headings name no artifact owner.<br>
**Status:** pending | complete

| Artifact or gate | Included | Owner | Completion evidence | Status |
|---|---|---|---|---|
| Intent and outcome | yes | Project Manager | Goal, value, scope, and observable outcome are explicit and approved | draft / approved |
| Contract release | yes | User | User authorization to start the migration; no other actor may set this gate, and it never replaces a phase gate | pending / approved |
| Version control | yes | Project Manager | Feature branch name and integration state; the branch is squash-integrated into `{integration branch}` at closure | active / merged |
| Infrastructure and tool arrangements | yes | Admin | The blocks of standing rule 5 are in place, proven by the Admin with a probe before Gate 3 and before the first phase 6 fix loop, and the proof rows are in Phase Evidence; the toolchain of the environment is recorded in Migration Facts | pending / complete |
| Gate 0: start feasibility | yes | User | The User accepts the intent and lets feasibility start; `Contract release` is approved | pending / approved / not applicable |
| Phase 0: feasibility | yes | Research | The report with census, mode, test survival, cost and duration bands, intentional drops and verdict is committed and cited in Phase Evidence | pending / complete / not applicable |
| Gate 1: start judge | yes | User | The User accepts the report and its verdict, confirms the intentional drops, and answers the small-migration question when it applies | pending / approved / not applicable |
| Phase 1: judge | yes | Tester | The harness, the portable tests, the scenario list and `divergences.tsv` exist; validation against the original code and the defective variants is recorded and accepted | pending / complete / not applicable |
| Gate 2: start map and rules | yes | User | The User accepts the judge and lets the map and the rules start | pending / approved / not applicable |
| Phase 2: map and rules | yes | Architect | Edge list, order, manifest, `mark` rows, rulebook and gap inventory exist; the two edge reviews are recorded; counts and the conflict list are shown | pending / complete / not applicable |
| Gate 3: start stress test | yes | User | The User accepts the map and the rulebook; the request shows the `check` result and the Admin's proof of the standing rule 5 blocks as a probe row of Gate 3 | pending / approved / not applicable |
| Phase 3: stress test | yes | Architect | Both sample translations, their differences, the applied amendments and the second round are recorded | pending / complete / not applicable |
| Gate 4: start translation | yes | User | The User accepts the rulebook after the stress test and decides whether a third reviewer referees inside the loop; the request shows the `check` result | pending / approved / not applicable |
| Phase 4: translation | yes | Developer | Every manifest unit has its target file, the review reports are kept, and `status` shows an empty queue | pending / complete / not applicable |
| Gate 5: start compile | yes | User | The request shows the `status` count, `missing 0`, the phase 4 review evidence, a Deviation Log reason for every `none` row, and the `check` result | pending / approved / not applicable |
| Phase 5: compile | yes | Developer | A clean build is recorded, or the reason why no build step exists | pending / complete / not applicable |
| Gate 6: start run and match behavior | yes | User | The User accepts the build; the request shows the `check` result and the second proof of the blocks as a probe row of Gate 6 | pending / approved / not applicable |
| Phase 6: run and match behavior | yes | Tester | Judge results on both programs pass or are skipped as `hidden`, the original suite shows no inherited failure, and the counts are recorded | pending / complete / not applicable |
| Gate 7: start post-parity | yes | User | The User accepts the behavior match and the list of expected divergences | pending / approved / not applicable |
| Phase 7: post-parity | yes | Developer | Every marker is classified and closed; open policy rows are closed by a recorded User answer | pending / complete / not applicable |
| User-facing documentation | yes / not applicable: {reason; delete the corresponding empty section} | Technical Writer | Documentation of the migrated product describes the target and states what changed for its users; factual-owner review is recorded | pending / complete / not applicable |
| Publication of the migrated product | yes / not applicable: {reason} | Release | The migrated product is published under the project's release process, or the reason for no publication is recorded | pending / complete / not applicable |
| Quality review | yes | Quality | Quality reviewed the recorded commands and results; the current judgment is `proceed` and no open quality issue remains | pending |
| User validation and approval | yes / not applicable: {explicit User delegation recorded in this row; retain the section below as evidence} | User | The observable outcome is accepted or changes are requested; a delegated `not applicable` status records that User validation did not occur | pending / accepted / changes requested / not applicable |
| Closure decision | yes | Project Manager | Final outcome, validation disposition and integration state are recorded | pending |

## Decisions

| ID | Date | Decision | Decided by |
|---|---|---|---|
| {D1} | {YYYY-MM-DD} | {the answer to a policy question, such as an `UNKNOWN` inventory row} | {User} |

## Migration Facts

**Status:** pending | complete

| Fact | Value | Recorded in phase |
|---|---|---|
| Source language | {language and version} | 0 |
| Target language | {language and version} | 0 |
| Migration mode | structure preserving / redesign | 0 |
| Small-migration profile | applies / does not apply | 0, and when it ends |

| Environment item | Version | Where it is used |
|---|---|---|
| {compiler, runtime, test tool} | {version} | {phase or command} |

| Generated artifact | Licence | Version |
|---|---|---|
| {path or package} | {licence of the generated artifact} | {version} |

## Phase Evidence

Every row has all five fields filled. A cell holds no vertical bar `|`, because it ends the cell; write `or` or quote the text in other words. Add the evidence row with the commit of the artifact before the gate request, and set the gate status only after `check --request-gate N` has passed: the check refuses a gate that is already set to `approved`. The procedure of a proof of the standing rule 5 blocks starts with the plain text `probe: gate 3`, `probe: gate 4` or `probe: gate 6`. The result is one of `passed`, `failed`, `unsupported` and `not verified`.

| Phase | Command or procedure | Commit | Result | Limits |
|---|---|---|---|---|
| {phase number} | {command or procedure} | {commit} | {result} | {what this evidence does not show} |

## Deviation Log

Each row records a departure from this process and who sanctioned it. A row has all four fields filled and a unique ID; a reason is required for every `none` target, every waiver (`rule 5 waiver gate N`) and every phase that closes on a result other than `passed`.

| ID | Date | Deviation | Sanctioned by |
|---|---|---|---|
| {D1} | {YYYY-MM-DD} | {deviation and reason} | {User or the actor with the decision right} |

## Quality Review

**Status:** pending | in progress | proceed | blocked

**Current judgment:** {holistic assessment of the currently valid artifacts and evidence}

### Applied Review Methods

| Method | Selected scope | Evidence | Findings | Limits |
|---|---|---|---|---|
| {review method} | {objects, peer scope, traversal depth, or other selected boundary} | {inputs and reproducible result} | {observed issues or no finding} | {data, semantic, or analysis limits} |

Verification is fully automated where a command can decide it. Quality reviews the commands and results that the owners recorded, and executes a check itself only when a recorded result cannot support its judgment, recording the reason in the table above. Quality reads each proof row of standing rule 5 against the probe it describes.

Quality communicates its `proceed` judgment and supporting evidence directly to the Project Manager before the Project Manager presents the verified outcome for validation. Another actor's forwarded claim does not establish Quality's decision.

### Open Quality Issues

Keep this table synchronized with currently open issues. For each issue, Quality transfers current responsibility to the owner of the affected artifact. When Quality confirms the required outcome, update the affected artifact or evidence and remove the resolved row. At closure this table contains `None`.

| Artifact | Current issue | Required outcome |
|---|---|---|
| {artifact} | {observable issue} | {positive condition needed for proceed} |

## User Validation And Approval

**Recorded by:** Project Manager<br>
**Status:** pending | accepted | changes requested | not applicable

Quality's `proceed` judgment verifies that the migration is ready for validation; it does not validate user value. For an included validation, the Project Manager presents the observable outcome after receiving Quality's direct judgment and evidence. The User communicates the validation decision directly to the Project Manager, who records the decision and evidence. Another actor's forwarded claim does not establish the User's decision. If the User requests changes, the Project Manager transfers responsibility to an included artifact owner that can produce the required outcome.

Current responsibility remains with the User from Quality's handoff until the validation decision is recorded.

Set this artifact to `not applicable` only when the User explicitly delegates validation of the finished outcome and that delegation is recorded in its artifact row. Operation mode does not delegate validation. In unattended mode, keep it `pending` until the User returns.

**Decision and evidence:** {user decision and reference | explicit User delegation from the artifact row and statement that User validation did not occur}

## Closure

**Status:** pending | accepted | closed

- [ ] Every included artifact or gate has terminal status and completion evidence.
- [ ] Intent and outcome are `approved`.
- [ ] Quality has recorded a `proceed` judgment.
- [ ] Open Quality Issues contains `None`.
- [ ] User validation is `accepted`, or its `not applicable` status and explicit User delegation are recorded in the artifact row.
- [ ] The original program no longer needs to stay runnable, or the User decided how long it stays.
- [ ] The feature branch is squash-integrated into `{integration branch}`, or the `Version control` row is `not applicable` with its recorded reason.
- [ ] Current blocker is `none`.
- [ ] The observable outcome is demonstrated.
- [ ] The Project Manager ran the `syspilot.contract-statistics` skill after validation and the record exists in `.syspilot/stats/`.

**Final outcome:** {accepted result, integration reference, or reason for closure without integration}
