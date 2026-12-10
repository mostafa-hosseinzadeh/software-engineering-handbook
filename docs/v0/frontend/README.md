# Frontend

| Page | Rules | Covers |
| --- | --- | --- |
| [UI and UX prototyping](ui-prototyping.md) | UX-01 to UX-04 | When and how to prototype, prototyping tools and where prototypes live, keeping prototypes out of production, validating with users |

**Status: in progress.** This part will also hold rules that apply only to frontend code, independent of any framework:

- structure and components, state and data fetching, forms and validation;
- consuming APIs: timeouts, retries with idempotency keys ([REL-01](../shared/retries-and-idempotency.md#rel-01--correlate-attempts-to-one-logical-operation)), error display;
- accessibility (WCAG 2.2 level AA by default), performance (Core Web Vitals), internationalization and right-to-left layouts;
- frontend security: cross-site scripting, token storage, content security policy;
- single application versus micro-frontends, selected by `frontend.style`.

Until then, the [shared part](../README.md#contents) applies to frontend code. See the [roadmap](../../ROADMAP.md).
