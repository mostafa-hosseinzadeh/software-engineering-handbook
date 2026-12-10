# CQRS

Command Query Responsibility Segregation: separate models for changing data (commands) and for reading it (queries), often with read models kept in their own shape or store. It helps when reads and writes differ greatly; it adds moving parts and, with separate stores, eventual consistency.

- **Fits:** reads that need very different shapes from the write model; read load far larger than write load; complex domains where the write model should only protect business rules.
- **Signals to reconsider:** read and write models are nearly identical; the read models are simple queries over the same tables.
- **Anti-patterns:** applying CQRS to the whole system by default; commands that return query results; read models updated by anything other than their projector.

## CQRS-01 — Apply CQRS per area, where it pays off

**Applies when:** introducing CQRS · **Enforcement:** review · **Check:** the decision record names the areas that use CQRS and why.

Use separate models only in the areas whose reads and writes really differ. The rest of the system keeps one model. Within an area, separate code paths with one database is often enough; add a separate read store only for a measured need.

## CQRS-02 — Commands change state; queries never do

**Applies when:** writing a command or query handler · **Enforcement:** review · **Check:** queries have no side effects; commands return only an outcome and identifiers.

A command validates business rules and changes state; it returns success or a failure reason and, where needed, the identifier of what it created. A query only reads; it never changes state, including "harmless" updates such as last-viewed timestamps (record those through a command).

## CQRS-03 — Treat read models as disposable projections

**Applies when:** designing or changing a read model · **Enforcement:** test · **Check:** the read model can be rebuilt from the source of truth, and the rebuild is tested.

Build each read model from the write side's data or events with a projector, and let nothing else write to it. Shape it for the screens or reports that use it. Because it can be rebuilt, its schema can change freely: change the projector and rebuild.

## CQRS-04 — Make eventual consistency an explicit requirement

**Applies when:** the read side is updated after the write completes · **Enforcement:** review · **Check:** the requirement states how stale reads may be, and the interface handles it.

When reads lag behind writes, state the acceptable delay in the requirement ([REQ-06](../lifecycle/requirements.md#req-06--state-non-functional-requirements-with-measurable-targets)), and design the user interface for it: show the user's own change immediately (from the command's result), or show that it is being processed. Do not hide the lag and hope it is short.

## CQRS-05 — Monitor projection lag and failures

**Applies when:** running projectors · **Enforcement:** tool · **Check:** lag and projector errors are measured and alerted on.

Measure how far each read model is behind the source and alert when it exceeds the agreed delay. A projector that fails on one event must not silently skip it; stop, alert and fix, or move the event aside visibly.
