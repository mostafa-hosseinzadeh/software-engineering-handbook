# Release management

Deciding when a release goes to users, who approves it, and who is told. The mechanics of branching, versioning and deployment are in the [delivery part](../delivery/README.md); the [release card](../work/release.md) describes the task.

## RM-01 — Approve releases in proportion to their risk

**Applies when:** a release is ready for production · **Enforcement:** tool + review · **Check:** the release's risk class is known, and its approval is recorded by the pipeline or by the named approver.

- **Standard changes** (small, tested, reversible, following a known pattern) are approved by passing the pipeline's gates and review; no extra meeting is needed.
- **Significant changes** (contract or schema changes, payment or security changes, large migrations, changes that are hard to reverse) need approval from a named person who knows the risk, recorded in the pipeline or release record, with the rollback plan ([CD-04](../delivery/pipelines-and-deployment.md#cd-04--roll-out-gradually-and-know-how-to-go-back)).
- **Emergency changes** ([hotfix](../work/hotfix.md)) may be approved by the on-call lead and reviewed after the fact.

Approval steps that never stop anything only slow delivery: keep them for changes where judgment matters.

## RM-02 — Release when the team can respond

**Applies when:** scheduling a release · **Enforcement:** review · **Check:** the release time is one at which the people who can fix problems are available; maintenance with downtime is announced.

Release when the people who can diagnose and fix problems are working and support is available, not just before a weekend or holiday, unless the change is urgent. Respect agreed freeze periods around critical business dates. When a release needs downtime or degraded service, announce a maintenance window to users in advance.

## RM-03 — Tell the right people before and after a release

**Applies when:** releasing a change that users, support or other teams will notice · **Enforcement:** review · **Check:** support and dependent teams were informed before the release; users get release notes; the status page is current.

Before the release, brief support and the teams that depend on the change: what changes, what users may ask, and known issues ([QA-04](quality-assurance.md#qa-04--treat-found-problems-by-severity-not-by-who-found-them)). After it, publish user release notes ([UDOC-06](../shared/user-documentation.md#udoc-06--publish-release-notes-for-users)) and mark the delivered requirements as implemented ([REQ-09](requirements.md#req-09--trace-requirements-to-plans-code-tests-and-releases)). Keep a status page, or an equivalent channel, current during maintenance and incidents.
