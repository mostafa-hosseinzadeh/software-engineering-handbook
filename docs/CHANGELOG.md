# Changelog

All notable changes to the handbook are recorded here. Each version lives in its own folder under `docs/`, and older versions stay available side by side.

## 0.2.0 — 2026-12-10

- Add project settings: a `handbook.settings.json` file, with an example and a JSON schema, records the tradeoffs a project selects.
- API-01: URL style is configurable (`short` with `api.maxUrlLength`, default 79, or `long`).
- API-02: allowed HTTP methods are configurable (`api.allowedHttpMethods`, default `GET` and `POST`).
- DOC-01: documentation now defaults to the source repository (`documentation.path`, default `docs`); a separate repository with a configurable suffix remains an option.
- DOC-06: documentation languages are configurable (`documentation.languages`, primary first).
- CODE-16 (new): code comment language and policy are configurable (`codeComments.language`, `codeComments.policy`).

## 0.1.0 — 2026-12-10

First version of the unified handbook for humans and AI agents.

- Working principles, code style and structure.
- API design, retries and idempotency, data and persistence, integrations and payments.
- Project documentation and Persian documentation.
- Change workflow and review checklist.
