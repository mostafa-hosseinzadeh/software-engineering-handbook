# Monolith

One deployable unit and, usually, one database. The simplest style to build, test, deploy and operate; the right default for one team and a domain whose boundaries are still being discovered.

- **Fits:** one team; an early product; a domain whose boundaries are still unclear; modest scaling needs.
- **Signals to change:** builds and tests are too slow to run often; teams block each other in the same code; parts need different release cadences or scaling. The usual next step is a [modular monolith](modular-monolith.md), not microservices.
- **Anti-patterns:** a "big ball of mud" with no internal structure; a shared `common` or `utils` area that collects business logic; classes that know about every feature.

## MONO-01 — Keep one dependency direction between layers

**Applies when:** adding or moving code between layers · **Enforcement:** tool · **Check:** dependency checks fail on a reverse dependency ([ARCH-03](README.md#arch-03--check-dependency-rules-with-tools)).

Follow the project's layers (for example presentation, application, domain, data access) and let dependencies point one way only. Business rules do not depend on user interface or transport code. When a lower layer needs something from a higher one, invert it through an interface the lower layer owns, or rethink where the code belongs.

## MONO-02 — Group code by feature inside the layers

**Applies when:** adding a feature or reorganizing code · **Enforcement:** review · **Check:** a feature's code is found together, not scattered across generic folders.

Within each layer, keep the code of one business feature together (orders, invoices, users) rather than grouping only by technical kind. Features that reach into each other's internals are the first sign of a tangle; let them call each other through a small set of public entry points. This keeps the monolith understandable and makes a later move to a [modular monolith](modular-monolith.md) cheap.

## MONO-03 — Use local transactions; do not simulate distribution

**Applies when:** a change updates several pieces of data together · **Enforcement:** review · **Check:** consistency inside the monolith uses database transactions, not messaging between its own parts.

A monolith's great advantage is that one transaction can keep data consistent. Use it. Do not add message queues, sagas or eventual consistency between parts of the same application without a decision record ([ARCH-02](README.md#arch-02--choose-the-simplest-structure-that-meets-the-requirements)). Keep transactions short, and never hold one open across calls to external services.

## MONO-04 — Keep instances stateless so the monolith can scale out

**Applies when:** storing session data, files, locks or schedules · **Enforcement:** review · **Check:** two instances behind a load balancer behave like one.

Keep user sessions, uploaded files, caches that must agree, locks and job schedules out of a single process's memory and local disk; use the database or a shared store. Then the monolith scales by running more identical instances, and scheduled jobs run once, not once per instance.
