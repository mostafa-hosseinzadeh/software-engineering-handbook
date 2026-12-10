# Microservices

A system made of independently deployable services, each owning one business capability and its data, and communicating over the network. It buys independence for teams and parts of the system at a high price in operations, consistency and debugging; that price is worth paying only when independence is a real requirement ([ARCH-02](README.md#arch-02--choose-the-simplest-structure-that-meets-the-requirements)).

- **Fits:** several teams that must release independently; parts with very different scaling, availability or technology needs; known, stable business boundaries; automated delivery, monitoring and on-call already in place.
- **Signals to change:** most features require changes to several services released together; services share a database; teams cannot release without coordinating. These are signs of a distributed monolith: merge services or redraw their boundaries.
- **Anti-patterns:** a shared database; long chains of synchronous calls; services so small that every feature touches many of them; shared libraries that carry business logic; releasing services together in lockstep.

## MSVC-01 — One service per business capability, owned by one team

**Applies when:** creating, splitting or merging services · **Enforcement:** review · **Check:** each service has a one-sentence business responsibility and exactly one owning team.

Size a service by its business boundary, not by lines of code. One team owns each service end to end: code, data, pipeline, monitoring and on-call. When a change regularly needs several services to change together, the boundary is wrong.

## MSVC-02 — Each service owns its data

**Applies when:** a service needs data that another service holds · **Enforcement:** review · **Check:** no service connects to another service's database.

Each service has its own database or schema that no other service accesses. Others get its data through its API or keep a local copy updated from its events (event-carried state). Reporting across services uses a separate read store fed by events, not direct queries into service databases.

## MSVC-03 — Prefer asynchronous messages between services, and protect synchronous calls

**Applies when:** one service needs another to do something · **Enforcement:** review + test · **Check:** every synchronous call has a timeout, a retry policy and defined behavior when the other service is down.

Use asynchronous messages ([event-driven communication](event-driven.md)) for workflows that span services, so each service keeps working when others are slow or down. When a synchronous call is needed (usually a query that the user waits for), give it a timeout, retry only safe or idempotent operations ([REL-01](../shared/retries-and-idempotency.md#rel-01--correlate-attempts-to-one-logical-operation)), stop calling a failing service for a while (a circuit breaker), and define what the caller does without an answer. Avoid chains in which one request waits on several services in a row.

## MSVC-04 — Keep contracts backward compatible and tested

**Applies when:** changing a service's API or the messages it publishes · **Enforcement:** tool + test · **Check:** contract tests pass, and breaking-change detection is green ([TEST-16](../testing/backend.md#test-16--verify-contracts-at-service-and-api-boundaries)).

A service never breaks its consumers. Add fields and operations; do not remove or change them. When a breaking change is unavoidable, publish a new version beside the old one, move consumers, and remove the old version only when none remains, after an announced deprecation period.

## MSVC-05 — No distributed transactions

**Applies when:** a business operation changes data in more than one service · **Enforcement:** review · **Check:** the operation is a saga or a single service's local transaction.

Do not use transactions that span services (such as two-phase commit). Split the operation into local transactions coordinated by a [saga](sagas.md), and publish events reliably with an outbox ([EVT-03](event-driven.md#evt-03--publish-events-reliably-with-an-outbox)). Make the resulting intermediate states part of the requirement and visible to users.

## MSVC-06 — Build, test and deploy each service independently

**Applies when:** setting up or changing a service's pipeline · **Enforcement:** tool · **Check:** a service can be released without releasing any other.

Each service has its own repository or folder, pipeline, version and release. Tests for one service do not need the others running; their contracts are checked by contract tests instead ([TEST-16](../testing/backend.md#test-16--verify-contracts-at-service-and-api-boundaries)). Configuration, secrets and infrastructure are per service.

## MSVC-07 — Make requests traceable across services

**Applies when:** handling a request or message · **Enforcement:** tool + review · **Check:** one request can be followed across every service it touched.

Propagate a correlation or trace ID through every call and message, and include it in logs, traces and error responses. Each service exposes health checks and its own service level objectives. Without this, failures in a distributed system cannot be diagnosed.
