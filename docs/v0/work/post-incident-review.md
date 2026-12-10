# Post-incident review

Knowledge task: learn from an incident and decide what will prevent or shorten the next one. It changes no code.

- **Typical request:** "Write the review for yesterday's checkout outage."
- **Requirement:** the incident record, its timeline and its severity.
- **Read:** [INC-05](../operations/incident-management.md#inc-05--review-every-serious-incident-without-blame), [INC-06](../operations/incident-management.md#inc-06--track-follow-up-actions-to-completion), [WORK-05](README.md#work-05--knowledge-tasks-change-nothing-and-show-their-evidence), [analysis](analysis.md).
- **May change:** the review document and follow-up tasks only.
- **Must not change:** code, configuration or data; the review proposes changes, which are done as their own tasks.
- **Before starting:** the timeline, logs, metrics and alerts of the incident, preserved during the response; the people involved.
- **Deliver:** a written review with summary, impact (users, duration, data, money), timeline, contributing causes, what helped and hindered detection and recovery, and follow-up actions, each with an owner and a due date.
- **Done when:** the people involved have reviewed it, it is shared, and every action is a task with an owner.
- **Review focus:** is it free of blame, does it find system and process causes rather than stopping at "human error", are the actions specific and owned?
