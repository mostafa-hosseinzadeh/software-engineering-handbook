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

## Architecture styles

- **Azure Architecture Center: architecture styles** — <https://learn.microsoft.com/en-us/azure/architecture/guide/architecture-styles/>; event-driven style: <https://learn.microsoft.com/en-us/azure/architecture/guide/architecture-styles/event-driven>. Vendor-neutral catalog of styles with their fit, benefits and challenges.
- **Martin Fowler: Monolith First** — <https://martinfowler.com/bliki/MonolithFirst.html>; **Microservice Premium** — <https://martinfowler.com/bliki/MicroservicePremium.html>. Microservices carry a cost and risk premium; successful systems usually start as a monolith and split once boundaries stabilize.
- **Microservice architecture pattern language (Chris Richardson)** — <https://microservices.io/patterns/>. Pattern catalog for decomposition, data ownership, communication, sagas and CQRS in microservices.
- **Martin Fowler: What do you mean by "Event-Driven"?** — <https://martinfowler.com/articles/201701-event-driven.html>; **Event Sourcing** — <https://martinfowler.com/eaaDev/EventSourcing.html>; **CQRS** — <https://martinfowler.com/bliki/CQRS.html>. Distinguishing event notification, event-carried state transfer, event sourcing and CQRS, which are often conflated.
- **Micro Frontends (Cam Jackson, martinfowler.com)** — <https://martinfowler.com/articles/micro-frontends.html>. Frontend counterpart of service decomposition, with its costs.
- **Feature-Sliced Design** — <https://feature-sliced.design/>. Framework-independent frontend structure with layers, slices, public APIs and lintable dependency rules.
- **Architecture Decision Records (Martin Fowler)** — <https://martinfowler.com/bliki/ArchitectureDecisionRecord.html>. Recording a chosen style and its consequences next to the code.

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

## Documentation

- **Diátaxis** — <https://diataxis.fr/>. Separating tutorials, how-to guides, reference and explanation; used to separate short rules (reference) from their rationale (explanation).
