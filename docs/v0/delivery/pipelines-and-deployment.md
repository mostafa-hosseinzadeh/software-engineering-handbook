# Pipelines and deployment

How a commit becomes a running release: the pipeline that checks it, the environments it passes through, and how it reaches users and can be taken back. Each part chooses its deployment options in `delivery.<part>.deployment` ([settings](../settings.md#delivery)).

## CD-01 — Run every change through the same pipeline and gates

**Applies when:** setting up or changing the pipeline · **Enforcement:** tool · **Check:** every pull request and every main-line commit runs the required stages; merge is blocked when one fails.

Define the pipeline as code in the repository. Every change passes, in an order that fails fast: build; static checks (formatting, linting, type checks, secret scanning, [CONF-02](../shared/configuration-and-dependencies.md#conf-02--keep-secrets-in-a-secret-store-never-in-the-repository)); small tests; medium tests and migration tests ([TEST-13](../testing/core.md#test-13--run-each-size-at-the-right-moment-and-keep-the-suite-fast)); dependency and security scans ([DEP-03](../shared/configuration-and-dependencies.md#dep-03--scan-dependencies-for-vulnerabilities-and-licenses)); packaging. Gates are not skipped to ship faster; a gate that is often wrong is fixed. Keep the pipeline fast, and treat a slow or flaky pipeline as a defect.

## CD-02 — Build once, promote the same artifact

**Applies when:** deploying to any environment · **Enforcement:** tool · **Check:** the artifact deployed to production is byte-for-byte the one tested in earlier environments.

Build each version once, store the artifact (package, container image, static bundle) with its version, and promote that same artifact through the environments listed in `delivery.<part>.deployment.environments`. Only configuration differs between environments ([CONF-03](../shared/configuration-and-dependencies.md#conf-03--keep-environment-differences-small-and-visible)). Rebuilding for production means production runs something that was never tested.

## CD-03 — Deploy in the configured mode

**Applies when:** releasing to production · **Enforcement:** tool · **Check:** production deployments happen only through the pipeline, in the configured mode.

- `continuous-delivery` (default): every main-line commit is deployable and reaches the environment before production automatically; a person approves the production deployment.
- `continuous-deployment`: every main-line commit that passes all gates reaches production without a manual step. Requires strong automated tests, monitoring and fast rollback.

Nobody deploys to production by hand, from a laptop, or with an artifact the pipeline did not build.

## CD-04 — Roll out gradually, and know how to go back

**Applies when:** deploying a release · **Enforcement:** review + tool · **Check:** the rollout strategy is configured; every release has a tested way back.

`delivery.<part>.deployment.strategy` sets how a release replaces the previous one:

| Strategy | How | Fits |
| --- | --- | --- |
| `rolling` (backend default) | Instances are replaced a few at a time | Stateless services with compatible versions |
| `blue-green` | A full new environment is started, then traffic switches at once | Fast, complete switch and rollback |
| `canary` | A small share of traffic goes to the new version first, then more if it is healthy | High-traffic services where problems show in metrics |
| `recreate` | All old instances stop, then new ones start | Only when downtime is acceptable |
| `atomic` (frontend default) | New static files are uploaded beside the old ones, then the entry point switches at once | Web frontends served as static files |

Watch errors and key metrics during and after the rollout, and go back automatically or by a single action when they degrade. Code can roll back; data cannot. Because database changes follow expand and contract ([DBC-03](../backend/database-changes.md#dbc-03--keep-every-change-compatible-with-the-running-version-expand-then-contract)), the previous version still works after a rollback. When going back is impossible, fix forward with a planned release.

## CD-05 — Use feature flags to separate deployment from release, and remove them

**Applies when:** `delivery.<part>.deployment.featureFlags` is on, and work is deployed before it is ready for users · **Enforcement:** review · **Check:** every flag has an owner, a default and a removal date; flags past their date are removed.

Feature flags let unfinished or risky work be deployed but switched off, or turned on for some users first. Each flag has an owner, a safe default (off), and a removal task created with it. Remove flags once a feature is fully released; old flags turn into untested code paths. Test both states of every active flag. Do not use flags for permissions or configuration that is meant to stay.

## CD-06 — Define infrastructure and pipelines as code

**Applies when:** creating or changing environments, infrastructure or pipelines · **Enforcement:** review · **Check:** infrastructure and pipeline changes are code in a repository, reviewed and applied through a pipeline.

Describe servers, networks, databases, queues, permissions and pipelines as code, reviewed like any other change, and apply them through a pipeline. Manual changes to environments are made only in emergencies and turned into code immediately afterwards. Secrets used by pipelines come from the platform's secret store, with the least privilege each step needs.

## CD-07 — Backend: deploy without downtime

**Applies when:** deploying a backend part · **Enforcement:** review + tool · **Check:** deployments keep serving requests; migrations and code are ordered as planned.

- Order migrations and code deliberately: expand migrations before the new code, contract migrations after it ([DBC-06](../backend/database-changes.md#dbc-06--apply-migrations-through-the-pipeline-in-the-same-order-everywhere)).
- Instances expose readiness and liveness checks; traffic reaches an instance only when it is ready.
- Instances finish in-flight requests and jobs on shutdown ([JOB-04](../backend/background-jobs.md#job-04--bound-every-run-and-stop-cleanly)).
- Old and new versions must work side by side during the rollout, including the messages they exchange.

## CD-08 — Frontend: switch atomically and let clients update

**Applies when:** deploying a frontend part · **Enforcement:** review + tool · **Check:** static files have content-based names; the entry point is not cached; users get the new version without manual steps.

- Give static files content-based names and cache them for a long time; never cache the entry page, so a switch takes effect at once and a rollback is a switch back ([FE-23](../frontend/performance-and-security.md#fe-23--load-only-what-the-page-needs)).
- Keep the previous release's files available for a while, so users with an open page can still load them.
- Make service workers and offline caches pick up new versions and never keep a broken one alive.
- The frontend must work with every backend version that can be live at the same time; when an incompatible backend is detected, ask the user to reload.
- For mobile apps, which stay installed in old versions for months, the backend supports a documented range of app versions, and the app can require an update below a minimum version.

## CD-09 — Coordinate releases across repositories

**Applies when:** a change spans parts that are released separately · **Enforcement:** review · **Check:** the plan states the release order, and a record shows which versions work together.

When backend and frontend (or several services) are released separately, release the provider of a contract first, with additive changes, then its consumers, and remove old behavior only after every consumer has moved. Keep a record, in the documentation repository or the release notes, of which versions of each part work together, and link the parts' changes by requirement ID.
