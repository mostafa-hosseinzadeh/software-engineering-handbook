# Requirement template

Copy the block below into `<requirements.path>/<ID>-<short-title>.md` ([REQ-02](../requirements.md#req-02--keep-one-file-per-requirement-in-the-documentation-repository)). Keep every heading; write "None" under a heading that does not apply, so readers know it was considered. Remove the comments in angle brackets.

```markdown
# R-0042 — <Short title>

- **Status:** draft <!-- draft | agreed | implemented | superseded by R-xxxx | withdrawn -->
- **Owner:** <person who decides and accepts>
- **Related:** <affected or related requirement IDs, issues, prototypes, decision records>

## Problem

<Who has the problem, what they are trying to do, what it costs them today, and the source of this information.>

## Goal

<The outcome that shows the problem is solved, measurable where possible.>

## Functional requirements

- **FR-1:** The system must <one capability>.
- **FR-2:** ...

## Acceptance criteria

- **AC-1 (FR-1):** Given <context>, when <action>, then <observable result>.
- **AC-2 (FR-1, error case):** Given ..., when ..., then ...

## Non-functional requirements

<Walk through the non-functional requirements catalog; for each relevant quality give a target and how it is measured, or write "No change".>

- **NFR-1 (performance):** ...

## Constraints

<Technical, legal, budget or schedule limits, each with its reason.>

## Assumptions

<What is presumed true without confirmation. Each one is accepted by the owner.>

## Out of scope

<What this requirement deliberately does not cover.>

## Open questions

- [ ] <Question> — <who can answer>

## Revision history

| Date | Change | Reason | Agreed by |
| --- | --- | --- | --- |
| YYYY-MM-DD | Created | | |
```
