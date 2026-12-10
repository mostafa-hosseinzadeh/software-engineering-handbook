# References

External sources consulted while designing and extending this handbook. They informed its structure and rules; the handbook's own text is authoritative for anyone following it. Each entry says what it was used for.

## Handbooks and style guides with numbered rules

- **Google API Improvement Proposals (AIP)** — <https://google.aip.dev/>; numbering scheme: <https://google.aip.dev/2>. Model for stable rule IDs grouped in numbered blocks and for keeping guidance versioned.
- **Zalando RESTful API and Event Guidelines** — <https://opensource.zalando.com/restful-api-guidelines/>. Model for MUST/SHOULD/MAY rules that are also enforced by a linter ruleset.
- **Microsoft REST API Guidelines** — <https://github.com/microsoft/api-guidelines>. Comparison for API design topics and for separating general from product-specific guidance.
- **Google Engineering Practices: code review** — <https://google.github.io/eng-practices/review/>; the standard of code review: <https://google.github.io/eng-practices/review/reviewer/standard.html>. Approving changes that improve code health, avoiding over-engineering, and settling style disagreements by an agreed guide instead of reviewer preference.

## Guidance for AI coding agents

- **AGENTS.md** — <https://agents.md/>; specification and examples: <https://github.com/coder/agents.md>. Open format for project instructions read by coding agents; basis for the planned project starter files.
- **Anthropic: Effective context engineering for AI agents** — <https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents>. Context as a finite budget; giving agents the smallest high-signal set of tokens and retrieving details just in time.
- **Anthropic: Equipping agents for the real world with Agent Skills** — <https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills>; open specification: <https://agentskills.io/>. Progressive disclosure: a short index is always loaded, full instructions and references only when relevant.
- **Using CLAUDE.md files** — <https://claude.com/blog/using-claude-md-files>. Keeping always-loaded agent instructions short and moving detail into referenced documents.

- **How we built our multi-agent research system (Anthropic)** — <https://www.anthropic.com/engineering/multi-agent-research-system>. Multi-agent systems use several times the tokens of a single agent and suit parallel, independent work better than tightly coupled coding; used for the collaboration topologies in the roadmap.

## AI-native delivery

- **Anthropic: The AI-native SDLC playbook** — <https://claude.com/blog/the-ai-native-sdlc-playbook>. A chain of committed artifacts (intent, spec, plan, diff with tests, reviewed pull request, incident record); no implementation without an accepted plan; failing test first for bug fixes; short agent instruction files that collect repeated corrections; hooks for policies that must always hold; review passes with a cap on nits; the authoring agent never approves its own change; metrics such as first-pass merge rate and plan-to-diff match.
- **Thoughtworks: AI-first software delivery** — <https://www.thoughtworks.com/engineering/ai-first-software-delivery>. AI across the whole delivery process from inception to maintenance, not only coding; productivity claims are hard to measure.
- **IBM: AI in the SDLC** — <https://www.ibm.com/think/topics/ai-in-sdlc>. AI support at every lifecycle phase, with a caution against over-reliance.
- **White et al.: ChatGPT Prompt Patterns for Improving Code Quality, Refactoring, Requirements Elicitation, and Software Design** — <https://arxiv.org/abs/2303.07839>. Reusable request patterns; basis for the planned task request templates.
- **AlOmar et al.: ChatGPT for Code Refactoring: Analyzing Topics, Interaction, and Effective Prompts** — <https://arxiv.org/abs/2509.08090>. In 715 refactoring conversations, a structured request template produced concise, accurate answers in fewer rounds.

## Refactoring, modernization and technical debt

- **Sourcegraph: Legacy Code Modernization: A Practical Guide for Engineering Teams** — <https://sourcegraph.com/blog/legacy-code-modernization>. Characterization tests before changing legacy code, the strangler fig pattern, and where AI helps or hurts.
- **Sonar: Reduce technical debt** — <https://www.sonarsource.com/solutions/reduce-technical-debt/>. Quality gates on every pull request that stop new debt before merge (vendor page).

## Architecture styles

- **Azure Architecture Center: architecture styles** — <https://learn.microsoft.com/en-us/azure/architecture/guide/architecture-styles/>; event-driven style: <https://learn.microsoft.com/en-us/azure/architecture/guide/architecture-styles/event-driven>. Vendor-neutral catalog of styles with their fit, benefits and challenges.
- **Martin Fowler: Monolith First** — <https://martinfowler.com/bliki/MonolithFirst.html>; **Microservice Premium** — <https://martinfowler.com/bliki/MicroservicePremium.html>. Microservices carry a cost and risk premium; successful systems usually start as a monolith and split once boundaries stabilize.
- **Microservice architecture pattern language (Chris Richardson)** — <https://microservices.io/patterns/>. Pattern catalog for decomposition, data ownership, communication, sagas and CQRS in microservices.
- **Martin Fowler: What do you mean by "Event-Driven"?** — <https://martinfowler.com/articles/201701-event-driven.html>; **Event Sourcing** — <https://martinfowler.com/eaaDev/EventSourcing.html>; **CQRS** — <https://martinfowler.com/bliki/CQRS.html>. Distinguishing event notification, event-carried state transfer, event sourcing and CQRS, which are often conflated.
- **Micro Frontends (Cam Jackson, martinfowler.com)** — <https://martinfowler.com/articles/micro-frontends.html>. Frontend counterpart of service decomposition, with its costs.
- **Feature-Sliced Design** — <https://feature-sliced.design/>. Framework-independent frontend structure with layers, slices, public APIs and lintable dependency rules.
- **Architecture Decision Records (Martin Fowler)** — <https://martinfowler.com/bliki/ArchitectureDecisionRecord.html>. Recording a chosen style and its consequences next to the code.
- **Martin Fowler: Strangler Fig Application** — <https://martinfowler.com/bliki/StranglerFigApplication.html>. Replacing a system step by step beside the old one; used for gradual architecture changes (ARCH-05).
- **Transactional outbox** — <https://microservices.io/patterns/data/transactional-outbox.html>; **Saga** — <https://microservices.io/patterns/data/saga.html>. Reliable event publishing and multi-service business transactions (EVT-03, SAGA).
- **MADR: Markdown Architectural Decision Records** — <https://adr.github.io/madr/>. A widely used decision record format; the handbook's template is a shorter variant.

## Testing

- **Martin Fowler: The Practical Test Pyramid** — <https://martinfowler.com/articles/practical-test-pyramid.html>; **On the Diverse and Fantastical Shapes of Testing** — <https://martinfowler.com/articles/2021-test-shapes.html>. Test granularity and balance; why pyramid, honeycomb and trophy disagree mostly about definitions.
- **Kent C. Dodds: The Testing Trophy and Testing Classifications** — <https://kentcdodds.com/blog/the-testing-trophy-and-testing-classifications>. Static checks plus integration-heavy testing; tests should resemble how software is used.
- **Google Testing Blog: Test Sizes** — <https://testing.googleblog.com/2010/12/test-sizes.html>. Classifying tests by resources used (small, medium, large) rather than by ambiguous names.
- **web.dev: Pyramid or Crab? Find a testing strategy that fits** — <https://web.dev/articles/ta-strategies>. Choosing a testing shape for frontend projects.

## APIs and reliability

- **RFC 9457: Problem Details for HTTP APIs** — <https://www.rfc-editor.org/rfc/rfc9457.html>. Standard machine-readable error format; a default option for projects without an established error contract.
- **IETF draft: The Idempotency-Key HTTP Header Field** — <https://datatracker.ietf.org/doc/draft-ietf-httpapi-idempotency-key-header/>. Standard header for making POST and PATCH retry-safe (still a draft).
- **Spectral** — <https://github.com/stoplightio/spectral>. Linting API descriptions against a style guide, so API rules are checked by tools instead of reviewers.

## Frontend quality and security

- **WCAG 2.2** — <https://www.w3.org/TR/WCAG22/>. Accessibility requirements for the planned frontend chapters.
- **web.dev: Core Web Vitals thresholds** — <https://web.dev/articles/defining-core-web-vitals-thresholds>. Measurable performance targets (LCP, INP, CLS at the 75th percentile).
- **OWASP Application Security Verification Standard (ASVS)** — <https://owasp.org/www-project-application-security-verification-standard/>. Security requirements to map the planned security chapter onto.

## UI and UX prototyping

- **Penpot** — <https://penpot.app/>. Open-source (MPL 2.0), self-hostable design and prototyping tool, with design tokens and an MCP server for AI agents.
- **Excalidraw** — <https://github.com/excalidraw/excalidraw>. Open-source (MIT) whiteboard for low-fidelity wireframes.
- **Quant-UX** — <https://github.com/KlausSchaefers/quant-ux>. Open-source (GPL 3.0) prototyping with usability testing and analytics.
- **Figma** — <https://www.figma.com/>. Proprietary design and prototyping tool with a free plan.
- **Open-source Figma alternatives (LogRocket)** — <https://blog.logrocket.com/ux-design/open-source-figma-alternatives/>. Survey used to choose the open-source options.

## Documentation

- **Diátaxis** — <https://diataxis.fr/>. Separating tutorials, how-to guides, reference and explanation; used to separate short rules (reference) from their rationale (explanation).
- **The C4 model** — <https://c4model.com/>. Context, container, component and code views for software architecture.
- **Mermaid C4 diagrams** — <https://mermaid.js.org/syntax/c4.html>. C4 syntax in Mermaid, marked experimental.
- **C4-PlantUML** — <https://github.com/plantuml-stdlib/C4-PlantUML>. C4 macros for PlantUML.
- **Structurizr DSL** — <https://docs.structurizr.com/dsl>. One architecture model as code, rendered into many consistent views.
- **D2** — <https://d2lang.com/>. A text-to-diagram language.
- **arc42** — <https://arc42.org/overview>. A twelve-section template for architecture documentation.
