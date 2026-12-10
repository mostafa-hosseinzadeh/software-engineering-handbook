# Architecture document template

One document per system, in the documentation repository ([ARCH-04](../README.md#arch-04--document-the-architecture-from-the-template-with-c4-views)). The structure is a trimmed version of [arc42](https://arc42.org/overview); views are C4 and design details are UML, drawn as text ([DOC-07](../../shared/documentation.md#doc-07--draw-architecture-with-c4-and-design-with-uml-as-text)). Keep every heading and write "None" where a section has nothing to say; link to other documents instead of copying them.

```markdown
# Architecture — <system name>

## 1. Goals and quality priorities

<What the system is for, in a few sentences, and the three to five quality goals that shape the architecture, in priority order, linked to their non-functional requirements.>

## 2. Constraints

<Technical, organizational and legal constraints the architecture must respect, each with its reason.>

## 3. Context

<C4 system context diagram: the system, its users and the external systems it talks to, with a sentence on each relationship.>

## 4. Solution strategy

<The structural style and patterns (matching `architecture.style` and `architecture.patterns`) and the key technology choices, each linked to its decision record.>

## 5. Building blocks

<C4 container diagram, and component diagrams only for containers that need them. For each container: responsibility, technology, owned data, owning team.>

## 6. Runtime scenarios

<Sequence or C4 dynamic diagrams for the few flows that matter most or are hardest to understand: a main business flow, an error flow, a startup or recovery flow.>

## 7. Deployment

<C4 deployment diagram: environments, where each container runs, how they are connected, and what is scaled.>

## 8. Cross-cutting concepts

<How the system handles concerns that span building blocks: security and authorization, error handling, logging and tracing, configuration, caching, background jobs, transactions and consistency, internationalization. Link to the handbook rules the project follows instead of repeating them.>

## 9. Decisions

<A list of decision records with their status.>

## 10. Quality scenarios

<Concrete, testable scenarios for the quality goals in section 1, for example "when one payment provider is down, checkout still accepts orders with the other provider".>

## 11. Risks and technical debt

<Known risks and debt, ordered by priority, each with its impact and planned action.>

## 12. Glossary

<Domain and technical terms, or a link to the project glossary.>
```
