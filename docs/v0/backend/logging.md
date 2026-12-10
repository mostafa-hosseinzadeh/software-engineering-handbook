# Logging

Logs are how operators and developers find out what a running system did. They are only useful when they are structured, complete at the boundaries, free of secrets, and delivered somewhere people can search. `backend.logging.sinks` ([settings](../settings.md#log-sinks)) lists where logs go.

## LOG-01 — Write structured logs with consistent fields

**Applies when:** writing any log entry · **Enforcement:** review + tool · **Check:** entries are key-value records with the project's standard fields; no values are only embedded in sentences.

Log events as structured records, not formatted sentences: a short constant message plus named fields (`orderId`, `durationMs`, `outcome`). Every entry carries the standard fields: time in UTC, level, service or application name, version, environment, and the correlation ID of the request or job. Use the same field names everywhere, written in the project's agreed naming convention, so searches work across services.

## LOG-02 — Use levels with agreed meanings

**Applies when:** choosing a log level · **Enforcement:** review · **Check:** levels match the project's definitions below.

- **Error:** an operation failed and needs attention; someone may be alerted.
- **Warning:** something unexpected happened and was handled, but may need attention if it repeats.
- **Information:** a significant business or lifecycle event: a request at a boundary, a state change, a job run.
- **Debug:** details for diagnosing problems; off by default in production, or sampled.

Expected outcomes, such as a validation failure caused by user input, are not errors.

## LOG-03 — Log at the boundaries, and each error once

**Applies when:** deciding what to log · **Enforcement:** review · **Check:** incoming and outgoing calls, important state changes and handled errors are logged; the same error is not logged at every layer.

Log each incoming request and outgoing call at the boundary (what, outcome, duration), the business decisions and state changes operators need to reconstruct what happened, and each error once, where it is handled, with its full context ([CODE-11](../shared/code-style.md#code-11--handle-exceptions-at-the-boundary-already-responsible-for-them)). Logging and re-throwing at every layer fills logs with duplicates that hide the cause.

## LOG-04 — Never log secrets or unnecessary personal data

**Applies when:** writing any log entry · **Enforcement:** review + test · **Check:** tests show sensitive fields are masked; no passwords, tokens, keys or full card numbers appear in logs.

Never log passwords, tokens, keys, connection strings, full card numbers or security answers ([GEN-08](../shared/working-principles.md#gen-08--protect-secrets-and-sensitive-data)). Log personal data only as far as the privacy requirements allow, masked or replaced by an identifier where possible. Do not log whole request or response bodies by default. Mask by field name centrally, in the logging setup, so a new endpoint cannot forget it.

## LOG-05 — Choose sinks for the environment, and keep them from hurting the application

**Applies when:** configuring where logs go · **Enforcement:** review + test · **Check:** sinks write asynchronously with bounded buffers; a failing sink does not fail or slow requests.

| Sink | Good for | Watch out for |
| --- | --- | --- |
| `console` (standard output) | Containers and platforms that collect output | Nothing is kept unless the platform collects it |
| `file` | Servers without a collector; local diagnosis | Rotation by size and time, retention, file permissions, a full disk |
| `database` | Small systems where operators query logs in the application's own tools | A separate connection and table outside business transactions, size limits and cleanup, indexes for operators' queries; never the only place errors go |
| `syslog` | The operating system's journal and existing log infrastructure | Message size limits; structured fields need a supported format |
| `opentelemetry` | A vendor-neutral pipeline to any backend, together with traces and metrics | Needs a collector to run and configure |
| `elasticsearch`, `loki`, `seq`, `splunk`, `datadog`, `cloud` | Central search, dashboards and alerts across services | Cost per volume; retention and access rules for the data they hold |

Write to sinks asynchronously with bounded buffers: when a sink is slow or down, drop or sample low-level entries rather than block requests, and report the logger's own failures to a fallback sink such as the console.

## LOG-06 — Configure logging per environment, and keep it for the right time

**Applies when:** setting up logging for an environment · **Enforcement:** review · **Check:** levels and sinks are configuration, not code; retention is defined per sink.

Set levels and sinks per environment in configuration, so a level can be raised briefly for diagnosis without a release. Define how long each sink keeps logs, by legal need and usefulness, and delete them afterwards. Sample high-volume debug or trace logs instead of turning them off completely.

## LOG-07 — Keep audit logs separate from diagnostic logs

**Applies when:** the requirements ask who did what and when · **Enforcement:** review · **Check:** audit records go to a dedicated, protected store with their own retention.

Diagnostic logs may be sampled, dropped under load and deleted early; audit records must not be. Write audit events (who, what, when, from where, with which result) to a dedicated store, protected against change and with their own retention and access rules, as part of the operation they record.
