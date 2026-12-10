# API design

## API-01 — Keep URLs within the configured style

**Applies when:** adding or changing a route · **Enforcement:** tool + review · **Check:** route length is within the configured style and limit.

Apply the project's `api.urlStyle` setting ([settings](../settings.md)); the default is `short`.

**`short` (default).** Keep every URL at most `api.maxUrlLength` characters (default 79, that is, strictly shorter than 80). Prefer passing parameters in a request DTO in a **POST body**. When a parameterized GET would exceed the limit, convert that operation to POST with body binding within the task, and update its callers, API documentation and tests. GET remains right for operations whose URLs stay within the limit.

**`long`.** There is no project length budget. Reads may take parameters in the query string. Use a body when parameters are large or structured.

In both styles:

- Check the limits of the actual gateway, reverse proxy or web server that serves the route, including any deployment prefix that is part of the request path; infrastructure limits may be stricter than the setting.
- Never put a body on a GET, and never put secrets or personal data in a URL.
- Do not migrate unrelated endpoints as part of another task.

## API-02 — Use the allowed HTTP methods; obtain approval for others

**Applies when:** choosing an HTTP method · **Enforcement:** tool + review · **Check:** methods outside the allowed list have recorded approval.

Use the methods listed in `api.allowedHttpMethods` (default `GET` and `POST`): GET for safe reads, and the other listed methods for their usual semantics. Introduce a method outside the list only when both conditions hold:

1. The same project already uses that method for a comparable operation.
2. The person responsible for the task explicitly approves the departure **before implementation**.

When asking, show the comparable usage and the concrete proposed operation. Existing precedent by itself is not approval ([GEN-06](../shared/working-principles.md#gen-06--ask-before-departing-from-a-must)). An external provider's required HTTP method stays as the provider defines it. Adding a method to the list is a project-level decision recorded in the settings file, not a per-task shortcut.

Check the method allowlist of the route in the gateway or proxy as well: a controller attribute does not make a method reachable through a route that only forwards some methods.

## API-03 — Use a project and version prefix for routes

**Applies when:** adding routes · **Enforcement:** tool · **Check:** routes start with the project and version prefix.

New API routes follow `/api/{project}/{version}/{resource-or-action}`, for example `/api/inventory/v1/orders`. Use the same project segment throughout the project and an explicit version such as `v1`.

When a project documents a different established routing convention, follow that convention consistently instead. Migrating existing routes is a contract change: coordinate it with gateway mappings, callers, API documentation and project documentation, and keep [API-01](#api-01--keep-urls-within-the-configured-style) and [API-02](#api-02--use-the-allowed-http-methods-obtain-approval-for-others). Record nonconforming routes as migration gaps rather than claiming compliance.

## API-04 — Preserve the public error contract

**Applies when:** changing an error path · **Enforcement:** test · **Check:** a failing request returns the documented status, envelope and message.

Every API has an error contract: HTTP status codes, an envelope shape, a message field, error codes. Identify the contract actually used by the endpoint and by anything in front of it (gateways or proxies that inspect or normalize responses) before changing an error path.

- Return errors through the established contract, including automatic model-validation and exception-handling paths, not only explicit controller branches.
- Make sure the user-facing message is placed in the field the contract defines. Watch for overloads where a string silently binds to a data parameter instead of a message parameter.
- Do not replace the envelope with an ad hoc object or a different framework type.
- Verify the actual HTTP status, body and message of a failing request, and document the real contract in the API documentation.

Do not migrate an endpoint to a different envelope unless that migration is part of the task.

## API-05 — Accept a sort field and a direction

**Applies when:** adding sorting to an API · **Enforcement:** test · **Check:** field, direction and default ordering behave as documented.

For new APIs that support sorting, accept a field name and a direction string: `asc` for ascending, `desc` (also accept `dsc`) for descending. The direction defaults to `asc` when a field is given. When no field is given, apply the resource's default order (see [DATA-02](data-and-persistence.md#data-02--record-modification-metadata-on-creation-and-list-recent-changes-first)). Apply sorting before pagination.

If the project already has a sorting convention, follow its parameter names, request structure and defaults instead of introducing a competing one.

## API-06 — Expose API documentation only in development

**Applies when:** configuring API documentation endpoints · **Enforcement:** test · **Check:** documentation URLs are unavailable outside Development.

Enable interactive API documentation (Swagger UI, OpenAPI document endpoints and similar) only when the hosting environment is **Development**, using the project's existing environment check. Keep both the UI and the document URLs unavailable in every other environment, including staging, production and an unset environment. Hiding a link is not enough. A debug build must not enable them by itself.

Verify that the UI and document URLs work in Development and return nothing useful elsewhere, without changing normal API routes or authentication.

## API-07 — Document local-testing inputs without trusting them

**Applies when:** documenting inputs normally supplied by a trusted upstream · **Enforcement:** review · **Check:** the input is optional and never trusted outside development.

When an API relies on identity or context injected by a trusted upstream component (for example a gateway that turns a token into a header), you may document that header as an **optional** parameter in the development-only API documentation so developers can test locally. Mark it `required: false` and explain its purpose. This never authorizes trusting caller-supplied identity in other environments; preserve the real authentication path.

## API-08 — Keep authorization and response metadata on actions

**Applies when:** editing or adding endpoint actions · **Enforcement:** tool + review · **Check:** authorization and response metadata are present.

When editing an action, preserve its authorization attributes and response-type annotations. Add matching annotations to new actions, following comparable actions for success and error statuses. Annotations describe the contract; they do not change runtime behavior, so verify the behavior separately and keep documentation and generated clients aligned.
