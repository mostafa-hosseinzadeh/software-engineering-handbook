# Event sourcing

The state of an entity is stored as the sequence of events that happened to it, not as its current values. The current state is derived by replaying the events. It gives a complete, reliable history and the ability to build new views of the past, at a high cost in complexity, schema evolution and handling of personal data.

- **Fits:** a full and trustworthy history is a requirement (finance, compliance, auditing); questions about past states are common; the domain is naturally a series of events.
- **Signals to reconsider:** history is rarely used; most work is simple create, read, update and delete; the team is spending more on event versioning than on features.
- **Anti-patterns:** event sourcing the whole system by default; events that are really database row changes (`CustomerUpdated` with all fields); editing or deleting stored events to fix mistakes.

## ES-01 — Events are the source of truth and are never changed

**Applies when:** storing or correcting events · **Enforcement:** review · **Check:** the event store is append-only; corrections are new events.

Store events append-only. Never update or delete an event to correct a mistake; record a compensating event (`PaymentCorrected`) instead. The rest of the system's data (read models, caches, search indexes) is derived from events and can be rebuilt.

## ES-02 — Decide against current state, and guard concurrency with versions

**Applies when:** handling a command on an event-sourced entity · **Enforcement:** test · **Check:** concurrent commands on the same entity cannot both succeed against a stale version.

Rebuild the entity's state from its events, validate the command against that state, and append the new events with the stream version that was read. If another write happened in between, the append fails and the command is retried or rejected (optimistic concurrency). Test entities with the pattern *given* these past events, *when* this command, *then* these new events or this error.

## ES-03 — Build reads from projections

**Applies when:** a screen, report or other service needs data · **Enforcement:** review · **Check:** queries read projections, not raw event streams.

Do not query event streams to answer user requests; maintain projections for each read need ([CQRS-03](cqrs.md#cqrs-03--treat-read-models-as-disposable-projections)). Projections can be versioned and rebuilt by replaying the events, which is how new views of old history are created.

## ES-04 — Evolve events without rewriting history

**Applies when:** an event's structure must change · **Enforcement:** test · **Check:** old events still load and replay correctly, with tests on stored samples.

Old events stay in the store forever, in their old shape. Add new event types or versions, and convert old ones when they are read (upcasting) instead of migrating the stored data. Keep samples of every event version in tests so replaying old history keeps working.

## ES-05 — Add snapshots only for measured performance needs

**Applies when:** loading entities with long event streams is slow · **Enforcement:** judgment · **Check:** a measurement shows the need.

A snapshot stores an entity's state at a version, so loading replays only later events. Add snapshots only when a measured load time requires them, keep them disposable (rebuildable from events), and version them with the entity's code.

## ES-06 — Plan for personal data and erasure before the first event

**Applies when:** events contain personal data · **Enforcement:** review · **Check:** the design shows how a person's data is erased without changing the event store.

Immutable events conflict with the right to erasure. Keep personal data out of events where possible (store a reference to a separate, deletable record), or encrypt it with a key per person and delete the key to erase it. Decide this before storing the first event; it cannot be added cleanly later.
