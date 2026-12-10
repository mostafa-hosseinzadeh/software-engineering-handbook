# Testing: backend

Backend-specific testing rules, on top of the [core rules](core.md). Independent of language and framework.

## TEST-14 — Test domain logic with small tests

**Applies when:** changing business rules, calculations, validation or state transitions · **Enforcement:** review · **Check:** each rule, boundary and error case has a small test.

Keep business logic testable without I/O, and cover it with small tests: every rule, every boundary value (zero, limits, the last instant of a day per [DATA-03](../backend/data-and-persistence.md#data-03--use-whole-day-boundaries-for-date-only-filters)), every state transition including invalid ones, and every distinct failure outcome ([CODE-02](../shared/code-style.md#code-02--express-validation-and-eligibility-as-explicit-decisions)). Do not restructure working code solely to make it testable during an unrelated task; record the gap instead.

## TEST-15 — Test integration with real dependencies you own

**Applies when:** code talks to a database, message broker, cache or file store the project owns · **Enforcement:** test · **Check:** medium tests run against real, disposable instances.

Test queries, transactions, mappings and messaging against a real instance of the same product and version as production, created for the test run and thrown away afterwards ([TEST-26](database.md#test-26--database-tests-two-independent-default-off-modes)). In-memory substitutes behave differently (transactions, constraints, query translation, case sensitivity) and do not prove compatibility. Each test starts from a known state and does not depend on data left by others ([TEST-04](core.md#test-04--make-every-test-deterministic-and-isolated)).

## TEST-16 — Verify contracts at service and API boundaries

**Applies when:** a service exposes or consumes an API or message contract · **Enforcement:** tool + test · **Check:** the pipeline fails on a contract break.

- Keep a machine-readable description of every public API and message (for example OpenAPI or AsyncAPI) and validate it in the pipeline, including style rules where a linter exists ([API-01](../backend/api-design.md#api-01--keep-urls-within-the-configured-style) to [API-08](../backend/api-design.md#api-08--keep-authorization-and-response-metadata-on-actions)).
- Detect breaking changes by comparing the description with the last released version.
- Between services owned by different teams, use contract tests: the consumer states the interactions it relies on, and the provider's pipeline verifies them.
- Test doubles of external services must be checked against the real contract, so fakes do not drift ([TEST-07](core.md#test-07--use-test-doubles-at-boundaries-sparingly)).

## TEST-17 — Test API behavior, including failures

**Applies when:** adding or changing an endpoint · **Enforcement:** test · **Check:** success, validation, authorization and error responses are each tested.

For each endpoint, test through the HTTP boundary at medium size: the success response; validation failures; missing or insufficient authorization; the documented error contract with its status, envelope and message ([API-04](../backend/api-design.md#api-04--preserve-the-public-error-contract)); sorting and paging ([API-05](../backend/api-design.md#api-05--accept-a-sort-field-and-a-direction)); and, for retryable operations, a retry with the same key returning the same result without a second side effect ([REL-01](../shared/retries-and-idempotency.md#rel-01--correlate-attempts-to-one-logical-operation) to [REL-03](../shared/retries-and-idempotency.md#rel-03--persist-and-replay-the-outcome)).

## TEST-18 — Test schema migrations and compatibility

**Applies when:** a change alters the database schema · **Enforcement:** tool + test · **Check:** migrations apply cleanly to a disposable copy and the schema test script passes.

- Follow [database change management](../backend/database-changes.md) for how migrations are written and released.
- Apply every migration in the pipeline to a disposable database that starts from the last released schema, and run the schema test script afterwards ([TEST-27](database.md#test-27--maintain-a-complete-read-only-schema-test-script)).
- When deployments roll gradually, verify that the previous application version still works against the new schema (expand first, contract later).
- Test data migrations with representative synthetic data, including empty, null and boundary values ([TEST-05](core.md#test-05--keep-test-data-minimal-explicit-and-synthetic)).

## TEST-19 — Test asynchronous processing for duplicates, order and failure

**Applies when:** code consumes messages, runs background jobs or handles callbacks · **Enforcement:** test · **Check:** tests cover duplicate delivery, reordering, retries and poison messages.

Message brokers and callbacks deliver at least once and not always in order. Test that handlers are idempotent when the same message arrives twice, behave correctly or reject explicitly when messages arrive out of order, retry transient failures with a limit, and move messages that keep failing to a place where they are visible (such as a dead-letter queue) instead of blocking or losing them. Wait for outcomes with conditions and timeouts, never fixed sleeps ([TEST-04](core.md#test-04--make-every-test-deterministic-and-isolated)).
