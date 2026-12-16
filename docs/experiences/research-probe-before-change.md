# Research Before the Change: A Probe That Ends in Evidence

**Topic:** Using a Research actor in an isolated worktree as a cheap probe before opening a Change Contract

## Versions

| Component | Version |
|-----------|---------|
| syspilot | 0.12.0 |
| Jarvis | 0.39 – 0.42 |

---

## The Situation

A Change Contract is the right tool once I know what I want. It is a heavy tool when I don't. Writing scope, Requirements and acceptance checks for an idea that turns out to be impossible wastes a whole Contract, and the Project Manager has to reason about something nobody has tried yet.

Most of my Jarvis work depends on how the Agent Host Protocol (AHP) actually behaves: steering a pending message, batching in place, whether a queued notification keeps its ID. The documentation tells me what should happen. Only a live session tells me what does.

## What I Do

I open `Research@Lab` in its own `@Lab` worktree and ask a question. Research runs the probe against a live session, writes down what happened, and stops. There is no Contract, no branch discipline and no review round. The worktree is isolated, so nothing it touches can leak into the product.

The rule that keeps this cheap: **the output is evidence, not production code.** A probe ends in one of two ways:

- **A clean stop.** "This does not work" or "this is not worth it", with the evidence. That is a good result. It cost an afternoon instead of a Contract.
- **A verified proposal.** What to change, plus runtime evidence that the mechanism holds. I hand this to the Project Manager, who opens a tightly scoped Change Contract from it.

Research does not hand over a patch to merge. If the probe produced code, that code is a scratch artifact that proved a point. The Developer writes the real one under the Contract.

## What It Looked Like

Looking back through the Jarvis change history, the pattern shows up again and again:

- The actor session reset action (K123) was proposed after Research live-verified `disposeSession` against AHP.
- Direct batch message delivery (K98) rests on live verification of in-place batching in protocol 1.2.0, including that consumed message IDs are not reused.
- The automations, reminders and heartbeats Contract (K96/K97) and the Actors-tree recent files Contract (K95) both started as Research proposals.
- The autodelivery opt-out release was gated on two Research verifications: AHP steering of a pending message, and queued notification IDs surviving. The Contract could not ship before they were in.
- The contributing guide (K112) came out of Research analysing an external, code-only pull request.

In each case the Contract that followed was smaller and better aimed than it would have been without the probe, because the open question was already answered.

## What to Watch Out For

**Don't let the probe grow into the implementation.** The moment Research starts producing something I'd want to merge, the work belongs in a Contract. Without one it has no scope, no review and no trace.

**Write the negative result down too.** A stop with no evidence just gets re-asked in three weeks. The findings go into the repository next to the other evidence, so the next question starts from them.

**Gate on the probe when the platform is the risk.** When a release depends on behavior I can't read from a spec, I make the probe an explicit precondition of the Contract rather than hoping.

## The Payoff

The Project Manager receives a proposal with proof attached instead of an idea with a hope attached. Contracts get smaller, and dead ends cost an hour rather than a release. I find it makes me braver about asking odd questions, because asking one no longer commits the team to anything.
