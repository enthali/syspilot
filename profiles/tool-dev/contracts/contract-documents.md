# Contract Documents

A Contract Document is the durable, shared state of a process with a checkable end state. Its fields define what must become true; actors decide how to produce that result. Messages draw attention to the document but do not replace it.

Each process defines its template, applicability, artifacts, ownership, evidence, and closure conditions.

A multi-instance Contract has two parts: **Part 1** defines the durable rules once; **Part 2** is the runtime template, holding the header, Handover log, intent or objective, artifact and gate table, evidence, and closure checklist. Copy only Part 2 and fill in its `Process` field with the project-root-relative path to Part 1. Receivers read Part 1 before acting on the instance. Single-run processes such as Setup keep their rules in the materialized runbook; an in-place living Contract such as `model-considerations.md` keeps its process and current state in one document without spawning instances.

Change and Release instances also record `Assigned crew` in the header and current Jarvis Resource Mutex holds under `Resources`. These are runtime state, not copies of process rules.

## Process Definition

Every process declares:

- the positive condition under which the process applies;
- the location of its canonical template and concrete instances;
- required and tailorable artifact types;
- one owner and explicit completion evidence for every artifact type;
- process gates recorded alongside artifacts, each with exactly one owner who alone may set it;
- initial responsibility and the actor responsible for closure;
- checkable closure conditions.

Open included artifacts determine which owner needs to act. The order in which independent artifacts are completed is not prescribed by the Contract Document.

## State, Not Event Log

A Contract Document contains the currently valid state and the durable outcome. When responsibility, assumptions, blockers, or findings change, their current fields are replaced. Resolved intermediate states do not accumulate in the document; version control preserves their history for retrospective inspection.

Evidence demonstrates the outcome through inspectable artifacts, verification results, and approvals. It does not attempt to reconstruct an actor's internal reasoning or every interaction that produced the result.

A process may declare exactly one bounded exception to this rule: a Handover log that records each responsibility transition as one append-only line. The log explains transitions; it does not replace the header. `Current responsibility` alone is authoritative, and a recipient verifies that field before acknowledging. The log accumulates no other resolved intermediate state — findings, blockers, and assumptions still follow the replace-in-place rule above.

## Ownership And Responsibility

Ownership is durable authority over an artifact type and its content. Responsibility is the temporary duty to maintain the handed-off Contract Document instance. Ownership does not imply exclusive write access to the Contract Document, and responsibility does not transfer authority over another owner's content.

- The process owner owns the process definition and canonical template.
- Each included artifact has exactly one owner who judges its content complete.
- Each process gate has exactly one owner, and only that owner may set it.
- A concrete instance states the owner of each included artifact once, in its artifact table. Section headings and process prose add no second statement of ownership, so a reader finds one owner per artifact in one place.
- When the approved intent widens after an artifact reached a terminal status, the intent returns to `draft` until it is approved again, and each owner whose terminal artifact the wider intent may affect reassesses it: the owner reopens the artifact or records in its row why the evidence still holds.
- The currently responsible actor keeps the document state and owned work current.
- Before a handoff, the currently responsible actor commits the completed owned artifact and current Contract Document state as one consistent version-controlled state.
- The actor then transfers responsibility to the owner of an included artifact that can progress from that state. The handoff replaces the Contract Document's current responsibility with the receiving actor.
- The actor responsible for closure receives the whole-document responsibility before closing the instance.

## Shared Rules Of Every Contract Kind

Every Contract kind in the registry inherits these rules. Each kind states them in Part 1 or, for a single-run process, in its runbook.

1. **Handover log.** The template carries an append-only table `Date | Time | From | To | Note`. The handing-over actor appends one line as the last act before handing over, in the same commit that changes `Current responsibility`, taking `Date` as `YYYY-MM-DD` and `Time` as `HH:MM` in 24-hour local time from the system clock at that moment. The note states what the owner did and the facts that change the next owner's situation; evidence stays in the owner's section and remaining work in the open rows. The handover goes to the next actor that follows from the logical flow of the Contract, and the header stays authoritative. A kind with a short fixed sequence of transitions, such as Setup, carries the table too, and each transition is an entry.
2. **Scope change.** Apply the scope-change rule above when the approved intent widens.
3. **Single ownership statement.** The template names each artifact's owner once, in its owner table, and names no artifact owner in a section heading.
4. **Presenting the Contract for a User-owned gate.** In the step that asks the User to set a User-owned gate, the asking actor presents the Contract document to the User for review within that same step, because the User reviews it before deciding. The default is opening the document in the User's editor; an adopting project may name its own way.
5. **Refresh on acknowledgement.** The receiving actor re-reads its own `context.md`, its role card, the Contract, and the Part 1 document named by `Process` when present. It verifies the committed `Current responsibility` before acknowledging.

## Tailoring

A process describes each tailoring option at the field, row, or section of its canonical Contract template where the choice is made, together with the reason to record and the edit or delete instruction to follow. A concrete instance follows those local instructions and includes the artifacts needed to satisfy its process contract.

Tailoring changes the document shape, not the meaning of an included artifact's completion evidence.

## Contract Composition

One Contract Document may carry multiple goals and observable outcomes only when they share one responsibility, release, validation, and integration boundary.
