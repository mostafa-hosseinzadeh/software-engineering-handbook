# Manual quality assurance

What automated tests do not cover: exploring the product as a person would, and the owner's acceptance. Automated testing is in the [testing part](../testing/README.md).

## QA-01 — Explore with a charter and a time box

**Applies when:** a feature is ready for testing, or an area changed significantly · **Enforcement:** review · **Check:** exploratory sessions have a written charter, a time box and recorded findings.

Exploratory testing finds what nobody thought to write a test for. Run it in sessions with a charter ("explore partial refunds with mixed payment methods to find calculation and display problems"), a time box (usually 30 to 90 minutes), and notes of what was tried and found. Vary inputs, order of actions, roles, devices, languages and network conditions. Record each problem found as a bug report with steps to reproduce ([REQ-01](requirements.md#req-01--start-every-task-from-a-written-requirement-in-proportion-to-its-size)), and turn the important ones into automated tests.

## QA-02 — Accept against the acceptance criteria, and record sign-off

**Applies when:** a requirement's implementation is complete · **Enforcement:** review · **Check:** the owner checked each acceptance criterion in a production-like environment and the sign-off is recorded.

The requirement's owner, or someone they delegate, checks each acceptance criterion in an environment that resembles production, with realistic synthetic data ([TEST-05](../testing/core.md#test-05--keep-test-data-minimal-explicit-and-synthetic)). Record the result per criterion and the sign-off (who and when) in the requirement's revision history. A criterion that fails sends the item back; a criterion that turns out to be wrong goes through change control ([REQ-08](requirements.md#req-08--change-requirements-through-revisions-never-silently)).

## QA-03 — Keep test environments realistic and safe

**Applies when:** preparing an environment for manual testing · **Enforcement:** review · **Check:** the environment runs the release candidate's artifact, with synthetic data that covers the cases to test, and no real personal data.

Test the same artifact that will be released ([CD-02](../delivery/pipelines-and-deployment.md#cd-02--build-once-promote-the-same-artifact)), with configuration close to production. Use synthetic data that covers the cases to be tested, including large volumes, long names, right-to-left text and edge values. Never copy real personal data into test environments; when production-like data is needed, use properly anonymized data.

## QA-04 — Treat found problems by severity, not by who found them

**Applies when:** manual testing finds a problem · **Enforcement:** review · **Check:** every finding has a severity and a decision: fix before release, fix later, or accept.

Rate each finding by its impact on users and the business. Problems that break acceptance criteria, security or data block the release; others are scheduled or explicitly accepted by the owner, with the decision recorded. Known accepted problems are listed in the release notes where users may meet them.
