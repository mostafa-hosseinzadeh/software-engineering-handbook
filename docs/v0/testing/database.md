# Testing: databases

Rules for tests that create disposable databases or validate existing database schemas. They keep their original IDs from the data chapter. Stack-specific mechanisms are in the [stack notes](../stacks/README.md).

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
