# Configuration, secrets and dependencies

What the code depends on but does not contain: configuration, secrets and third-party packages. Mistakes here are among the most common causes of incidents and breaches.

## CONF-01 — Keep configuration out of code, and validate it at startup

**Applies when:** adding a value that differs between environments or may need to change without a release · **Enforcement:** review · **Check:** the value is configuration with a documented key, a safe default or none, and is validated when the application starts.

Values that differ between environments (addresses, limits, feature switches, schedules) are configuration, not constants in code. Give each setting a documented name, type and meaning; keep defaults safe for production, or have no default so a missing value is noticed. Validate the whole configuration when the application starts and refuse to start with an invalid one, rather than failing on the first request that uses it. Do not add configuration for things that never change; that is over-engineering ([GEN-10](working-principles.md#gen-10--fit-the-solution-to-the-problem-neither-over-engineered-nor-over-simplified)).

## CONF-02 — Keep secrets in a secret store, never in the repository

**Applies when:** handling passwords, keys, tokens, certificates or connection strings · **Enforcement:** tool + review · **Check:** secret scanning runs in the pipeline and before commit; no secret is in code, configuration files, tests or history.

Secrets come from a secret store or the deployment platform's secret mechanism at runtime, never from the repository, including example files, tests and documentation ([GEN-08](working-principles.md#gen-08--protect-secrets-and-sensitive-data)). Each application and environment has its own secrets with the least privilege it needs. Run secret scanning before commit and in the pipeline. A secret that reached the repository is compromised: rotate it, then remove it; deleting the commit is not enough.

## CONF-03 — Keep environment differences small and visible

**Applies when:** adding an environment-specific behavior · **Enforcement:** review · **Check:** environments differ only in configuration, not in code paths.

The same build runs in every environment; only configuration differs. Avoid code that checks the environment's name to behave differently. Development-only features, such as API documentation pages ([API-06](../backend/api-design.md#api-06--expose-api-documentation-only-in-development)), are switched by configuration that is off by default.

## DEP-01 — Add dependencies deliberately

**Applies when:** adding a package, library or external service · **Enforcement:** review · **Check:** the change states why the dependency is needed and that it passed the checks below.

Before adding a dependency, check that the need is real (the platform or an existing dependency does not already cover it), that it is actively maintained, that its license is allowed for the project, that its size and transitive dependencies are acceptable, and that it has no known serious vulnerabilities. Agents never add dependencies as a side effect of another task; adding one is part of the task's approved scope ([GEN-02](working-principles.md#gen-02--stay-within-the-authorized-scope)).

## DEP-02 — Lock versions and update in small, regular steps

**Applies when:** managing dependency versions · **Enforcement:** tool · **Check:** lock files are committed; updates arrive regularly as small changes that pass the pipeline.

Commit lock files so every build uses the same versions. Update dependencies regularly, in small steps, each as a separate [maintenance](../work/maintenance.md) change with its release notes read, rather than in rare large jumps. Automated update requests help, as long as each one passes the full pipeline before merge.

## DEP-03 — Scan dependencies for vulnerabilities and licenses

**Applies when:** building in the pipeline · **Enforcement:** tool · **Check:** the pipeline fails on known vulnerabilities above the agreed severity and on disallowed licenses.

Scan dependencies, including transitive ones and container images, on every build and on a schedule, because new vulnerabilities are found in old versions. Define the severity that fails the build and how quickly fixes must follow for each severity. Produce a software bill of materials for releases when customers or regulations require it. Remove dependencies that are no longer used.
