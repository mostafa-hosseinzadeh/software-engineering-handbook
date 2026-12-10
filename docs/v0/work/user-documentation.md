# User documentation update

Change task: write or update documentation for the people who use the system.

- **Typical request:** "Update the user documentation for partial refunds."
- **Requirement:** the user-visible change to document, usually by requirement ID, and the audience.
- **Read:** [UDOC-01](../shared/user-documentation.md#udoc-01--update-user-documentation-with-every-user-visible-change) to [UDOC-06](../shared/user-documentation.md#udoc-06--publish-release-notes-for-users), the `userDocumentation` [settings](../settings.md#user-documentation), [DOC-06](../shared/documentation.md#doc-06--documentation-languages) and, for Persian, [Persian documentation](../shared/persian-documentation.md).
- **May change:** user documentation files in the configured repository, path and formats; help content seed data for the `database` format; user release notes.
- **Must not change:** application behavior, code or tests; generated formats by hand.
- **Before starting:** the current behavior to describe, verified in the running application or its tests, not assumed from the requirement alone.
- **Deliver:** updated pages in every configured language, organized by user task, with current screenshots from synthetic data; regenerated HTML or PDF through the pipeline; user release notes where the change is released.
- **Done when:** every affected page matches the current behavior in every language, generated formats build, and links from the application to the help work when `serveInApp` is on.
- **Review focus:** does it describe what users actually see, in their words, by task; are all languages updated; are internal terms and real personal data absent?
