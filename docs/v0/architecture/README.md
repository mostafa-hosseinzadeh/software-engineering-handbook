# Architecture

**Status: planned.** This part will hold rules that follow from a project's chosen architecture, independent of any framework or language. A project selects its sections with two settings:

- `architecture.style` — exactly one structural style: monolith, modular monolith or microservices.
- `architecture.patterns` — any number of patterns used within it: event-driven communication, CQRS, event sourcing, sagas.

Each section will cover when the style fits, boundaries and dependency rules, data ownership, communication, consistency, testing implications, signals that it is time to change, and anti-patterns. The handbook does not choose a style for a project; record the choice and its reasons in an architecture decision record. See the [roadmap](../../ROADMAP.md).
