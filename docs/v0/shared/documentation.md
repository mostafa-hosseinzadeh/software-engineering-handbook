# Documentation

Documentation is a maintained software deliverable, reviewed and updated throughout the lifecycle.

## DOC-01 — Keep documentation where the project settings say

**Applies when:** writing project documentation · **Enforcement:** review · **Check:** documentation is at the configured location.

The `repositories.documentation` setting names the repository that holds project documentation, and `documentation.path` the folder inside it (default `docs`); see [repositories](../settings.md#repositories). Requirements, plans and decision records are documentation and live there too.

**Documentation shares a code repository (default, preferred).** Code and its documentation change in the same commit or pull request, so reviewers see both together.

**Separate documentation repository.** Conventionally named after the main repository with a `docs` suffix, for example `inventory` → `inventorydocs`. Do not add project documentation to the code repositories. Before writing, check the repository and its Git root. If it does not exist, create and initialize it locally as part of the documentation task, without creating or pushing to a remote unless asked. Never fall back to writing into a code repository.

In all layouts:

- Reuse the existing documentation and its organization. Report a conflicting path instead of overwriting it.
- Executable artifacts stay with the code: database migrations and schema test scripts ([TEST-27](../testing/database.md#test-27--maintain-a-complete-read-only-schema-test-script)) always live in the backend repository.
- Moving documentation between repositories is a separate, explicitly requested migration.
- Shared standards, such as this handbook, stay in their own repository.

## DOC-02 — Synchronize documentation with significant changes

**Applies when:** a change affects APIs, workflows, configuration or data · **Enforcement:** review · **Check:** affected documents are updated or a reason is recorded.

Review and update the affected documentation in the same delivery as each significant change:

| Change | Documentation to review |
| --- | --- |
| Route, method, request/response, validation, authentication or errors | Endpoint reference, examples, integrations, troubleshooting |
| Business workflow, eligibility, calculation, state transition or retry behavior | Use cases, business rules, lifecycle and sequence diagrams, test scenarios, recovery procedures |
| Configuration key, default, precedence, environment or feature flag | Configuration inventory, setup, deployment and operations guides |
| Table, column, relationship, constraint, index, migration or transaction behavior | Data model, diagrams, SQL examples, migration and recovery guides |

Keep synchronization scoped to the change and update every language listed in `documentation.languages` ([DOC-06](#doc-06--documentation-languages)). If no update is needed, record which documents were reviewed and why. If the documentation or the evidence is unavailable, record the gap and leave the work item open. When documentation shares the code repository, include it in the same change. When it is separate, the handoff names both repositories and their revisions; they are separate commits.

## DOC-03 — Run a comprehensive review as a resumable task

**Applies when:** running a full documentation review · **Enforcement:** review · **Check:** a progress record and a coverage report exist.

A full documentation review is a separate task per project, bound to one source repository and its documentation location. Keep a durable progress record in the documentation folder (an existing one, or `reference/documentation-review-progress.md`) containing:

- project, source checkout, branch and reviewed commit, plus relevant uncommitted changes;
- documentation location, branch and starting revision (when separate from the source);
- scope, language and applicable instructions;
- discovery inventory, gaps, completed and remaining sections;
- source references for important claims and the revision last checked;
- verification performed, results, unavailable dependencies and open questions;
- the next concrete action.

Update the record after each coherent section. On resumption, compare the recorded revision with the current checkout and recheck affected sections. Do not call a partial review complete.

Cover the areas the project actually has: architecture, use cases, business rules and lifecycles, data model, APIs, integrations, background jobs, configuration, observability, troubleshooting, development, tests, deployment and security. Mark an area not applicable with a reason rather than creating empty sections. Finish with a coverage report (an existing one, or `reference/documentation-coverage.md`): coverage matrix, changes, findings, verification results, limitations and follow-up work.

## DOC-04 — Document what is true and how you know it

**Applies when:** writing any documentation · **Enforcement:** review · **Check:** claims point to their evidence; guesses are labeled.

- Describe behavior from current source and verified configuration or schema, not from memory or plans.
- Distinguish current behavior, approved decisions, configuration-dependent behavior, proposals and unverified information. Record the source, version or decision date for important claims.
- An API existing does not prove a UI exposes it; a code default does not prove the deployed value.
- Never invent contracts, decisions, translations or test coverage. Report deviations from team rules as findings; a documentation task does not authorize fixing application behavior.
- Documentation-only work keeps the source checkout read-only and never runs destructive commands or exposes secrets.
- Verify descriptions, examples, diagrams, links and the documentation index.

## DOC-05 — Write for the reader's task

**Applies when:** writing any documentation · **Enforcement:** review · **Check:** structure matches the reader and the content type.

Lead with the main behavior or result, then the actor or trigger, checks, conditions, timing, outcome and exceptions. Use numbered steps for ordered actions, bullets for parallel items, tables for definitions and comparisons, and decision tables for conditions and outcomes. Give empty table cells an explicit meaning such as "not applicable" or "not yet decided". Keep reference numbers for rules, scenarios and acceptance criteria stable across versions.

Examples state the activity, quantity, unit, time and outcome, agree with the actual rule and are labeled as illustrative. Include boundary times, incomplete cases and repeated requests where relevant. Use Mermaid for diagrams, keep its source next to any exported image, and check labels and arrows against the prose.

Adapt depth to the audience: product readers need rules and acceptance criteria; operators need access, settings, steps and checks; support needs case data, tools and escalation; engineers need contracts, retry behavior and recovery. Maintain a glossary of domain terms and use them consistently.

## DOC-06 — Documentation languages

**Applies when:** documentation has more than one language, or any language · **Enforcement:** review · **Check:** every configured language is updated.

Write documentation in the languages listed in `documentation.languages` (default `["en"]`). The first language is the primary one: write and review new content there first. Every other listed language is a maintained translation, updated in the same change as the primary text; if a translation cannot be updated, mark the affected section as outdated and record the gap instead of leaving it silently stale.

Keep translations structurally aligned: the same headings, rule and scenario numbers, tables and examples, so a reader can move between languages. Preserve technical identifiers, code and product meaning in every language. For Persian (`fa`), also apply [Persian documentation](persian-documentation.md).

## DOC-07 — Draw architecture with C4 and design with UML, as text

**Applies when:** documenting architecture or software design · **Enforcement:** review · **Check:** each diagram is text in the configured notation, follows C4 or UML, and matches the code.

**Architecture uses the [C4 model](https://c4model.com/).** Draw only the levels that add information:

| Level | When |
| --- | --- |
| System context | Always, one per system: the system, its users and the systems it talks to |
| Container | When the system has more than one deployable unit or data store |
| Component | Only for containers whose inside is hard to understand from the code layout |
| Code | Skip; the code is the source of truth |

Add dynamic views (a numbered flow across containers) and deployment views when they answer a real question.

**Design uses UML,** limited to the diagram types that say what code does not show at a glance: sequence diagrams for interactions across components or services, state diagrams for entity lifecycles, activity diagrams for business processes with branches, and class diagrams for the main domain concepts and their relationships, not every class. Database structure uses entity-relationship diagrams.

**Write diagrams as text,** in the notation set by `documentation.diagrams.architecture` and `documentation.diagrams.design` ([settings](../settings.md#diagrams); default `mermaid`), inside the Markdown document or in a file next to it. Text diagrams are versioned, reviewed as diffs and readable by agents. Exported images may be published, but the text source is committed and is the one that is edited.

Every diagram:

- has a title stating its scope and level, for example "Container view — ordering system";
- has one purpose and stays small (about 20 elements); split it rather than shrinking the text;
- names the technology on containers and the protocol on relationships at C4 container level;
- explains any notation that is not standard C4 or UML in a legend;
- is updated in the same change as the architecture or design it shows ([DOC-02](#doc-02--synchronize-documentation-with-significant-changes)). A diagram that disagrees with the code is a defect.

Mermaid's C4 syntax is marked experimental and may change between releases: pin the Mermaid version used to render it, or draw C4 views with Mermaid flowcharts that follow the C4 conventions (element type and technology in each box).
