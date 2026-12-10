# Versioning and release notes

How releases are numbered, what counts as a breaking change, and how changes are described. Each part chooses its scheme in `delivery.<part>.versioning` ([settings](../settings.md#delivery)).

## VER-01 — Choose a version scheme per part

**Applies when:** setting up a repository or part · **Enforcement:** review · **Check:** `delivery.<part>.versioning.scheme` is set and every release follows it.

| Scheme | Format | Fits |
| --- | --- | --- |
| `semver` (default) | `MAJOR.MINOR.PATCH`: major for breaking changes, minor for compatible features, patch for compatible fixes | Anything others depend on: APIs, libraries, shared component packages, installed software |
| `calver` | Date-based, for example `2026.12.1` | Products released on a schedule, where the date tells users more than compatibility does |
| `build-number` | An increasing number or the commit identifier, for example `1487` or `1487-3f2a9c1` | Continuously deployed services and web frontends that nobody depends on by version |

Public APIs carry their major version separately, in their route prefix ([API-03](../backend/api-design.md#api-03--use-a-project-and-version-prefix-for-routes)), whatever the deployment's scheme.

## VER-02 — Know what a breaking change is for each kind of artifact

**Applies when:** a change alters something others depend on · **Enforcement:** review · **Check:** the change description says whether it breaks compatibility; breaking changes follow the version scheme and the migration rules.

| Artifact | Breaking when |
| --- | --- |
| API | A field, operation or accepted value is removed or renamed; a field becomes required; meaning or error codes change ([MSVC-04](../architecture/microservices.md#msvc-04--keep-contracts-backward-compatible-and-tested)) |
| Event | Same as an API, for consumers of the event ([EVT-05](../architecture/event-driven.md#evt-05--evolve-event-schemas-compatibly)) |
| Database | The running or previous application version can no longer work with the schema ([DBC-03](../backend/database-changes.md#dbc-03--keep-every-change-compatible-with-the-running-version-expand-then-contract)) |
| Library or component package | A public type, function, property or default behavior changes incompatibly |
| User interface | A workflow users rely on changes without notice: moved or removed functions, changed meaning; announce it in user release notes |
| Configuration | A setting is renamed or removed, or its default changes meaning |

Avoid breaking changes where an additive change is possible; when one is needed, version it and give consumers time and instructions to move.

## VER-03 — Have one source for the version, and tag every release

**Applies when:** releasing · **Enforcement:** tool · **Check:** the version comes from `delivery.<part>.versioning.source`; every release has a tag; the deployed artifact reports its version.

Take the version from one place: Git tags (`git-tag`, default) or a version file (`file`), never both. Tag every release in Git. Build the version into the artifact, so a running service reports it (in a health or information endpoint and in logs, [LOG-01](../backend/logging.md#log-01--write-structured-logs-with-consistent-fields)) and a frontend shows it, for example in an "about" section, so problem reports can name the exact version.

## VER-04 — Write commit messages in the configured convention

**Applies when:** writing a commit message or squash-merge title · **Enforcement:** tool · **Check:** messages follow `delivery.<part>.versioning.commitConvention`.

- `conventional` (default): `<type>(<optional scope>): <summary>`, for example `fix(orders): exclude refunded lines from totals`, with `!` or a `BREAKING CHANGE:` footer for breaking changes. Types match branch types ([BR-03](branching.md#br-03--name-branches-by-type-and-requirement)). Tools can derive the next version and the changelog from these messages.
- `free`: a short imperative summary line and, where useful, a body explaining why.

In both, reference the requirement in a trailer (`Refs: R-0042`, [REQ-09](../lifecycle/requirements.md#req-09--trace-requirements-to-plans-code-tests-and-releases)) and keep private information out ([FLOW-02](../shared/change-workflow.md#flow-02--commit-hygiene)).

## VER-05 — Publish release notes for every release

**Applies when:** releasing · **Enforcement:** review · **Check:** the changelog has an entry for the release, listing changes by kind, breaking changes first, and the requirement IDs delivered.

Keep a changelog in the repository, with an "Unreleased" section that each change updates and that becomes the release's section when it is released. `delivery.<part>.versioning.changelog` chooses whether it is written by hand (`manual`, default) or generated from commit messages (`generated`, which needs the `conventional` convention). Group entries by kind (breaking changes, added, changed, fixed, removed, security), and list the requirement IDs delivered. Release notes for users are separate and written for them ([user documentation](../../ROADMAP.md#19-user-documentation-is-part-of-the-product)).
