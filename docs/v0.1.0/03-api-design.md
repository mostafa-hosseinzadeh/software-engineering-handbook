# 3. API design

## API-01 — Keep URLs short; prefer request bodies for parameters

Keep every URL **strictly shorter than 80 characters** (79 at most). Also check the limits of the actual gateway, reverse proxy or web server that serves the route, including any deployment prefix that is part of the request path; infrastructure limits may be stricter than this budget.

Prefer passing parameters in a request DTO in a **POST body**. When a parameterized GET would exceed the budget or a confirmed infrastructure limit, convert that operation to POST with body binding within the task, and update its callers, API documentation and tests. Never put a body on a GET. GET remains right for operations whose URLs stay within the limit. Do not migrate unrelated endpoints as part of another task.

## API-02 — Prefer GET and POST; obtain approval for other verbs

Use **GET** for safe reads and **POST** for everything else. Introduce another verb (PUT, PATCH, DELETE, …) only when both conditions hold:

1. The same project already uses that verb for a comparable operation.
2. The person responsible for the task explicitly approves the departure **before implementation**.

When asking, show the comparable usage and the concrete proposed operation. Existing precedent by itself is not approval ([GEN-06](01-working-principles.md#gen-06--ask-before-departing-from-a-must)). An external provider's required HTTP method stays as the provider defines it.

Check the method allowlist of the route in the gateway or proxy as well: a controller attribute does not make a method reachable through a route that only forwards POST.

## API-03 — Use a project and version prefix for routes

New API routes follow `/api/{project}/{version}/{resource-or-action}`, for example `/api/inventory/v1/orders`. Use the same project segment throughout the project and an explicit version such as `v1`.

When a project documents a different established routing convention, follow that convention consistently instead. Migrating existing routes is a contract change: coordinate it with gateway mappings, callers, API documentation and project documentation, and keep [API-01](#api-01--keep-urls-short-prefer-request-bodies-for-parameters) and [API-02](#api-02--prefer-get-and-post-obtain-approval-for-other-verbs). Record nonconforming routes as migration gaps rather than claiming compliance.

## API-04 — Preserve the public error contract

Every API has an error contract: HTTP status codes, an envelope shape, a message field, error codes. Identify the contract actually used by the endpoint and by anything in front of it (gateways or proxies that inspect or normalize responses) before changing an error path.

- Return errors through the established contract, including automatic model-validation and exception-handling paths, not only explicit controller branches.
- Make sure the user-facing message is placed in the field the contract defines. Watch for overloads where a string silently binds to a data parameter instead of a message parameter.
- Do not replace the envelope with an ad hoc object or a different framework type.
- Verify the actual HTTP status, body and message of a failing request, and document the real contract in the API documentation.

Do not migrate an endpoint to a different envelope unless that migration is part of the task.

## API-05 — Accept a sort field and a direction

For new APIs that support sorting, accept a field name and a direction string: `asc` for ascending, `desc` (also accept `dsc`) for descending. The direction defaults to `asc` when a field is given. When no field is given, apply the resource's default order (see [DATA-02](05-data-and-persistence.md#data-02--record-modification-metadata-on-creation-and-list-recent-changes-first)). Apply sorting before pagination.

If the project already has a sorting convention, follow its parameter names, request structure and defaults instead of introducing a competing one.

## API-06 — Expose API documentation only in development

Enable interactive API documentation (Swagger UI, OpenAPI document endpoints and similar) only when the hosting environment is **Development**, using the project's existing environment check. Keep both the UI and the document URLs unavailable in every other environment, including staging, production and an unset environment. Hiding a link is not enough. A debug build must not enable them by itself.

Verify that the UI and document URLs work in Development and return nothing useful elsewhere, without changing normal API routes or authentication.

## API-07 — Document local-testing inputs without trusting them

When an API relies on identity or context injected by a trusted upstream component (for example a gateway that turns a token into a header), you may document that header as an **optional** parameter in the development-only API documentation so developers can test locally. Mark it `required: false` and explain its purpose. This never authorizes trusting caller-supplied identity in other environments; preserve the real authentication path.

## API-08 — Keep authorization and response metadata on actions

When editing an action, preserve its authorization attributes and response-type annotations. Add matching annotations to new actions, following comparable actions for success and error statuses. Annotations describe the contract; they do not change runtime behavior, so verify the behavior separately and keep documentation and generated clients aligned.
