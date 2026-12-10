# Data and persistence

These rules are independent of language, framework and database. Stack-specific mechanisms are in the optional [stack notes](../stacks/README.md).

## DATA-01 — Allocate IDs through the data-access layer

**Applies when:** allocating IDs · **Enforcement:** review + test · **Check:** no string-built SQL; allocation is concurrency-safe.

Prefer database-generated identities or sequences. Where an existing design assigns IDs in the application, express the query through the project's data-access layer or ORM rather than hand-written SQL strings, handle an empty table and numeric overflow, and avoid queries such as `SELECT MAX(Id) + 1` assembled as strings. Do not replace existing generated identities with application-side `MAX + 1`, and do not change public IDs to apply this rule.

`MAX + 1` is not safe under concurrency by itself. Keep allocation and its write in the same transaction, preserve uniqueness constraints, and when the ORM retries transient failures, run the whole unit of work inside its retry mechanism so a retry repeats the complete unit, not a part of it. Keep external calls such as payments outside the retried delegate so a database retry does not repeat them.

## DATA-02 — Record modification metadata on creation and list recent changes first

**Applies when:** creating entities or listing them · **Enforcement:** test · **Check:** modification fields are set on creation; default order is newest change first.

Creation is the first modification. When a user creates an entity, set its modification fields (for example `ModifiedBy` from the authenticated user and `ModifiedAt` from the current time) using the project's user-context and clock conventions. Preserve creation metadata and save ownership.

Administrative lists default to `ModifiedAt` descending, applied before pagination, when the caller selects no sort. An explicitly selected sort wins ([API-05](api-design.md#api-05--accept-a-sort-field-and-a-direction)).

## DATA-03 — Use whole-day boundaries for date-only filters

**Applies when:** filtering by date · **Enforcement:** test · **Check:** date-only bounds cover the whole day; explicit times are unchanged.

When a From or To filter carries a date without a time component:

- **From** becomes the start of that day: `00:00:00`.
- **To** becomes the end of that day as an inclusive bound: `23:59:59.9999999`.

When the caller supplies a time, use it unchanged. Preserve the project's calendar, time-zone and validation conventions. Example: a date-only From of `2026-11-10` becomes `2026-11-10 00:00:00`; a date-only To becomes `2026-11-10 23:59:59.9999999`; an explicit `2026-11-10 14:30:15.1234567` stays as given. Test date-only values, fractional seconds, and records at the last instant of the day and the first instant of the next.

## DATA-04 — One application connection unless a split is requested

**Applies when:** configuring database connections · **Enforcement:** review · **Check:** one application connection entry unless a split was requested.

A project with one application database has exactly **one** application connection-string entry, used directly for reads and writes. Do not add a routing flag, an unused read entry or duplicate values "for later". Preserve the existing key name and deployment precedence.

Separate read/write databases require an explicit request from the person responsible for the project. With read replicas, reads that drive current-state decisions must use the authoritative write database; use replicas only where the documented replication lag is acceptable.

## DATA-05 — Database tests: two independent, default-off modes

**Applies when:** adding database tests or schema validation · **Enforcement:** test · **Check:** all four setting combinations behave as specified.

Support two independent Boolean settings, both `false` by default:

```json
{
  "DatabaseTests": {
    "TestUsingDisposableDatabaseEnabled": false,
    "ValidateSchemaOnExistingDatabaseEnabled": false
  }
}
```

| Disposable tests | Schema validation | Behavior |
| --- | --- | --- |
| false | false | No database test mode runs and no connection is opened for testing. |
| true | false | Setup, tests and cleanup run against isolated, uniquely named, run-owned databases. |
| false | true | Read-only metadata checks validate each distinct application database once. |
| true | true | Both run independently against their own targets. |

**Disposable tests** use a separate test connection supplied only through test configuration (for example a `TestWriteConnection` entry). Create uniquely named databases per run and clean them up. Never fall back to an application connection, and reject a test target that resolves to an existing application database. If the required engine is unavailable on the runner (for example a database engine that runs only on one operating system), fail clearly instead of reporting success.

**Existing-database schema validation** uses the application connection and is strictly non-destructive: no migrations, schema creation or deletion, saving changes, DDL, data-changing SQL, seeds or rolled-back write probes. It compares mapped tables and views, columns, store types, lengths, precision and scale, nullability, keys, relationships and value generation against the actual schema, and flags extra requirements that would block model-defined writes (for example an unmapped required column without a default). Unrelated extra objects are allowed. Identify a target by its resolved server and database, not by raw connection-string text; validate each distinct target once. Report an unreachable database or missing metadata permission as a failure or inconclusive result, never as success. Reports name the target and mismatch without connection strings, credentials or row data.

Neither setting enables the other. A mode with missing configuration reports a configuration failure rather than using another mode's connection. Verify all four combinations.

## DATA-06 — Maintain a complete, read-only schema test script

**Applies when:** a project has an application database · **Enforcement:** tool · **Check:** the pipeline runs the schema script and fails on drift.

Every project with an application database keeps a schema test script in its source repository, wherever its documentation lives. A project without a database records the rule as not applicable, with the reason.

- The same validation runs **manually** (by executing the committed script) and **automatically** in the pipeline, which fails on mismatches, invalid enabled configuration or unavailable metadata. Generating the script or checking its freshness is not the same as running it. A skipped check is reported as skipped, not passed.
- Coverage is the complete current schema from all applicable models, including inherited and shadow mappings, plus deployment-managed objects outside the ORM: defaults, check constraints, indexes (key order, included columns, filters), views, stored procedures and parameters, functions, triggers and sequences. A column-presence checklist or migration-history check is not a complete schema test.
- Execution against existing databases is metadata-only under [DATA-05](#data-05--database-tests-two-independent-default-off-modes). It produces a clear aggregate PASS/FAIL plus detailed findings.
- Generation is repeatable, and the pipeline detects a stale committed script. A generator may build a reference schema only in a disposable database.
- Update the script in the same change as any schema change. Never weaken checks to make drift pass.

## DATA-07 — Keep image content out of databases

**Applies when:** storing images or generated documents · **Enforcement:** review · **Check:** no image content in database columns or payloads.

Do not store image bytes, BLOBs, Base64 strings or data URIs in application databases, including JSON snapshots, audit or event payloads and persisted responses. Store barcode and QR values as strings (preserving leading zeroes) and render images in memory when building a response or document. Store durable images and documents in file or object storage and keep only references and metadata in the database. For response replay ([REL-03](../shared/retries-and-idempotency.md#rel-03--persist-and-replay-the-outcome)), persist the inputs needed to re-render, not the image.

This does not apply to unrelated binary values such as row versions, hashes or encrypted tokens, and does not authorize deleting existing data during an unrelated task.
