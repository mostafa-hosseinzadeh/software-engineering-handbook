# Testing

Tests protect behavior so that changes, including changes made by AI agents, can be made and reviewed with confidence. This part applies to every project; read the backend and frontend pages for the parts listed in `project.parts`.

| Page | Rules | Covers |
| --- | --- | --- |
| [Strategy and core rules](core.md) | TEST-01 to TEST-13 | Test sizes and scope, test shape, behavior over implementation, determinism, test data, structure and naming, test doubles, never weakening tests, regression and characterization tests, flaky tests, coverage, when to run what |
| [Backend testing](backend.md) | TEST-14 to TEST-19 | Domain logic, integration with real dependencies, contracts, API behavior, migrations, asynchronous processing |
| [Frontend testing](frontend.md) | TEST-20 to TEST-25 | User-facing component tests, network boundaries and UI states, accessibility, end-to-end journeys, visual regression, localization and right-to-left layouts |
| [Database tests](database.md) | DATA-05, DATA-06 | Disposable test databases, read-only schema validation, schema test scripts |

## Which tests a change needs

| Change | Tests to add or update |
| --- | --- |
| New or changed behavior ([feature](../work/feature.md)) | Tests for the new behavior at the smallest size that proves it, including error and boundary cases |
| [Bug fix](../work/bug-fix.md) | A regression test that fails before the fix ([TEST-09](core.md#test-09--start-every-bug-fix-with-a-failing-regression-test)) |
| [Refactoring](../work/refactoring.md) or [modernization](../work/modernization.md) | None changed; characterization tests first if coverage is missing ([TEST-10](core.md#test-10--characterize-untested-code-before-changing-it)) |
| API contract change | API behavior and contract tests ([TEST-16](backend.md#test-16--verify-contracts-at-service-and-api-boundaries), [TEST-17](backend.md#test-17--test-api-behavior-including-failures)) |
| Schema change | Migration test and updated schema test script ([TEST-18](backend.md#test-18--test-schema-migrations-and-compatibility), [DATA-06](database.md#data-06--maintain-a-complete-read-only-schema-test-script)) |
| [Maintenance](../work/maintenance.md) | Existing suites must pass unchanged; add tests only for behavior the upgrade forces to change |
