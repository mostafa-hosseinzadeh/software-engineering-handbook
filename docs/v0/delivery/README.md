# Delivery

How changes are branched, versioned, built, deployed and released. Backend and frontend are delivered differently, so each part has its own options under `delivery.backend` and `delivery.frontend` in the [settings](../settings.md#delivery).

| Page | Rules | Covers |
| --- | --- | --- |
| [Branching](branching.md) | BR-01 to BR-06 | Branching strategy per part, short-lived branches, naming, protected main line, merge method, how agents use branches |
| [Versioning and release notes](versioning.md) | VER-01 to VER-05 | Version scheme per part, breaking changes, one version source and tags, commit conventions, changelogs |
| [Pipelines and deployment](pipelines-and-deployment.md) | CD-01 to CD-09 | Pipeline gates, build once and promote, deployment modes, rollout and rollback, feature flags, infrastructure as code, backend and frontend specifics, coordinating releases |

| | Backend | Frontend |
| --- | --- | --- |
| What is released | A service or application, often with database migrations and a public API | Static files or an application bundle; for mobile apps, a store release |
| Compatibility | Database changes in expand-then-contract steps; APIs never break consumers | Must work with every backend version live at the same time; mobile apps stay installed in old versions |
| Rollback | Code rolls back; data does not, so migrations must allow it | Switch back to the previous build; caches must not keep a broken version alive |
| Typical versioning | Semantic versions for APIs and libraries; build numbers for continuously deployed services | Build numbers or calendar versions shown in the interface; semantic versions for shared component packages |
