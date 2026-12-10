# Modular monolith

One deployable unit made of modules with enforced boundaries: each module owns a business capability, its code and its data, and others use it only through its public interface. It keeps the operational simplicity of a [monolith](monolith.md) while giving teams the independence of clear ownership, and it keeps the option of extracting a module as a service later.

- **Fits:** several teams or a growing domain in one deployable; business boundaries that are known well enough to name.
- **Signals to change:** one module needs independent deployment, very different scaling or a different availability target, and its boundary is already clean: extract it as a [service](microservices.md). If modules constantly change together, their boundary is wrong: merge or redraw them.
- **Anti-patterns:** a shared module that holds business logic for others; modules reading each other's tables; modules calling each other's internal classes; circular dependencies between modules.

## MOD-01 — Draw module boundaries around business capabilities

**Applies when:** creating, splitting or merging modules · **Enforcement:** review · **Check:** each module has a one-sentence business responsibility and an owning team.

A module is a business capability such as ordering, billing or catalog, with its own language and rules, not a technical layer such as "data" or "services". Each module has one owning team. Prefer fewer, larger modules over many small ones; a feature that usually touches one module is a sign of a good boundary.

## MOD-02 — Expose a small public interface and hide everything else

**Applies when:** one module needs something from another · **Enforcement:** tool · **Check:** other modules reference only the public interface; dependency checks fail otherwise ([ARCH-03](README.md#arch-03--check-dependency-rules-with-tools)).

Each module publishes a small interface (operations, the data types they exchange, and the events it publishes) and hides its internals using the language's visibility features where possible. Other modules depend only on that interface. Change it like an API: additively, with care for its callers.

## MOD-03 — Each module owns its data

**Applies when:** adding tables or queries · **Enforcement:** tool + review · **Check:** no module reads or writes another module's tables; no foreign keys or joins across modules.

Give each module its own schema or clearly owned set of tables. Other modules get data through the owner's interface or keep their own copy updated from its events. Cross-module joins, foreign keys and shared tables tie modules together at the database, where the boundary is hardest to see and to undo.

## MOD-04 — Keep module dependencies one-way and acyclic

**Applies when:** adding a call or event between modules · **Enforcement:** tool · **Check:** the module dependency graph has no cycles.

Decide which modules may depend on which and keep the graph free of cycles. When two modules need each other, one of them reacts to the other's events instead of calling it, or the shared concept becomes its own module. In-process events work well here and can later become messages if a module is extracted.

## MOD-05 — Keep transactions inside one module

**Applies when:** an operation changes data in more than one module · **Enforcement:** review · **Check:** cross-module transactions are listed in a decision record.

Prefer one transaction per module. A process that spans modules updates the first module, which publishes an event that the next module handles in its own transaction, using an outbox so the event is not lost ([EVT-03](event-driven.md#evt-03--publish-events-reliably-with-an-outbox)). A transaction that spans modules is possible inside one database, but it makes the modules impossible to separate later: record it as a decision when it is chosen.

## MOD-06 — Test modules through their public interfaces

**Applies when:** testing a module · **Enforcement:** review · **Check:** module tests use the public interface; other modules are replaced only at their interfaces.

Test each module's behavior through its public interface, with its own data store, as if it were a service ([TEST-03](../testing/core.md#test-03--test-behavior-through-public-interfaces)). Replace other modules at their interfaces. Keep a few tests of the main flows across modules.
