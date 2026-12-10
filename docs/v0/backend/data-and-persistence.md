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

## DATA-05 and DATA-06 — Database tests (moved)

The database test rules [DATA-05](../testing/database.md#data-05--database-tests-two-independent-default-off-modes) and [DATA-06](../testing/database.md#data-06--maintain-a-complete-read-only-schema-test-script) are in the testing part, with their IDs unchanged.

## DATA-07 — Keep image content out of databases

**Applies when:** storing images or generated documents · **Enforcement:** review · **Check:** no image content in database columns or payloads.

Do not store image bytes, BLOBs, Base64 strings or data URIs in application databases, including JSON snapshots, audit or event payloads and persisted responses. Store barcode and QR values as strings (preserving leading zeroes) and render images in memory when building a response or document. Store durable images and documents in file or object storage and keep only references and metadata in the database. For response replay ([REL-03](../shared/retries-and-idempotency.md#rel-03--persist-and-replay-the-outcome)), persist the inputs needed to re-render, not the image.

This does not apply to unrelated binary values such as row versions, hashes or encrypted tokens, and does not authorize deleting existing data during an unrelated task.
