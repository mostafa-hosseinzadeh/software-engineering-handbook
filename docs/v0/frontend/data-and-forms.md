# Consuming APIs and forms

How the frontend talks to the backend and collects input. The backend side of the same contracts is in [API design](../backend/api-design.md) and [retries and idempotency](../shared/retries-and-idempotency.md).

## FE-12 — Call the backend only through the data-access layer, with timeouts

**Applies when:** fetching or sending data · **Enforcement:** review · **Check:** components contain no direct network calls; every call has a timeout.

All requests go through the data-access layer ([FE-02](structure.md#fe-02--separate-presentation-state-and-data-access)), which adds authentication, correlation IDs, timeouts and the mapping of error responses in one place. Choose timeouts per kind of call, so that a slow request ends in a clear message instead of an endless spinner.

## FE-13 — Retry only what is safe, and never submit twice

**Applies when:** retrying requests or handling submissions · **Enforcement:** test · **Check:** tests show a retried submission creates one result ([TEST-21](../testing/frontend.md#test-21--fake-the-network-at-its-boundary-and-cover-every-ui-state)).

Retry reads automatically on transient failures, with backoff and a limit. Retry operations that change data only when they carry an idempotency key, generated once per user action and reused on every attempt ([REL-01](../shared/retries-and-idempotency.md#rel-01--correlate-attempts-to-one-logical-operation)). Disable or guard submit actions while a submission is in flight, so a double click or a slow network cannot create duplicates.

## FE-14 — Show every state of the data, and the real error

**Applies when:** displaying data from the backend · **Enforcement:** review + test · **Check:** each data-driven view has loading, empty, error and success states.

Every view that loads data shows loading, empty, error and success states; an empty list and a failed request never look the same. Show the error message the backend's error contract provides for the user ([API-04](../backend/api-design.md#api-04--preserve-the-public-error-contract)), and a generic message with a correlation ID for unexpected errors, so support can find the cause. Offer a retry where it makes sense. Never show stack traces or internal details.

## FE-15 — Validate on the client for the user, on the server for correctness

**Applies when:** building a form · **Enforcement:** review + test · **Check:** the server rejects invalid input even when client validation is bypassed, and the form shows server errors.

Client-side validation exists to give quick feedback; it never replaces server-side validation, which is the authority. Keep the rules consistent, ideally from one shared definition or the API description. Show server validation errors next to the fields they belong to, and errors that belong to no field at the top of the form.

## FE-16 — Make forms forgiving

**Applies when:** building or changing a form · **Enforcement:** review · **Check:** input survives errors, and leaving a form with unsaved changes asks first.

- Keep the user's input after any error; never clear a form because a request failed.
- Validate a field after the user leaves it or submits, not on every keystroke before they have finished.
- Move focus to the first invalid field on submit, and describe what is wrong and how to fix it ([FE-17](accessibility-and-i18n.md#fe-17--build-on-semantic-html-and-support-the-keyboard)).
- Warn before leaving a page with unsaved changes.
- Accept input in the formats users naturally type (spaces in card numbers, local digits) and normalize it.
