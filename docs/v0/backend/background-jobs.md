# Background jobs

Work that runs outside a user's request: on a schedule, from a queue, as a long-running worker, or as a batch. Jobs fail in ways requests do not: they run twice, run on several instances, stop halfway, or silently stop running. Testing is in [TEST-19](../testing/backend.md#test-19--test-asynchronous-processing-for-duplicates-order-and-failure).

## JOB-01 — Choose the kind of job and where it runs

**Applies when:** adding a job · **Enforcement:** review · **Check:** the job's kind, trigger and hosting are stated in its description.

| Kind | Triggered by | Example |
| --- | --- | --- |
| Scheduled | Time (every night, every 5 minutes) | Expire unpaid orders |
| Queued | An event or request that should not wait | Send a confirmation email after an order |
| Long-running worker | Continuous input | Consume a message stream |
| Batch | A large, bounded piece of work | Recalculate prices for all products |

`backend.jobs.hosting` ([settings](../settings.md#background-jobs)) says where jobs run: `in-process` (default; inside the application's own processes, simple to deploy) or `separate-worker` (in dedicated processes, so jobs cannot slow down requests and can be scaled and deployed separately). Move to separate workers when jobs compete with requests for resources.

## JOB-02 — Make every job safe to run again

**Applies when:** writing a job · **Enforcement:** test · **Check:** running the job twice, or after an interruption, produces the same result as running it once.

Jobs are retried, duplicated by queues that deliver at least once, and interrupted by deployments. Design each job so that repeating it does no harm: select work by state ("orders unpaid for 30 minutes and not yet expired"), not by time windows that can be skipped or repeated; record what was processed; use idempotency keys for calls to other services ([REL-01](../shared/retries-and-idempotency.md#rel-01--correlate-attempts-to-one-logical-operation)).

## JOB-03 — Run scheduled jobs once per schedule, in an explicit time zone

**Applies when:** scheduling a recurring job · **Enforcement:** review + test · **Check:** with several instances the job runs once; its time zone and missed-run policy are stated.

- With several application instances, make sure a schedule triggers one run, through a single scheduler or a lock held in a shared store, with an expiry so a crashed instance does not block it forever.
- State the time zone of every schedule. Avoid schedules in the hour that daylight-saving changes skip or repeat, or use UTC.
- State what happens after downtime: skip missed runs, or catch up once. Never run all missed occurrences in a burst by accident.
- Do not let runs overlap: a run that is still busy when the next is due either delays the next or is skipped, by decision.

## JOB-04 — Bound every run, and stop cleanly

**Applies when:** writing a job that can take time · **Enforcement:** review · **Check:** the job has a timeout, reacts to shutdown, and long jobs resume from a checkpoint.

Give each run a maximum duration. React to shutdown signals by finishing or abandoning the current item and stopping, so deployments do not kill jobs halfway through an item. Long batches record progress (checkpoints) and resume from there, instead of starting again from the beginning.

## JOB-05 — Retry with limits, and make failures visible

**Applies when:** a job item fails · **Enforcement:** review · **Check:** retries have a limit and backoff; items that keep failing go to a visible place that someone monitors.

Retry transient failures with increasing delays and a maximum number of attempts. Items that still fail go to a dead-letter queue or a failed-items table, with the error and the number of attempts, where operators can see, retry or discard them. One bad item must not stop the rest of the work.

## JOB-06 — Limit concurrency to protect shared resources

**Applies when:** a job processes many items or calls other systems · **Enforcement:** review · **Check:** the job's parallelism and rate are limited and configurable.

Limit how many items a job processes at once and how fast it calls the database and external services, so a backlog cannot overload them or breach a provider's rate limits. Large jobs run in small transactions and leave room for user traffic.

## JOB-07 — Observe every run, and alert when a job does not run

**Applies when:** running jobs in any shared environment · **Enforcement:** tool · **Check:** each run is logged with its outcome; alerts exist for failures and for missing runs.

Log the start, end, duration, outcome and number of items processed (succeeded, failed, skipped) for every run, with a correlation ID. Alert when a job fails, when it takes much longer than usual, and when it has not run at all within its expected interval; a job that silently stopped is the most common job failure.

## JOB-09 — Keep job run statistics where the settings say

**Applies when:** `backend.jobs.statistics` is `database` · **Enforcement:** review + test · **Check:** every run writes one statistics row; rows older than the retention period are removed automatically.

`backend.jobs.statistics` ([settings](../settings.md#background-jobs)) chooses where run statistics go: `logs` (default; the run entries of [JOB-07](#job-07--observe-every-run-and-alert-when-a-job-does-not-run) only) or `database` (also a statistics table, so operators and the application's own screens can query job history without a log platform).

With `database`:

- Keep one row per run in a dedicated table: job name, run ID, instance, trigger (schedule, queue, manual), start and end time in UTC, duration, outcome, items processed, failed and skipped, and a short error summary without secrets or personal data ([LOG-04](logging.md#log-04--never-log-secrets-or-unnecessary-personal-data)).
- Write the row outside the job's business transactions, at start and again at the end, so failed and abandoned runs are recorded too; a run with a start and no end is visible as stuck.
- Keep a rolling window: delete rows older than `backend.jobs.statisticsRetentionDays` (default 30) in small batches, in a cleanup job that is itself recorded. Index the table for the queries operators run (job name and start time).
- Create and change the table through migrations ([DBC-01](database-changes.md#dbc-01--change-the-schema-only-through-versioned-migrations)). Never let a failure to write statistics fail the job; log it instead.
- Use the table for the "has not run" and "runs much longer than usual" alerts of [JOB-07](#job-07--observe-every-run-and-alert-when-a-job-does-not-run).

## JOB-08 — Configure, own and document every job

**Applies when:** adding or changing a job · **Enforcement:** review · **Check:** the job's schedule and switch are in configuration, and it has an owner and a runbook entry.

Put schedules, batch sizes, limits and an on-off switch in configuration, so operators can pause or tune a job without a release. Each job has an owning team and a runbook entry: what it does, what happens if it does not run, how to run it by hand, and how to recover from its failures.
