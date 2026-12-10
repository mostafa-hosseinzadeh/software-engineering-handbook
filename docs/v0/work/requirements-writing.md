# Requirements writing

Knowledge task: turn a need into an agreed, testable requirement file. It changes no code.

- **Typical request:** "Write up the requirement for partial refunds."
- **Requirement:** the need as the requester stated it, and who owns the decision.
- **Read:** [requirements engineering](../lifecycle/requirements.md) (REQ-01 to REQ-09), the [non-functional requirements catalog](../lifecycle/non-functional-requirements.md), the [requirement template](../lifecycle/templates/requirement.md), [WORK-05](README.md#work-05--knowledge-tasks-change-nothing-and-show-their-evidence). In brownfield systems, the existing requirements and [business documentation](business-documentation.md) of the area.
- **May change:** requirement files and the requirements index only.
- **Must not change:** code, tests or configuration; agreed requirements except through a revision ([REQ-08](../lifecycle/requirements.md#req-08--change-requirements-through-revisions-never-silently)).
- **Before starting:** the owner who will agree to the requirement, and the sources to consult (people, existing behavior, documents, regulations).
- **Deliver:** a requirement file with the next free ID, its problem, functional requirements, acceptance criteria, non-functional requirements, constraints, assumptions, out-of-scope items and open questions; the requirements it affects.
- **Done when:** the [review checklist](../lifecycle/requirements.md#requirement-review-checklist) passes, open questions are answered or accepted as assumptions, and the owner's agreement is recorded (status `agreed`).
- **Review focus:** is every statement testable and sourced, is the problem separate from the solution, were business rules invented instead of asked, is anything missing (errors, permissions, existing data)?
