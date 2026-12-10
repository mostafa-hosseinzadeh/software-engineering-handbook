# Event-driven communication

Parts of the system announce facts as events, and other parts react to them without the publisher knowing who listens. It decouples parts in time and in knowledge, at the cost of flows that are harder to follow and consistency that arrives later.

- **Fits:** reactions that do not need to happen inside the user's request (notifications, updating other modules or services, reporting); several consumers of the same fact; parts that must keep working when others are down.
- **Signals to reconsider:** the publisher waits for a reply to its event (that is a request, not an event); nobody can say what happens after an event is published; most consumers immediately call back for more data.
- **Anti-patterns:** commands disguised as events ("SendEmailEvent"); writing to the database and publishing separately (dual writes); events that expose the publisher's internal tables.

## EVT-01 — Choose the kind of event deliberately

**Applies when:** designing a new event · **Enforcement:** review · **Check:** the event's kind and audience are documented in the event catalog.

- **Domain events** stay inside one module or service; they can change with its code.
- **Integration events** cross module or service boundaries; they are public contracts ([EVT-05](#evt-05--evolve-event-schemas-compatibly)).
- **Event notification** carries only identifiers; consumers ask for details when needed. Small and safe, but consumers depend on the publisher being available.
- **Event-carried state transfer** carries the data consumers need, so they can keep their own copy. More independent, but the payload is a contract that is harder to change.

## EVT-02 — Name events as past business facts and give every event the same envelope

**Applies when:** defining an event · **Enforcement:** review · **Check:** the name is a past-tense business fact and the envelope fields are present.

Name events for what happened in business terms: `OrderPlaced`, `PaymentRefunded`, not `OrderUpdated` or `SendInvoice`. Events are immutable. Every event carries the same envelope: a unique event ID, the type and schema version, the time it happened, the source, and the correlation ID of the request that caused it.

## EVT-03 — Publish events reliably with an outbox

**Applies when:** a state change must be followed by an event · **Enforcement:** review + test · **Check:** the state change and the event are stored in one transaction.

Do not save data and then publish to a broker as two separate steps: if the second fails, the system is inconsistent and nobody knows. Store the event in an outbox table in the same transaction as the state change, and let a separate process publish it and mark it sent. This delivers each event at least once, so consumers must handle duplicates ([EVT-04](#evt-04--make-consumers-idempotent-and-tolerant-of-order)).

## EVT-04 — Make consumers idempotent and tolerant of order

**Applies when:** writing an event handler · **Enforcement:** test · **Check:** tests deliver duplicates and out-of-order events ([TEST-19](../testing/backend.md#test-19--test-asynchronous-processing-for-duplicates-order-and-failure)).

Record the IDs of processed events, or make the handling naturally idempotent, so a duplicate does nothing harmful. Do not assume order across different entities; within one entity, use a version or sequence number to detect and handle out-of-order events. Retry transient failures with a limit, and move events that keep failing to a dead-letter queue that someone monitors.

## EVT-05 — Evolve event schemas compatibly

**Applies when:** changing an integration event · **Enforcement:** tool + review · **Check:** old consumers can still read the new events.

Add optional fields; never remove, rename or change the meaning of existing ones. A breaking change is a new event type or version, published beside the old one until consumers have moved. Describe integration events in a machine-readable contract (for example AsyncAPI) or a schema registry, and check compatibility in the pipeline.

## EVT-06 — Keep event flows visible

**Applies when:** adding a publisher or consumer · **Enforcement:** review · **Check:** the event catalog lists every integration event with its publisher, consumers and purpose.

Keep an event catalog in the documentation: each integration event, who publishes it, who consumes it and why, and a link to its schema. Draw the important flows as sequence or C4 dynamic diagrams ([DOC-07](../shared/documentation.md#doc-07--draw-architecture-with-c4-and-design-with-uml-as-text)). Trace events with correlation IDs so a business flow can be followed across consumers in the logs.
