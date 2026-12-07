Migration Contract
==================

.. req:: Migration Contract Example
   :id: SYSP_REQ_MIGRATION_CONTRACT
   :status: approved
   :implements: SYSP_US_MIGRATION_CONTRACT
   :specializes: SYSP_REQ_CONTRACT_DOCUMENTS
   :realized_by: docs/Example Contracts/migration.md

   Syspilot shall provide an optional Migration Contract example for moving a
   codebase from one language to another. The example shall live at
   ``docs/Example Contracts/migration.md`` and shall be listed in that folder's
   registry. A project that keeps its own copy of the Contract has it identical to
   the example and lists it in its own registry. It shall:

   - declare the inherited process fields and shared rules, require Change and
     Contract Documents, and gain adopter authority only when installed;
   - define eight phases in order: feasibility, judge, map and rules, stress
     test, translation, compile, run and behavior matching, post-parity; each
     phase shall start only after its own User-owned sign-off gate is
     ``approved``, and ``Contract release`` shall not stand for any phase gate;
   - give each of the nine existing Actors its role in the artifact table and
     add no Actor for migration;
   - state the standing rules: the rulebook
     is read-only inside any loop and amended only between batches; reviewers
     are adversarial, separate from the implementer and read-only; a failure
     seen repeatedly is treated as a rule defect; the old code is the
     specification and stays runnable until behavior matching is done; an
     unknown case takes the most conservative translation with a greppable
     marker; and an expensive check runs only in its own phase;
   - require a judge validated against the original code and against
     deliberately defective variants before translation starts;
   - require the scenario format of the judge to carry arguments and input as
     bytes, so that a case with invalid text can be written down, and let
     phase 6 record a limit of the evidence for such an input channel when the
     operating system or the harness cannot send it;
   - have phase 1 show how enough is measured: a coverage table of each
     command, each option and each documented value of it, with the scenario
     that covers it or the reason none does; a record of how the defective
     variants were chosen (by source file and by class of branch), with each
     variant that changes no behavior marked equivalent and reasoned; the
     exception that a divergence row caused by a nondeterminism of the original
     stays in force during validation and is named in the evidence; the place of
     the notes on internal-bound tests, of the proposals for new divergences
     and of a divergence class that the project adds (the description file of
     the judge, because the rulebook does not exist in phase 1); and that a
     proposal enters the list only after the User confirms it;
   - have the gap inventory of phase 2 list each input channel that the source
     reads (arguments, standard input, files and environment), so that a
     channel is a row before phase 6 and an unclassified one is an ``UNKNOWN``
     row;
   - provide a rulebook template, a gap-inventory template with fixed columns,
     a deviation log and an evidence manifest whose results use the values
     ``passed``, ``failed``, ``unsupported`` and ``not verified``;
   - require the evidence manifest to record, besides the per-phase fields, the
     source language, the target language, the migration mode (structure
     preserving or redesign, as decided in phase 0), the environment with the
     toolchain versions used, and the licence of every generated artifact;
   - define in phase 2 the formats of the edge list, the node list, the order and cycle files,
     the optional groups file, the work manifest and the ``--sub`` substitution
     (rules apply one after the other, in order, and must not overlap), in the
     words of ``SYSP_REQ_MIGRATION_MAP``, so that the order can be computed by
     hand when the skill is absent; and name a Syspilot checkout with the skills
     ``syspilot.migration-map``, ``syspilot.migration-check`` and
     ``syspilot.contract-statistics`` (the closure record) as a prerequisite;
   - make the three commands a duty: ``mark`` writes the manifest rows for
     ``target none``, ``scaffold`` and ``support`` in phase 2, ``status`` is the
     queue of phase 4 and its count goes in the Gate 5 request, ``status``
     alone never supports Gate 5 (it reads that a file exists, not that it is
     finished: the request also shows ``missing 0`` and no ``empty`` line, the phase 4 review
     evidence, and a Deviation Log reason for every ``none`` row), and the Project
     Manager runs ``check`` before every gate request, puts its result in the
     request, and a failing check stops the request; when the skills are
     absent, the recorded hand computation stays the fallback; and state that
     ``check`` does not read who set a gate and does not read the User's
     confirmation of expected divergences, which stay with Quality and the
     commit history, and that it replaces no gate;
   - start the procedure of the evidence row of each proof of the rule 5 blocks
     with ``probe: gate 3``, ``probe: gate 4`` or ``probe: gate 6``, so that
     ``check`` can bind the row to its gate; the first proof belongs to Gate 3,
     or to Gate 4 when Gate 3 is ``not applicable`` (redesign); a waiver is a
     Deviation Log entry ``rule 5 waiver gate N`` for that gate only and
     covers a proof row whose result is ``not verified``, never a missing row;
     a repeated proof after ``failed`` names the commit of the failed row in
     its ``limits``; for a target without a build step the second proof stays,
     only the lift and return of the compiler block fall away, and its
     ``limits`` say so;
   - define once, in one section, a profile for small migrations, fewer than
     20 source units (19 or fewer) by the phase 0 count, chosen by the User at
     Gate 1 and recorded as a migration fact, ended at the first gate after
     phase 2 that is not ``not applicable`` (Gate 3, or Gate 4 for a redesign)
     when the manifest holds 20 units or more; a unit row with target ``none``
     counts as a unit, scaffold and support rows do not; the profile collects the existing omissions for small size
     and relaxes no gate, no standing rule, no proof of the blocks, no judge
     validation and none of the three commands, because each command costs less
     than the hand work it replaces;
   - state that a Change Contract for work on parts that are not migrated has
     its own owner and gates and changes no phase or gate of the migration;
   - require proof that the blocks of standing rule 5 work: the Admin tries,
     with a harmless probe (a disposable copy or a command without effect), one
     command of each blocked class (compiler, long test run, mutating version
     control, plus any class the adopter adds) and records the refusal as an
     evidence manifest row before the Gate 3 request and before the first
     phase 6 fix loop; a block counts only if it refuses the class by its
     effect, so the row names a bypass tried (an absolute path or an alias) and
     its refusal; the second proof also shows that the compiler block lifts for
     the build owner in phase 5 and returns after it; Quality reads the row
     against the probe; each proof holds
     only at the time of the probe; the gate stays a User row; a waiver is a
     Deviation Log entry with a reason, confirmed by the User at the gate, with
     the manifest result ``not verified``, and a silent omission is an error;
     a probe in which a command is not refused and no waiver is intended
     records the result ``failed`` and the phase does not start; the build
     owner's rebuild and a commit at the end of a batch are not inside a
     blocked loop;
   - list the verdicts of the stress test comparison as rulebook right, native
     right, native wrong, both defensible and both wrong, and queue an
     amendment for each gap, each ``both wrong`` and each ``native right``;
   - state that a block of standing rule 5 that covers only the processes
     started through it is a block only for those processes, and have the
     ``limits`` field of a proof row say how the commands of the agents are
     routed through the block and whether anything forces that routing;
   - name in phase 6 who edits the port (the Developer) and who judges and sorts
     (the Tester, who edits no port file); know only two kinds of difference, a
     port defect and a difference for the User to decide in class ``hidden``
     (a quirk of the original or a limit of the target language), and close no
     difference under another label; end the phase when every judge test passes
     or is skipped as ``hidden``, the judge reporting ``hidden`` as skipped, and
     record the judge counts, the count of the original suite on the original,
     and the count of its portable tests on the port, each with its own total;
   - define in phase 7 the marker ``BUG(port)`` as a defect of the source that
     the port repeats, give an expected-divergence entry only for a fix that
     makes the port differ from the original, require in the phase evidence the
     review of every marker edit and, for each ``BUG(port)`` that stays, a
     command that shows the same result of the original and the port, and let
     the Project Manager check ``Intent and outcome`` and set ``Migration
     Facts`` to ``complete`` before the final review of Quality;
   - leave the configured source names out of every tracked file except the
     repository notice; and
   - keep the proof of the blocks as text only; it names no tool or settings
     file.

   For work on the example itself, Syspilot's own development, the example
   text is not the place: when the findings of one trial run at the text are
   fixed and they number 10 or more, or the fix changes a standing rule, a gate
   row or a format block, a fresh actor (fresh session, no shared history)
   makes a confirmation run at the changed text before the Change closes, and
   the Change Contract records it in general terms. Such a confirmation run
   does not count against the limit of five runs of the Change; at most three
   such runs are made, and the record names the revision of the text that was
   checked. The User reviews the threshold after the first uses.

.. vc:: Migration Contract is listed and installable
   :id: SYSP_VC_MIGRATION_CONTRACT_1
   :status: approved
   :verifies: SYSP_REQ_MIGRATION_CONTRACT

   The example exists in its Contract folder and registry (and so does any own copy), the Setup
   selection table lists it as optional with its dependencies, and the
   documentation builds without warnings.

.. vc:: Migration Contract has eight phases with User gates
   :id: SYSP_VC_MIGRATION_CONTRACT_2
   :status: approved
   :verifies: SYSP_REQ_MIGRATION_CONTRACT

   The artifact table has one phase row and one User-owned gate row for each of
   the eight phases, and states that Contract release replaces no gate.

.. vc:: Migration Contract assigns the nine Actors and adds none
   :id: SYSP_VC_MIGRATION_CONTRACT_3
   :status: approved
   :verifies: SYSP_REQ_MIGRATION_CONTRACT

   Each of the nine existing Actors owns at least one row; no other owner
   appears; no tenth role card exists.

.. vc:: Migration Contract carries the standing rules and templates
   :id: SYSP_VC_MIGRATION_CONTRACT_4
   :status: approved
   :verifies: SYSP_REQ_MIGRATION_CONTRACT

   The text states each standing rule, the judge validation, the Change
   relation, the rulebook and inventory templates, the deviation log and the
   four result values; a reviewer's recorded reading confirms each against this
   requirement.

.. vc:: Migration Contract manifest records language, mode, environment and licences
   :id: SYSP_VC_MIGRATION_CONTRACT_6
   :status: approved
   :verifies: SYSP_REQ_MIGRATION_CONTRACT

   The evidence manifest of the Contract names source language, target language,
   migration mode, environment with toolchain versions, and the licence of each
   generated artifact, and the template shows where each is entered.

.. vc:: Configured source names appear only in the notice
   :id: SYSP_VC_MIGRATION_CONTRACT_5
   :status: approved
   :verifies: SYSP_REQ_MIGRATION_CONTRACT

   A search of the tracked files for the configured source names finds them
   only in the repository notice.

.. req:: Migration Map Skill
   :id: SYSP_REQ_MIGRATION_MAP
   :status: approved
   :implements: SYSP_US_MIGRATION_CONTRACT
   :specializes: SYSP_REQ_MIGRATION_CONTRACT
   :realized_by: .github/skills/syspilot.migration-map/scripts/migration_map.py

   The skill ``syspilot.migration-map`` shall compute, deterministically and
   with the standard library only, the migration order and the work manifest
   from an edge list. It shall not extract edges from source code, because
   that depends on the language. Its script has four subcommands.

   ``order --edges FILE --out DIR [--nodes FILE] [--groups FILE]``

   - ``--edges`` is tab-separated with the header ``from`` and ``to``; each row
     means that ``from`` depends on ``to``. Duplicate rows count once.
   - ``--nodes`` lists one path per line, so files without edges are part of
     the order; without it the nodes are those named in the edges. When given,
     an edge naming a path that is not listed is an error.
   - ``order.txt`` has the first line ``# migration order, a batch on each line,
     prerequisites before dependents``; then one batch per line, its paths sorted and joined
     by a tab. A batch is a strongly connected component. A batch comes after
     every batch it depends on; batches that do not depend on each other are
     ordered by their first path, so the same input gives the same bytes.
   - ``cycles.txt`` has the first line ``# strongly connected components > 1
     file: N`` and then one line per component of more than one path, sorted
     as in ``order.txt``. An edge from a path to itself is not a cycle.
   - ``--groups`` is tab-separated, one ``path`` and ``group`` per row, covering
     every node. The script then also writes ``group-cycles.txt`` in the same
     form for the graph of groups, ignoring edges inside a group; its first
     line reads ``# strongly connected components > 1 group: N``.

   ``manifest --order FILE --out FILE --sub OLD=NEW [--sub OLD=NEW ...]``

   - It reads ``order.txt``, skips blank and ``#`` lines, and writes a
     tab-separated file with the header ``source`` and ``target`` and one row
     per path in order. Each ``--sub`` is a plain string replacement applied
     in the given order.
   - It refuses to write when a target equals its source.

   ``status --manifest FILE --root DIR``

   - It reads the work manifest and prints to standard output ``done N``,
     ``missing M`` and then one line ``missing`` and the target, separated by
     a tab, for each missing target, in manifest order. A row whose target is
     ``none`` counts as done; any other row counts as done when its target,
     resolved under ``DIR``, is a regular file that is not empty (a directory
     does not count). An empty file is neither done nor missing: when at least
     one target is an empty file, the report continues with ``empty E`` and one
     line ``empty`` and the target, separated by a tab, for each such target;
     without an empty target these lines stay out. It reads existence and size
     and nothing else about the content, so an unfinished file that is not
     empty counts as done; the skill guidance says that ``status`` alone does
     not support Gate 5. Scaffold and support rows are counted like unit rows.
   - It exits 0 for any report, also when files are missing.

   ``mark --manifest FILE [--none SOURCE ...] [--scaffold TARGET ...] [--support TARGET ...]``

   - ``--none`` sets the target of each listed unit row to ``none``; a row that
     already has ``none`` is left as it is.
   - ``--scaffold`` and ``--support`` append one row each after the last row,
     with ``scaffold`` or ``support`` in the ``source`` column and the path in
     the ``target`` column. A row is a duplicate when any row of the manifest,
     or an earlier row of the same call, already has the same target, whatever
     its ``source`` value; this covers the same row twice.
   - A ``--none`` source must equal the ``source`` of exactly one row whose
     source is not ``scaffold`` or ``support``; those two words are reserved
     source values.
   - A target is a relative path with ``/`` as separator. An empty path, an
     absolute path and a path with a ``..`` segment are errors, for ``mark`` and
     for ``status``.
   - It needs at least one option, an option given twice is an error, it
     applies all of them or none, and keeps the
     header and the order of all other rows.

   All subcommands shall exit non-zero, write a diagnostic to standard error
   and create no output file for a missing input, a row without two columns, a
   missing header, a node missing from ``--groups``, an unlisted edge node
   with ``--nodes``, or a ``--sub`` without ``=`` or with an empty left side, and, for ``mark``, a
   ``--none`` source that is no unit row, an appended row that is a duplicate, a path that is empty, absolute or has a
   ``..`` segment, and a call with no option; for ``mark`` nothing is written then.
   The skill guidance shall state that edge extraction stays with each
   migration, checked by two separate reviewers, and shall match the tested
   behavior.

.. vc:: Order puts dependencies first and is deterministic
   :id: SYSP_VC_MIGRATION_MAP_1
   :status: approved
   :verifies: SYSP_REQ_MIGRATION_MAP

   Fixtures with a chain, independent files, an isolated file given through
   ``--nodes`` and duplicate edges give the expected ``order.txt``; two runs
   give identical bytes.

.. vc:: Cycles are batches and self-edges are ignored
   :id: SYSP_VC_MIGRATION_MAP_2
   :status: approved
   :verifies: SYSP_REQ_MIGRATION_MAP

   A fixture with a three-file cycle gives one batch and one ``cycles.txt``
   line; a self-edge gives neither.

.. vc:: Group cycles are reported separately
   :id: SYSP_VC_MIGRATION_MAP_3
   :status: approved
   :verifies: SYSP_REQ_MIGRATION_MAP

   A fixture without file cycles but with a cycle between two groups gives an
   empty ``cycles.txt`` and a ``group-cycles.txt`` with that cycle.

.. vc:: Manifest follows the order and refuses unchanged targets
   :id: SYSP_VC_MIGRATION_MAP_4
   :status: approved
   :verifies: SYSP_REQ_MIGRATION_MAP

   A fixture gives the expected ``source`` and ``target`` rows in order; a
   substitution that leaves a target equal to its source exits non-zero and
   writes no file.

.. vc:: Migration map failures are explicit and leave no output
   :id: SYSP_VC_MIGRATION_MAP_5
   :status: approved
   :verifies: SYSP_REQ_MIGRATION_MAP

   Each listed error case exits non-zero with a diagnostic and no output file.

.. vc:: Migration Contract formats agree with the migration map skill
   :id: SYSP_VC_MIGRATION_CONTRACT_7
   :status: approved
   :verifies: SYSP_REQ_MIGRATION_CONTRACT

   The formats of ``edges.tsv``, ``nodes.txt``, ``order.txt``, ``cycles.txt``, ``manifest.tsv``,
   the groups file and the ``--sub`` rules in the Contract match the formats that
   ``SYSP_REQ_MIGRATION_MAP`` and the skill guidance state.

.. vc:: Migration Contract requires proof of the rule 5 blocks
   :id: SYSP_VC_MIGRATION_CONTRACT_8
   :status: approved
   :verifies: SYSP_REQ_MIGRATION_CONTRACT

   The Contract requires the probe proof, tied to its gate by
   ``probe: gate N``, before the Gate 3 request (Gate 4 for a redesign) and before the first phase 6 fix loop, name the Admin as prover and
   Quality as reader of the row, state that a proof holds only at probe time,
   state that a block counts only if it refuses by effect with a bypass named
   in the row, state that the second proof shows the compiler lift and return,
   state the waiver form, and are identical.

.. vc:: Migration Contract makes the three commands a duty and names the limit of check
   :id: SYSP_VC_MIGRATION_CONTRACT_9
   :status: approved
   :verifies: SYSP_REQ_MIGRATION_CONTRACT

   The Contract states, ``mark`` in phase 2,
   ``status`` as the queue of phase 4 and its count in the Gate 5 request, and
   ``check`` as the duty of the Project Manager before every gate request with
   its result in the request; it states that ``status`` alone never supports Gate 5
   and what the request shows instead (``missing 0`` and no ``empty`` line, among others); it states the hand computation as fallback;
   it states the two points that ``check`` does not read and that it reads only that
   a probe row exists, not what it proves; it states the waiver form and the retry
   reference; it states the Gate 4 case and the no-build case of the second proof;
   it requires ``probe: gate N`` at the start of
   the procedure of the rule 5 proof row; and it names both skills in the
   prerequisite.

.. vc:: Migration Contract defines one small-migration profile
   :id: SYSP_VC_MIGRATION_CONTRACT_10
   :status: approved
   :verifies: SYSP_REQ_MIGRATION_CONTRACT

   The Contract holds one section for the profile with its threshold, who
   chooses it and when, the migration fact that records it, when it ends, the
   list of relaxations, and the list of what it does not relax. The single
   clauses elsewhere that name a small size refer to the section and do not
   state their own threshold. A migration fact row records the profile. The
   section says that 19 units or fewer is small and 20 is not, which rows
   count as units, and that the end is decided at Gate 4 when Gate 3 is
   ``not applicable``.

.. vc:: Confirmation run after a large fix wave is required for the Contract's own development
   :id: SYSP_VC_MIGRATION_CONTRACT_11
   :status: approved
   :verifies: SYSP_REQ_MIGRATION_CONTRACT

   For every Change that edits the Migration Contract text after a trial run,
   the Change Contract's findings table shows, for each run, the number of
   findings fixed and whether a standing rule, a gate row or a format block
   changed; where the threshold is met, a confirmation run by a fresh actor is
   recorded before closure, with the revision it checked; such runs do not count
   against the limit of five runs and are at most three. Quality reads this at
   its review. The example text itself does not state the rule.

.. vc:: Judge scenarios carry arguments and input as bytes
   :id: SYSP_VC_MIGRATION_CONTRACT_12
   :status: approved
   :verifies: SYSP_REQ_MIGRATION_CONTRACT

   The Phase 1 text states that the scenario format carries arguments and
   input as bytes, for example hex encoded, and that a harness that reads them
   as text cannot test invalid text. The Phase 6 text states that an input
   that the operating system or the harness cannot send is recorded as a limit
   of the evidence.

.. vc:: Phase 1 states its measures and phase 2 lists input channels
   :id: SYSP_VC_MIGRATION_CONTRACT_13
   :status: approved
   :verifies: SYSP_REQ_MIGRATION_CONTRACT

   The Phase 1 procedure asks for the coverage table, the record of how the
   defective variants were chosen and which are equivalent, the nondeterminism
   exception of the validation run with its naming in the evidence, the place of
   notes, proposals and project classes, and the User's confirmation of a
   proposal. The Phase 2 procedure asks the gap inventory for each input channel
   of the source. The acceptance tests read the procedure text and fail on the
   text before this change.

.. vc:: Stress test verdicts are complete and rule 5 states the reach of a block
   :id: SYSP_VC_MIGRATION_CONTRACT_14
   :status: approved
   :verifies: SYSP_REQ_MIGRATION_CONTRACT

   The Phase 3 procedure lists the five verdicts and queues an amendment for a
   gap, a ``both wrong`` and a ``native right``. Standing rule 5 states that a
   block covering only the processes started through it is a block only for
   those processes, and asks the ``limits`` field for the routing; the rule
   names no tool. The acceptance tests fail on the text before this change.

.. vc:: Phase 6 and phase 7 name their owners, classes, counts and evidence
   :id: SYSP_VC_MIGRATION_CONTRACT_15
   :status: approved
   :verifies: SYSP_REQ_MIGRATION_CONTRACT

   The Phase 6 procedure names the Developer as the editor of the port and the
   Tester as the judge, knows the two kinds of difference, reports ``hidden`` as
   skipped, and keeps the count of the port over the portable tests with its own
   total; the phase row and the divergence template agree with it. The Phase 7
   procedure defines ``BUG(port)`` as the template does, asks for the review
   record and the equal-result command, and names the Project Manager for
   ``Intent and outcome`` and ``Migration Facts``. The acceptance tests fail on
   the text before this change.

.. vc:: Status counts from disk and mark writes the special manifest rows
   :id: SYSP_VC_MIGRATION_MAP_6
   :status: approved
   :verifies: SYSP_REQ_MIGRATION_MAP

   ``status`` on a manifest with files present, files missing and ``none``
   targets prints the counts and the missing targets in manifest order and
   exits 0, and prints no ``empty`` line. With an empty target file it counts
   that file neither as done nor as missing and adds ``empty E`` and one
   ``empty`` line for it. ``mark`` sets ``none``, appends ``scaffold`` and ``support`` rows
   and leaves all other rows unchanged; each listed ``mark`` error case exits
   non-zero with a diagnostic and leaves the manifest unchanged.

.. req:: Migration Check Skill
   :id: SYSP_REQ_MIGRATION_CHECK
   :status: approved
   :implements: SYSP_US_MIGRATION_CONTRACT
   :specializes: SYSP_REQ_MIGRATION_CONTRACT
   :realized_by: .github/skills/syspilot.migration-check/scripts/migration_check.py

   The skill ``syspilot.migration-check`` shall read a committed Migration
   Contract instance (Markdown) and report violations of five checks,
   deterministically and with the standard library only. It shall only read:
   it edits no file, sets no gate and replaces no gate or User entry. Its
   command is ``check --contract FILE [--request-gate N]``. It reads the table
   of the section ``Artifacts, Ownership And Process Gates`` by the first cell
   of a row (``Gate N`` and ``Phase N``), the tables of the sections ``Phase
   Evidence`` and ``Deviation Log``, and nothing else. A row of Gate 0 to 7 or
   Phase 0 to 7 that is missing is a ``STATUS`` violation at the line of the
   section heading, and a second row for the same gate or phase is a
   ``STATUS`` violation at the line of the second row. A table cell ends at a
   ``|`` that is not written ``\|``, also inside a backtick span.

   - **Gate order.** A gate row is ``approved`` only when the row of the phase
     before it is ``complete`` or ``not applicable``, every earlier gate is
     ``approved`` or ``not applicable``, and, for Gate 0, ``Contract release``
     is ``approved``. A phase row is ``complete`` only when its own gate is
     ``approved``.
   - **Status values.** The status of a gate row is ``pending``, ``approved``
     or ``not applicable``; of a phase row ``pending``, ``complete`` or ``not
     applicable``; a text after ``not applicable`` in parentheses is allowed.
     The result of a Phase Evidence row is one of ``passed``, ``failed``,
     ``unsupported`` and ``not verified``.
   - **Evidence.** Every phase row that is ``complete`` has at least one Phase
     Evidence row with all five fields filled. The last evidence row of the
     phase that is not a probe row decides: ``failed`` is a violation;
     ``unsupported`` or ``not verified`` is a violation unless a Deviation Log
     row names the phase as ``phase N``, because the phase would count as
     passed. A probe row never decides the result of a phase.
   - **Probe.** The procedure of a probe row starts with ``probe: gate 3``,
     ``probe: gate 4`` or ``probe: gate 6`` and binds the row to that gate; a
     row never counts for another gate. The gate that needs the first proof is
     Gate 3, or Gate 4 when Gate 3 is ``not applicable``; the second is Gate 6.
     When one of these gates is ``approved``, it needs a probe row for itself,
     and the last such row decides: ``passed`` is enough; ``failed`` is a
     violation; ``not verified`` or ``unsupported`` is enough only with a
     Deviation Log row that contains ``rule 5 waiver gate N`` for that gate,
     and a waiver never replaces a missing row. A probe row has all five
     fields filled, and its Phase cell is ``2`` for the proofs of Gate 3 and
     Gate 4 and ``5`` for the proof of Gate 6; this includes ``limits``, so that a proof for a target
     without a build step, where Phase 5 is ``not applicable``, cannot leave
     the reason out. A probe row after a ``failed`` row for the same gate has
     the commit field of that row in its ``limits``. Position: the row for
     Gate 3 or Gate 4 stands before every evidence row of a phase from 3 (or
     from 4) on; the row for Gate 6 stands after every evidence row of the
     Phases 0 to 5 and before every row of Phase 6 and later. A row that is
     missing, or whose procedure does not start with the plain text
     ``probe: gate N``, is reported with a message that names this form, since
     Markdown marks around it (backticks, bold) hide it from the check. The
     check reads only that the rows exist and that these fields are filled, not
     what a proof shows or why.
   - **Deviation Log.** Every row has all four fields filled and a unique ID.

   With ``--request-gate N`` (N from 0 to 7), the five checks run, and the
   preconditions of the gate that is about to be requested are checked as if
   it were ``approved`` now: Gate N must be ``pending`` (a request for a gate
   that is already ``approved`` or ``not applicable`` is a ``GATE-ORDER``
   violation); the gate order, evidence and probe rules above apply to it as
   they do to an ``approved`` gate, including the evidence of the phase before
   it. The violations are reported at the line of the Gate N row. The mode
   edits nothing and sets no gate.

   It prints one line per violation to standard output, ``LINE: CODE: text``,
   with the line number in the file and the code ``GATE-ORDER``, ``STATUS``,
   ``EVIDENCE``, ``PROBE`` or ``DEVIATION``; the order is by line. It exits 0
   when it finds no violation, 1 when it finds any, and 2 with a message on
   standard error when it cannot judge: the file cannot be read, lacks one of
   the three sections, N is not from 0 to 7, or the row of Gate N is missing.
   The skill guidance shall state that the check does not read who set a gate
   and does not read the User's confirmation of expected divergences, and
   shall match the tested behavior.

.. vc:: Check reports no violation on a valid instance and one line per broken check
   :id: SYSP_VC_MIGRATION_CHECK_1
   :status: approved
   :verifies: SYSP_REQ_MIGRATION_CHECK

   A valid instance exits 0 with no output; for each of the five checks, an
   instance broken in that check alone exits 1 with the expected line, code and
   line number. A file that cannot be read, a file without one of the three
   sections, N outside 0 to 7 and a missing Gate N row in request mode exit 2.
   In request mode, a negative test must show: Gate 3 ``pending``, Phase 2
   ``complete``, no probe row for Gate 3, and the output stops the request (exit
   1, ``PROBE`` at the Gate 3 row); and a positive test shows exit 0 with the
   row present. Further tests show the probe rules: a row bound to another
   gate, a repeated first-gate row ahead of a later phase, a waiver for another
   gate, a missing row with a waiver, a ``failed`` row, a retry without the
   commit reference, an empty ``limits``, Gate 4 in a redesign, and a probe row
   last in a phase.

.. vc:: Check only reads
   :id: SYSP_VC_MIGRATION_CHECK_2
   :status: approved
   :verifies: SYSP_REQ_MIGRATION_CHECK

   After any run the checked file is byte-identical, and the skill guidance
   names the two points that it does not read.
