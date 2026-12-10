# Error handling across boundaries

How errors travel through a system: from where they happen, across layers, modules and services, to the user. Inside one method, the local error vocabulary and the boundary rules in [code style](code-style.md) apply ([CODE-06](code-style.md#code-06--preserve-each-projects-result-and-error-vocabulary), [CODE-11](code-style.md#code-11--handle-exceptions-at-the-boundary-already-responsible-for-them)).

## ERR-01 — Separate expected outcomes from unexpected failures

**Applies when:** designing how an operation reports problems · **Enforcement:** review · **Check:** expected outcomes are part of the operation's result; unexpected failures are exceptions or failure results handled at a boundary.

**Expected outcomes** are part of the business: invalid input, a rule that forbids the action, something not found, a conflict with the current state. Return them in the project's result vocabulary, with a stable code, and handle them close to where they occur. **Unexpected failures** are bugs or broken dependencies: a null where none should be, a database that is down. Let them travel to the boundary responsible for them, which logs them once ([LOG-03](../backend/logging.md#log-03--log-at-the-boundaries-and-each-error-once)) and turns them into a generic response.

## ERR-02 — Translate errors at every boundary

**Applies when:** an error crosses from one layer, module or service to another · **Enforcement:** review · **Check:** errors leaving a boundary use the receiver's vocabulary and expose no internal details.

Each boundary converts errors into the vocabulary of the side that receives them: a database constraint violation becomes a business conflict; a provider's error code becomes the project's own code; an internal failure becomes a generic error with a correlation ID. Never pass stack traces, internal messages, query text or provider responses to callers outside the system. Keep the original error, with its context, in the logs.

## ERR-03 — Use one error format for each public API

**Applies when:** an API returns an error · **Enforcement:** test · **Check:** every error response, including those from frameworks and gateways, follows the configured format.

When a project already has an error contract, preserve it ([API-04](../backend/api-design.md#api-04--preserve-the-public-error-contract)). When it has none, `api.errorFormat` ([settings](../settings.md#error-format)) selects `rfc9457`: Problem Details for HTTP APIs, with `type`, `title`, `status`, `detail` and `instance`, plus a stable error code and the correlation ID as extension members, and field-level validation errors in a list. Make sure errors produced outside the application code (unknown routes, rejected requests, unhandled exceptions) use the same format.

## ERR-04 — Say whether an error is worth retrying

**Applies when:** returning or handling an error that a caller might retry · **Enforcement:** review · **Check:** responses distinguish retryable from final errors; callers retry only retryable ones.

Make it clear to callers whether trying again may help: use the protocol's signals (for HTTP, status codes such as 429 and 503 with a `Retry-After` header for temporary problems, 4xx for problems the caller must fix). Callers retry only temporary failures, with backoff and a limit, and only operations that are safe to repeat ([REL-01](retries-and-idempotency.md#rel-01--correlate-attempts-to-one-logical-operation)).

## ERR-05 — Never swallow errors

**Applies when:** catching an error · **Enforcement:** review · **Check:** every catch either handles the error completely, converts it with its cause, or lets it continue; none ignores it silently.

An empty catch, or one that only logs and carries on as if nothing happened, hides failures until they surface somewhere far away. When catching, either fully handle the situation (with a recorded reason why carrying on is correct), convert the error into the right vocabulary keeping its cause, or let it continue to the responsible boundary. Fail fast on conditions the program cannot recover from, such as invalid configuration at startup ([CONF-01](configuration-and-dependencies.md#conf-01--keep-configuration-out-of-code-and-validate-it-at-startup)).
