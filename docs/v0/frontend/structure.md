# Frontend structure

How frontend code is organized, selected by `frontend.style` ([settings](../settings.md#parts-architecture-and-stack-notes)): a **single application** (default) or **micro-frontends**. FE-01 to FE-03 apply to both; FE-04 to FE-06 apply only to micro-frontends. Independent of framework.

| | Single application | Micro-frontends |
| --- | --- | --- |
| Deployed as | One frontend | Several frontends composed into one product |
| Fits | One or a few teams; one product experience | Several teams that must release parts of one product independently |
| Main risk | Grows into a tangle without feature boundaries | Inconsistent experience, duplicated dependencies, slow pages |

## FE-01 — Organize code by feature, with one dependency direction

**Applies when:** adding or moving frontend code · **Enforcement:** tool · **Check:** dependency checks fail on imports against the direction or into another feature's internals ([ARCH-03](../architecture/README.md#arch-03--check-dependency-rules-with-tools)).

Group code by business feature (checkout, catalog, account), each with its components, state, data access and tests together, rather than by technical kind across the whole application. Arrange the code in layers with one dependency direction, for example application shell → pages → features → shared business entities → shared building blocks (design system components, utilities). Features do not import each other's internals; they share through lower layers or through a feature's small public entry point.

## FE-02 — Separate presentation, state and data access

**Applies when:** writing components · **Enforcement:** review · **Check:** presentational components take data and callbacks; calls to the backend live in a data-access layer.

Keep components that display data separate from code that fetches it and from state that outlives a screen. All calls to the backend go through a data-access layer that handles timeouts, retries with idempotency keys ([REL-01](../shared/retries-and-idempotency.md#rel-01--correlate-attempts-to-one-logical-operation)) and the error contract in one place. Keep state as local as possible; promote it to shared state only when several features need it.

## FE-03 — Build user interfaces from a shared design system

**Applies when:** creating a visual component · **Enforcement:** review · **Check:** colors, spacing, type and common components come from the design system.

Take colors, type, spacing and common components (buttons, inputs, dialogs) from one design system with design tokens, shared with prototypes ([UX-03](ui-prototyping.md#ux-03--prototypes-are-not-production-code)). Add a new shared component when a pattern repeats, instead of copying and adjusting it per feature. Accessibility is built into the shared components once ([TEST-22](../testing/frontend.md#test-22--check-accessibility-automatically-and-by-hand)).

## FE-04 — Micro-frontends: split by business domain and team

**Applies when:** `frontend.style` is `micro-frontends`, and creating or changing a micro-frontend · **Enforcement:** review · **Check:** each micro-frontend has one business responsibility and one owning team.

Split the product into micro-frontends along business domains, ideally matching the backend's [services](../architecture/microservices.md) or [modules](../architecture/modular-monolith.md), each owned end to end by one team. A page may combine several micro-frontends, but each part of the page belongs to exactly one. Do not split by technical layer or by widget.

## FE-05 — Micro-frontends: integrate through a small, explicit contract

**Applies when:** micro-frontends need to work together · **Enforcement:** review · **Check:** they communicate only through the documented contract: routes, attributes, browser events or messages.

A container application composes the micro-frontends and owns routing, authentication and the page shell. Micro-frontends share no internal state or code with business logic; they communicate through the URL, documented attributes or properties, and browser events, treated as versioned contracts. Each builds, tests and deploys independently.

## FE-06 — Micro-frontends: protect consistency and performance

**Applies when:** adding or changing a micro-frontend · **Enforcement:** tool + review · **Check:** the shared performance budget is met and the design system version is supported.

All micro-frontends use the shared design system ([FE-03](#fe-03--build-user-interfaces-from-a-shared-design-system)), so the product looks and behaves as one. Agree on a performance budget for the whole page (for example Core Web Vitals targets) and check it in the pipeline. Share large common libraries deliberately instead of loading several copies, without coupling releases to each other.
