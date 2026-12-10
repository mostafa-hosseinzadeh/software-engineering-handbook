# Database change management

How database schema and data change safely. Migrations always live in the backend repository, next to the code that depends on them ([repositories](../settings.md#repositories)). Testing of migrations is in [TEST-18](../testing/backend.md#test-18--test-schema-migrations-and-compatibility) and [TEST-27](../testing/database.md#test-27--maintain-a-complete-read-only-schema-test-script).

## DBC-01 — Change the schema only through versioned migrations

**Applies when:** any change to tables, columns, indexes, constraints, views or stored code · **Enforcement:** tool + review · **Check:** the change is a migration file in the backend repository, committed with the code that needs it.

Every schema change is a migration: a file with an order (number or timestamp) and a short descriptive name, applied by the project's migration tool, which records what has been applied. Commit the migration in the same change as the code that depends on it. Nobody changes a shared environment's schema by hand; an emergency fix made by hand is turned into a migration immediately afterwards.

## DBC-02 — Never edit a migration that has been applied

**Applies when:** a migration needs a correction · **Enforcement:** review · **Check:** applied migrations are unchanged in the diff.

Once a migration has run in any shared environment, it is history: environments that already applied it would silently differ from new ones. Fix mistakes with a new migration. A migration that has run only on a developer's own database may still be edited before it is merged.

## DBC-03 — Keep every change compatible with the running version (expand, then contract)

**Applies when:** a change renames, removes or changes the meaning of anything the current application uses · **Enforcement:** review · **Check:** the old and the new application version both work against the schema at every step.

During a deployment, old and new application versions run against the same database, and a rollback brings the old version back. Make breaking changes in releasable steps:

1. **Expand:** add the new column, table or index, without removing anything. New columns are nullable or have defaults.
2. **Migrate:** release code that writes both old and new forms, then backfill existing data ([DBC-04](#dbc-04--separate-data-migrations-and-run-them-in-safe-batches)), then switch reads to the new form.
3. **Contract:** in a later release, when no running version uses the old form, remove it.

A rename is therefore add, copy and drop, never a direct rename. Record which step a change belongs to in its description.

## DBC-04 — Separate data migrations, and run them in safe batches

**Applies when:** a change updates, moves or backfills existing rows · **Enforcement:** review + test · **Check:** data changes are separate from schema changes, idempotent, and measured on production-like volumes.

Keep data migrations apart from schema migrations, so each can be reviewed, timed and retried on its own. Write them to be idempotent and resumable, process large tables in batches with pauses, and avoid holding long locks. Measure the duration and locking on a copy with production-like volume before running in production; a migration that locks a busy table for minutes is an outage.

## DBC-05 — Plan the way back before changing data

**Applies when:** writing any migration · **Enforcement:** review · **Check:** the migration has a tested down step or a documented forward fix; destructive steps have a backup.

Each migration either has a reversing step that has been tested, or its description says why it cannot be reversed and how a problem would be fixed forward. Before destructive changes (dropping columns or tables, deleting or rewriting data), make sure a backup or restore point exists and has been verified, and keep removed data for an agreed period where the requirements allow. Drop columns and tables only in the contract step, after the code no longer uses them.

## DBC-06 — Apply migrations through the pipeline, in the same order everywhere

**Applies when:** deploying a change with migrations · **Enforcement:** tool · **Check:** the pipeline applies migrations to a disposable database first, then promotes them through environments in order; nobody applies them to production by hand.

The pipeline applies new migrations to a disposable database built from the last released schema and runs the tests ([TEST-18](../testing/backend.md#test-18--test-schema-migrations-and-compatibility)). The same migrations, unchanged, are then applied to each environment in order: test, staging, production. Decide and document whether migrations run before the application is deployed (the default for expand steps) or after (for contract steps). Review migrations like code, with particular attention to locks, index creation on large tables, and default values that rewrite whole tables.

## DBC-07 — Version reference data and keep schema checks current

**Applies when:** changing lookup data, seed data, configuration stored in tables, or the schema · **Enforcement:** review · **Check:** reference data changes are migrations or versioned seed scripts; the schema test script changed in the same commit as the schema.

Reference data that the application depends on (status lists, countries, permissions, user documentation stored in tables) is versioned in the backend repository as migrations or seed scripts, and applied like schema changes. Test and demonstration data stays out of production migrations. Update the read-only schema test script in the same change as the schema ([TEST-27](../testing/database.md#test-27--maintain-a-complete-read-only-schema-test-script)).
