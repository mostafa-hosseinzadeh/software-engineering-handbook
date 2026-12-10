# Retries, idempotency and operation lifetime

Clients, gateways and users retry. A timeout or a dropped connection does **not** mean the backend work failed or rolled back. Every endpoint must behave correctly when the same logical request arrives more than once.

Before choosing a remedy, find the actual client retry policy, gateway and server timeouts, the backend cancellation flow and the provider's behavior. The examples below assume a client that retries after 30 seconds; substitute the real numbers.

## REL-01 — Correlate attempts to one logical operation

**Applies when:** an operation can be retried and has side effects · **Enforcement:** review + test · **Check:** a retry with the same key and input yields one execution and the same result.

Identify one user action with a stable key created **before the first attempt** and reused on every retry: an existing order or operation ID when it identifies the action, otherwise an idempotency key agreed with the client. An ID returned only in the lost response, a new key per HTTP attempt, or matching request bodies cannot reliably identify the action. Intentional repeated actions must remain possible.

Scope the record by trusted caller (and tenant), operation and key, and store a fingerprint of the validated input. Authenticate and authorize before replaying. A reused key with different input must return a clear error through the existing contract. Never return another caller's response.

## REL-02 — Claim atomically before side effects

**Applies when:** concurrent attempts of the same operation are possible · **Enforcement:** test · **Check:** concurrent attempts produce one side effect.

Claim the operation atomically before any side effect. Concurrent attempts with the same key must share one execution; separate "does it exist?" checks followed by execution are not enough. While the operation runs, a retry joins a bounded wait for the result or receives an agreed pending response. A retry must never start a second payment, save or provider call.

Use shared atomic storage or a uniqueness constraint when the service runs on more than one instance. A process-local dictionary or memory cache does not survive restarts or cover other instances.

## REL-03 — Persist and replay the outcome

**Applies when:** a client may retry after losing a response · **Enforcement:** test · **Check:** a retry inside the window replays the stored outcome.

Persist the final response, or enough durable data to reproduce it, **before** delivering it to the original connection. Replay its status, body, content type and stable headers; do not replay cookies, credentials or per-attempt transport headers. Preserve the original terminal outcome, including business failures. A dropped connection is not a business failure.

Cover the whole retry window. With retries every 30 seconds up to 90 seconds, attempts arrive at t = 0, 30, 60 and 90 s. Retain completed responses for **at least the retry window after completion**: an operation finishing at t = 45 s stays replayable until at least t = 135 s. Protect the in-progress record for the operation's full lifetime. Add margin for scheduling and network delay.

```mermaid
sequenceDiagram
    participant C as Client
    participant S as Service
    C->>S: t=0 start with stable key
    Note over S: claim atomically<br/>before side effects
    C->>S: t=30 retry, same key and input
    Note over S: join or return<br/>agreed pending result
    Note over S: t=45 persist final<br/>outcome before delivery
    S-->>C: final result if still connected
    C->>S: t=60 / t=90 retry
    S-->>C: replay the same final result
    Note over S: retain at least<br/>until t=135
```

Expiry of a replay record never authorizes repeating a payment or another irreversible action. If a provider outcome or a post-commit write is uncertain, reconcile using the operation or provider reference before repeating work. Commit business state and its completion record together where possible. Ordinary reads stay fresh unless the client is explicitly retrying the same logical read.

## REL-04 — Keep accepted work alive when the request ends

**Applies when:** accepted work must finish after the client disconnects · **Enforcement:** test · **Check:** work completes after the request is cancelled.

When accepted work must complete even if the client disconnects, separate its lifetime from the request's cancellation token. Use a bounded, service-owned deadline, and keep explicit business cancellation and host-shutdown handling. Cancelling one attempt's wait must not cancel the shared operation. Request-bound reads and work that has not been accepted should still honor request cancellation.

Run work that outlives the request in the project's managed worker or queue, with its own dependency scope. Copy the validated input and trusted identity it needs. Do not keep references to the request context, a request-scoped database context or controller dependencies, and do not use unobserved fire-and-forget tasks as a reliability fix. Use durable acceptance when the work must survive a restart. Keeping work alive cannot restore a closed connection; the result still needs replay or retrieval.

## REL-05 — Choose a workaround and verify it

**Applies when:** choosing how to make an operation retry-safe · **Enforcement:** review · **Check:** the chosen approach and its timing values are documented and tested.

Choose, in order of preference, within the task:

1. **Reuse the operation and replay its response** (REL-01 to REL-03), combined with REL-04 where accepted work must finish. Neither response caching alone nor disabling cancellation alone prevents duplicates.
2. **Asynchronous request-reply for long work.** Accept once, return a stable operation reference promptly and let the client poll a status endpoint for the result. Keep the project's error contract ([API-04](../backend/api-design.md#api-04--preserve-the-public-error-contract)) and agree the pending/status response with the client.
3. **Coordinate timeout and retry settings.** Align client, gateway, server and provider timeouts, or disable automatic retries for unsafe operations until they have a stable key. Increasing a server timeout cannot change a client's retry interval.

Verify: completion after the first retry interval, overlapping retries including the last one in the window, loss of the original response after commit, exactly one business execution with the same final response, caller isolation, rejection of a reused key with different input, cancellation and deadline behavior, and recovery after expiry, restart or routing to another instance. For payments, include an uncertain provider outcome. Report the chosen timing and retention values and any client or deployment dependency still open.
