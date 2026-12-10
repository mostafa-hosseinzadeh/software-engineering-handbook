# Non-functional requirements catalog

Walk through this list for every feature ([REQ-06](requirements.md#req-06--state-non-functional-requirements-with-measurable-targets)). For each quality that matters, write a target and how it will be checked. For the rest, write "no change". The examples are illustrations, not recommended values.

| Quality | Ask | Example target | Checked by |
| --- | --- | --- | --- |
| **Performance** | How fast must it respond, under which load? | 95% of order searches return within 500 ms with 200 concurrent users | Load test in the pipeline or before release |
| **Scalability** | How much growth must it absorb without redesign? | Handles three times today's daily orders by adding instances only | Load test at the target volume |
| **Availability** | How much downtime is acceptable, and when? | 99.9% monthly during business hours; planned maintenance announced 48 hours ahead | Monitoring against a service level objective |
| **Recoverability** | How much data may be lost, how fast must it come back? | At most 15 minutes of data lost; service restored within 1 hour | Restore drill |
| **Security** | Who may do what? Which threats matter? | Only the order's customer and support staff can view it; checked on every request | Authorization tests; security review against the OWASP ASVS level chosen by the project |
| **Privacy** | Which personal data is collected, why, for how long, and who sees it? | Phone numbers are masked in logs and deleted 90 days after account closure | Log review; retention job test |
| **Accessibility** | Which standard applies? | WCAG 2.2 level AA | Automated checks and a manual keyboard and screen-reader pass ([TEST-22](../testing/frontend.md#test-22--check-accessibility-automatically-and-by-hand)) |
| **Usability** | Can the intended users complete the task unaided? | 4 of 5 test users complete a refund without help | Usability test with a prototype ([UX-04](../frontend/ui-prototyping.md#ux-04--validate-prototypes-with-users-and-record-what-was-learned)) |
| **Localization** | Which languages, scripts, formats and directions? | Persian and English; right-to-left layout; local calendar for dates | Tests per locale ([TEST-25](../testing/frontend.md#test-25--test-localization-and-right-to-left-layouts)) |
| **Compatibility** | Which browsers, devices, operating systems, API versions or clients? | Last two versions of major browsers; existing API clients keep working | Test matrix; contract tests ([TEST-16](../testing/backend.md#test-16--verify-contracts-at-service-and-api-boundaries)) |
| **Observability** | What must operators be able to see and be alerted on? | Every failed payment is logged with a correlation ID and alerts after 5 failures in 10 minutes | Review of logs, metrics and alert rules |
| **Maintainability** | What must stay easy to change? | Payment providers can be added without changing order code | Design review |
| **Compliance** | Which laws, regulations, contracts or policies apply? | Invoices kept for the legally required period | Review by the responsible person |
| **Cost** | What may it cost to run? | Infrastructure cost grows no more than 10% | Cost report after release |
