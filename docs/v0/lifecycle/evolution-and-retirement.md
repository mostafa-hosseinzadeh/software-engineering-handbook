# Evolution and retirement

Keeping a system healthy as it ages, and ending what is no longer needed. Day-to-day dependency rules are in [configuration and dependencies](../shared/configuration-and-dependencies.md); refactoring rules are in [refactoring and modernization](../shared/refactoring-and-modernization.md).

## EVO-01 — Keep a technical debt register and pay it down on purpose

**Applies when:** technical debt is found or planned · **Enforcement:** review · **Check:** debt is recorded with impact and proposed fix; a share of capacity goes to paying it down.

Record debt where work is planned ([REF-06](../shared/refactoring-and-modernization.md#ref-06--record-technical-debt-instead-of-fixing-it-on-the-side)): what it is, where, what it costs (slower changes, incidents, risk) and the proposed fix. Review the register regularly, rank items by cost and by how often the affected code changes, and reserve a steady share of capacity for the most expensive items, rather than waiting for a rewrite. Debt taken on deliberately to meet a date is recorded when it is taken, with a plan to repay it.

## EVO-02 — Keep the platform current

**Applies when:** languages, frameworks, runtimes, operating systems or services the system depends on approach the end of their support · **Enforcement:** review · **Check:** the end-of-support dates of major dependencies are tracked, and upgrades are planned before them.

Track the end-of-support dates of the language runtime, frameworks, databases, operating systems and cloud services the system uses, and plan upgrades well before them as [maintenance](../work/maintenance.md) or [modernization](../work/modernization.md) work. Small regular upgrades ([DEP-02](../shared/configuration-and-dependencies.md#dep-02--lock-versions-and-update-in-small-regular-steps)) keep large migrations rare.

## EVO-03 — Deprecate before removing, with notice and a path

**Applies when:** removing an API, an event, a feature or a supported version that others use · **Enforcement:** review · **Check:** the deprecation was announced with a date and a replacement; usage was measured before removal.

Announce the deprecation to the people affected, with the reason, the replacement, how to move, and the removal date, in release notes and, for APIs, in responses (for example deprecation headers) and documentation. Measure who still uses it, contact them before the date, and remove it only when usage has stopped or the announced date has passed by agreement. Removing a public contract follows the versioning rules ([VER-02](../delivery/versioning.md#ver-02--know-what-a-breaking-change-is-for-each-kind-of-artifact)).

## EVO-04 — Keep data only as long as it is needed

**Applies when:** data reaches the end of its retention period, or a person asks for deletion · **Enforcement:** tool + review · **Check:** retention periods are implemented by automated deletion or anonymization, including in backups, logs and copies.

Implement the retention periods agreed in the design ([DES-03](design-reviews.md#des-03--build-privacy-in-from-the-start)) with automated jobs that delete or anonymize data when it expires, recorded like other jobs ([JOB-07](../backend/background-jobs.md#job-07--observe-every-run-and-alert-when-a-job-does-not-run)). Cover every copy: backups (by their own expiry), logs, caches, search indexes, analytics and test environments. Keep what the law requires for as long as it requires, and no longer.

## EVO-05 — Retire systems completely

**Applies when:** a system, service or component is being shut down · **Enforcement:** review · **Check:** the retirement plan covers users, data, dependencies, infrastructure, access and documentation, and each item is closed.

Plan a retirement like a release: announce it ([EVO-03](#evo-03--deprecate-before-removing-with-notice-and-a-path)); move users and integrations to the replacement; decide for all data whether it is migrated, archived under its retention rules, or deleted; remove infrastructure, scheduled jobs, monitoring, alerts and DNS entries; revoke credentials, secrets and access; archive the repository and documentation with a note saying what replaced it. A half-retired system keeps costing money and exposing data.
