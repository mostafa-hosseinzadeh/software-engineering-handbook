# Sagas

A saga carries out a business operation that spans several services or modules, each with its own data, as a series of local transactions. If a later step fails, earlier steps are undone by compensating actions. Sagas replace distributed transactions ([MSVC-05](microservices.md#msvc-05--no-distributed-transactions)).

- **Fits:** a business operation must change data owned by several services or modules, and a temporary in-between state is acceptable.
- **Signals to reconsider:** every step lives in one database (use a local transaction); the operation must never be visible half-done (reconsider the boundaries).
- **Anti-patterns:** compensations that are technical rollbacks the business never agreed to; sagas whose state lives only in memory; long chains of events that nobody can follow.

## SAGA-01 — Design each step as a local transaction with a business compensation

**Applies when:** designing a saga · **Enforcement:** review · **Check:** every step that can be undone has a defined compensation, agreed in the requirement.

Each step changes one service's or module's data in a local transaction. For each step that may need undoing, define a compensation as a business action, such as cancelling a reservation or refunding a payment, agreed with the requirement owner. Some steps cannot be undone (sending an email, shipping goods): put them after the last step that can fail.

## SAGA-02 — Choose orchestration or choreography deliberately

**Applies when:** designing a saga · **Enforcement:** review · **Check:** the decision record or design names the approach and why.

- **Orchestration:** a coordinator tells each participant what to do and tracks the saga's state. The flow is explicit and easy to follow and monitor; prefer it when there are more than a few steps or complex failure paths.
- **Choreography:** each participant reacts to the previous step's event. No central coordinator, but the flow is spread across services; suitable for two or three steps.

## SAGA-03 — Persist saga state and make every step idempotent

**Applies when:** implementing a saga · **Enforcement:** test · **Check:** tests restart the saga mid-way and repeat steps without double effects.

Store the saga's state and progress durably, so it survives restarts. Every step and compensation is idempotent, because messages are delivered at least once ([EVT-04](event-driven.md#evt-04--make-consumers-idempotent-and-tolerant-of-order)). Steps have timeouts; a saga that does not progress is detected, retried or compensated, and surfaced to people when it cannot finish.

## SAGA-04 — Make intermediate states visible

**Applies when:** a saga affects what users or other systems see · **Enforcement:** review · **Check:** the requirement and the interface show pending and failed states.

While a saga runs, data is in between states. Model those states explicitly (for example `payment pending`, `cancelling`) and show them to users instead of pretending the operation finished. Other operations on the same data must respect them, for example by refusing a second cancellation while one is in progress.

## SAGA-05 — Monitor sagas as business processes

**Applies when:** running sagas in production · **Enforcement:** tool · **Check:** dashboards show started, completed, compensated and stuck sagas, with alerts on stuck ones.

Track each saga type's counts and durations, and alert on sagas stuck beyond their expected time and on rising compensation rates. Give operators a way to see a saga's history and to retry or compensate it by hand, with a runbook.
