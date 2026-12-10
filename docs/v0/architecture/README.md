# Architecture

Rules that follow from a project's chosen architecture, independent of frameworks and languages. A project's architecture is two independent choices, set in [settings](../settings.md#parts-architecture-and-stack-notes):

- **Structural style** (`architecture.style`, exactly one): [monolith](monolith.md), [modular monolith](modular-monolith.md) or [microservices](microservices.md).
- **Patterns** (`architecture.patterns`, any number): [event-driven communication](event-driven.md), [CQRS](cqrs.md), [event sourcing](event-sourcing.md), [sagas](sagas.md).

Read this page, the page for the project's style and the pages for its patterns; skip the rest. Frontend structure (`frontend.style`) is in the [frontend part](../frontend/structure.md).

| Page | Rules | Read when |
| --- | --- | --- |
| This page | ARCH-01 to ARCH-05 | Always |
| [Monolith](monolith.md) | MONO-01 to MONO-04 | `architecture.style` is `monolith` |
| [Modular monolith](modular-monolith.md) | MOD-01 to MOD-06 | `architecture.style` is `modular-monolith` |
| [Microservices](microservices.md) | MSVC-01 to MSVC-07 | `architecture.style` is `microservices` |
| [Event-driven communication](event-driven.md) | EVT-01 to EVT-06 | `architecture.patterns` includes `event-driven` |
| [CQRS](cqrs.md) | CQRS-01 to CQRS-05 | `architecture.patterns` includes `cqrs` |
| [Event sourcing](event-sourcing.md) | ES-01 to ES-06 | `architecture.patterns` includes `event-sourcing` |
| [Sagas](sagas.md) | SAGA-01 to SAGA-05 | `architecture.patterns` includes `saga` |
| [Decision record template](templates/decision-record.md), [architecture document template](templates/architecture-document.md) | — | Recording a decision or documenting the architecture |

## Choosing a structural style

The handbook does not choose a style for a project. This table summarizes the usual trade-offs:

| | Monolith | Modular monolith | Microservices |
| --- | --- | --- | --- |
| Deployed as | One unit | One unit | Many independent units |
| Fits | One team, an early product, boundaries still unclear | Several teams or a growing domain in one deployable; boundaries known | Several teams that must release independently; parts with very different scaling or availability needs |
| Consistency | Local transactions | Local transactions, ideally within one module | Eventual consistency across services; sagas |
| Operational cost | Low | Low | High: pipelines, monitoring, tracing and on-call per service |
| Main risk | Grows into a tangle without boundaries | Boundaries erode if not checked by tools | A distributed monolith: all the cost, none of the independence |

A common path is to start as a monolith or modular monolith, keep boundaries clean, and extract services only when a specific need appears.

## ARCH-01 — Record architecture choices in decision records

**Applies when:** choosing or changing the structural style, a pattern, or any decision that is expensive to reverse · **Enforcement:** review · **Check:** the decision has a record, and `architecture.style` and `architecture.patterns` match it.

Write one decision record per significant decision, from the [template](templates/decision-record.md): the context, the options considered, the decision, and its consequences, good and bad. Store records in the documentation repository under `decisions/` inside `documentation.path`, numbered in order (`0007-use-modular-monolith.md`). Records are never edited after they are accepted; a later decision supersedes them and links back. The settings file states *what* was chosen; the record states *why*.

## ARCH-02 — Choose the simplest structure that meets the requirements

**Applies when:** choosing a style or pattern, or proposing to add one · **Enforcement:** judgment · **Check:** the decision record names the requirement each added piece of complexity serves.

Every style and pattern above the monolith adds cost: more moving parts, eventual consistency, more to operate and to learn. Adopt one only when a stated requirement needs it, such as independent releases for separate teams, very different scaling needs, or a full audit history ([GEN-10](../shared/working-principles.md#gen-10--fit-the-solution-to-the-problem-neither-over-engineered-nor-over-simplified)). "We might need it later" is not a requirement; clean boundaries keep the option open at lower cost.

## ARCH-03 — Check dependency rules with tools

**Applies when:** the style or a pattern defines which code may depend on which · **Enforcement:** tool · **Check:** the pipeline fails when a dependency rule is broken.

Express the style's dependency rules (layers, module boundaries, service contracts) as automated checks: architecture tests, dependency analysis or module visibility features of the language. Rules that only live in documents erode, and reviewers cannot see every import. When a check fails, fix the dependency or change the rule through a decision record; do not add an exception silently.

## ARCH-04 — Document the architecture from the template, with C4 views

**Applies when:** starting a project, or changing its structure · **Enforcement:** review · **Check:** the architecture document exists and matches the code.

Keep one architecture document per system in the documentation repository, based on the [template](templates/architecture-document.md), a trimmed version of the arc42 structure. Its views are C4 diagrams and its design details are UML diagrams, drawn as text ([DOC-07](../shared/documentation.md#doc-07--draw-architecture-with-c4-and-design-with-uml-as-text)). Fill only the sections that carry information; write "None" for the rest. Update it in the same change as the structure it describes ([DOC-02](../shared/documentation.md#doc-02--synchronize-documentation-with-significant-changes)).

## ARCH-05 — Change the architecture deliberately and gradually

**Applies when:** moving between styles, or adding or removing a pattern · **Enforcement:** review · **Check:** the change has a decision record and a plan of small steps, each releasable.

Architecture changes are their own task ([modernization](../work/modernization.md)), never a side effect of a feature or bug fix: an agent that sees a need raises it instead of making it. Migrate step by step: put the new structure beside the old one, move one capability at a time while the system keeps running (the strangler fig approach), and remove the old path only when nothing uses it. Each step is released and verified before the next.
