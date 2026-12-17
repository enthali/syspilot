# Coding Guidelines

**Owner: Quality.** Quality maintains these guidelines and changes them only after agreement with the User. Anyone can propose a change.

These guidelines apply to everyone who changes code or tests. A review finding that rests on a guideline names the rule by its number and the deviation.

1. **Verify bidirectional traceability between specifications and the code and tests that implement and verify them.** A reviewer can navigate from changed behavior to the relevant specification and verification, and back. This does not require a requirement ID in every function.
2. **Document interface behavior and non-obvious decisions.** Document the behavior and constraints of affected interfaces. Explain why when an implementation decision is not obvious from the code.
3. **Keep one authoritative source for each rule.** Refer to it rather than restating the rule. Before updating a duplicate, check whether it can be replaced by a reference. Code and tests implement or verify specified behavior; they are not competing statements of the rule. Automated tests verify executable behavior and machine-checkable structural invariants, not the wording of explanatory prose.
