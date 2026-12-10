# Decision record template

Copy the block below into `<documentation.path>/decisions/<NNNN>-<short-title>.md` ([ARCH-01](../README.md#arch-01--record-architecture-choices-in-decision-records)). Keep it short: one decision per record, usually less than a page.

```markdown
# 0007 — <Decision as a short phrase, for example "Use a modular monolith">

- **Status:** proposed <!-- proposed | accepted | superseded by NNNN | rejected -->
- **Date:** YYYY-MM-DD
- **Deciders:** <people who made the decision>
- **Requirements:** <requirement IDs this decision serves, if any>

## Context

<The problem, the forces at play and the constraints, in a few sentences. Facts, not arguments.>

## Options considered

1. **<Option A>** — <one-line summary>. Good: ... Bad: ...
2. **<Option B>** — ...

## Decision

<The chosen option and the main reason, in one or two sentences.>

## Consequences

<What becomes easier, what becomes harder, what must be done now (follow-up tasks), and what would make us revisit this decision.>
```
