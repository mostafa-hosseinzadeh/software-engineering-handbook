# User documentation

Documentation for the people who **use** the system: help pages, guides, frequently asked questions and user release notes. Documentation for the people who build and run it is in [documentation](documentation.md). When a developer asks to "update the user documentation", the `userDocumentation` settings ([settings](../settings.md#user-documentation)) say what that means for the project.

## UDOC-01 — Update user documentation with every user-visible change

**Applies when:** a change alters what users see or do · **Enforcement:** review · **Check:** the change updates the affected user documentation in every configured language, or states why none is affected.

A change that adds, removes or alters something users see (screens, fields, messages, workflows, limits, permissions) updates the user documentation in the same change, in every language in `userDocumentation.languages` (by default, `documentation.languages`). Outdated help is worse than none, because users trust it. When the documentation cannot be updated in the same change, mark the affected pages as outdated and create a task.

## UDOC-02 — Keep user documentation where and how the settings say

**Applies when:** writing or changing user documentation · **Enforcement:** review · **Check:** files are in the configured repository, path and formats.

`userDocumentation.repository` sets the repository: `backend` (default, so documentation changes in the same commit as the behavior it describes), `frontend`, or `documentation`. `userDocumentation.path` sets the folder (default `user-docs`), with one subfolder per language. `userDocumentation.formats` lists the formats used:

| Format | Use for |
| --- | --- |
| `markdown` (default), `asciidoc` | The source text of guides and help pages; reviewed as diffs |
| `html` | Pages served by the application or a documentation site, generated from the source text |
| `pdf` | Printable manuals and documents users download or receive, generated from the source text |
| `database` | Help content the application shows from its own tables, for example contextual help that administrators may adjust |

## UDOC-03 — Keep one source, and generate the rest

**Applies when:** user documentation exists in more than one format · **Enforcement:** tool + review · **Check:** generated formats are built by the pipeline from the source; nobody edits them by hand.

Text files are the source wherever possible. Generate HTML and PDF from them in the pipeline, versioned with the release, instead of editing generated files ([REV-02](code-review.md#rev-02--keep-mechanical-changes-separate-and-untouched-files-untouched)). When help lives in the database, version its baseline content in the backend repository as seed data or migrations ([DBC-07](../backend/database-changes.md#dbc-07--version-reference-data-and-keep-schema-checks-current)). If administrators can edit it in the application, decide which side is the source: either their edits are exported back into the repository, or the database is the source and the repository holds only the initial version; record the choice.

## UDOC-04 — Write for the user's task, in the user's words

**Applies when:** writing user documentation · **Enforcement:** review · **Check:** pages are organized by user task, use the interface's own labels, and contain no internal terms.

Organize documentation around what users want to do ("Refund part of an order"), not around screens or code structure. Use plain language and the exact labels the interface shows, never internal names, codes or technical details users do not need. Give step-by-step instructions with the expected result, and explain errors users may meet and what to do about them. Separate learning material, how-to guides, reference and explanation ([DOC-05](documentation.md#doc-05--write-for-the-readers-task)). Take screenshots from the current version with synthetic data, give them text alternatives, and keep documentation itself accessible.

## UDOC-05 — Serve documentation in the application when selected

**Applies when:** `userDocumentation.serveInApp` is `true` · **Enforcement:** review + test · **Check:** the application serves the documentation of its own version, and screens link to the relevant help.

When the application serves its own documentation (a help section or a help endpoint), package the generated documentation with the release so users always see help for the version they use, in their language, with a fallback to the primary language. Link screens to the help for that screen. Apply the same access rules as the application when documentation describes features not every user may see, and cache it like other static content. When `serveInApp` is `false`, publish the documentation separately with each release.

## UDOC-06 — Publish release notes for users

**Applies when:** releasing a change users will notice · **Enforcement:** review · **Check:** user release notes describe the change in users' terms and are reachable from the application or the documentation.

User release notes are separate from the technical changelog ([VER-05](../delivery/versioning.md#ver-05--publish-release-notes-for-every-release)). They describe what users will notice, why it helps them, and what they need to do differently, with links to the updated help. Call out removed or changed functions first and announce them before they happen when users depend on them.
