# Requirements engineering

Unclear requirements cause more rework than any other problem, for people and agents alike: an agent given a vague request fills the gaps with guesses. These rules make every task start from a written, agreed and traceable requirement, in proportion to the task's size.

Terms used below:

- **Requirement file:** one Markdown file per requirement, with an ID such as `R-0042`, written from the [template](templates/requirement.md).
- **Item IDs:** inside a requirement file, functional requirements (`FR-1`), acceptance criteria (`AC-1`) and non-functional requirements (`NFR-1`) are numbered. Elsewhere they are cited with the file ID, for example `R-0042.AC-3`.
- **Owner:** the person who decides what the requirement means and accepts it, usually a product owner or business expert. Not the person or agent implementing it.

## REQ-01 — Start every task from a written requirement, in proportion to its size

**Applies when:** starting any task · **Enforcement:** review · **Check:** the task links to its requirement, or the task card says none is needed.

| Task | Minimum requirement |
| --- | --- |
| [Feature](../work/feature.md) | A requirement file from the template, agreed by the owner ([REQ-07](#req-07--validate-requirements-before-building)) |
| [Bug fix](../work/bug-fix.md) | A bug report: expected and actual behavior, steps to reproduce, and the requirement it breaks, if one exists |
| [Hotfix](../work/hotfix.md) | The incident and the expected behavior in one sentence; the full bug report follows in the follow-up task |
| [Refactoring](../work/refactoring.md), [maintenance](../work/maintenance.md) | The goal, the scope and why; behavior stays the same, so no functional requirement |
| [Modernization](../work/modernization.md) | The target state, the behavior to preserve and the migration steps; any new behavior gets its own requirement file |
| Knowledge tasks | The question, the scope and a time box |

A requirement that exists only in a chat, a meeting or a ticket comment does not count: write it down where the code can refer to it ([REQ-02](#req-02--keep-one-file-per-requirement-in-the-documentation-repository)). Tickets and chats link to the file.

## REQ-02 — Keep one file per requirement in the documentation repository

**Applies when:** creating or changing a requirement · **Enforcement:** review · **Check:** the file is under `requirements.path` with the next free ID and a status.

- Store requirement files in the documentation repository ([repositories](../settings.md#repositories)), in the folder set by `requirements.path` (default `requirements`, inside `documentation.path`), so requirements are versioned and reviewed like code.
- Name each file `<ID>-<short-title>.md`, for example `R-0042-partial-refunds.md`. IDs use the prefix in `requirements.idPrefix` (default `R`) and a four-digit number, are assigned in order and are never reused, even for withdrawn requirements.
- Keep a status in each file: `draft`, `agreed`, `implemented`, `superseded` (with the ID that replaces it) or `withdrawn`. Keep an index of all requirements with their status in the folder's README.
- Small bug reports may stay in the issue tracker, if the fix's commit and regression test reference the issue.

## REQ-03 — Elicit from sources, and ask instead of guessing

**Applies when:** gathering a requirement · **Enforcement:** review · **Check:** every statement has a source, and unknowns are listed as open questions.

Gather requirements from the people who have the problem, from observing how work is done today, from existing behavior and data (in brownfield systems, through [business documentation](../work/business-documentation.md)), and from regulations, contracts and policies. Record the source of each important statement.

State the problem before any solution: who has it, what they are trying to do, and what it costs them today. A request that arrives as a solution ("add a button that…") is traced back to its problem before it is accepted.

Never invent a business rule to fill a gap. Agents in particular list what is unknown as **open questions** and what they presume as **assumptions**, both visible in the requirement file, and ask the owner instead of deciding.

## REQ-04 — Analyze for conflicts, gaps and impact

**Applies when:** a draft requirement is complete enough to review · **Enforcement:** review · **Check:** the file lists affected requirements, conflicts and feasibility concerns.

- Compare the draft with existing requirements and with the current behavior: what it changes, contradicts or makes obsolete. Name the affected requirement IDs.
- Look for gaps: error cases, empty states, permissions, limits, time zones, concurrency, data migration, existing data, and what happens to work in progress when the change is released.
- Check feasibility and cost with the people who will build it before the requirement is agreed, and record any constraint that results.
- Split requirements that are too large to deliver in one release into smaller ones that each deliver value.

## REQ-05 — Write requirements that are clear, atomic and testable

**Applies when:** writing or reviewing a requirement · **Enforcement:** review · **Check:** the requirement passes the [review checklist](#requirement-review-checklist).

- **Clear:** one meaning for every reader. Use the project's glossary terms; define new ones.
- **Atomic:** one functional requirement states one capability. Split statements joined by "and" or "or" when the parts could be delivered or tested separately.
- **Testable:** every functional requirement has acceptance criteria written as concrete examples, for example *given* an order with two lines and one refunded, *when* the user views the total, *then* the total excludes the refunded line. Include error and boundary examples.
- **Measurable:** replace vague words such as "fast", "user-friendly", "secure", "flexible" and "as needed" with numbers or verifiable conditions.
- **Solution-free:** describe what is needed and why, not how to build it, unless the "how" is a real constraint, in which case it is listed under constraints with its reason.
- Use "must" for obligations and "may" for options. Do not use "should", which leaves the obligation unclear.

## REQ-06 — State non-functional requirements with measurable targets

**Applies when:** a requirement has quality expectations, or could affect them · **Enforcement:** review · **Check:** each relevant quality from the catalog is either stated with a target or explicitly marked "no change".

Walk through the [non-functional requirements catalog](non-functional-requirements.md) for every feature: performance, scalability, availability, security, privacy, accessibility, usability, compatibility, observability, maintainability, and legal or compliance needs. For each quality that matters, state a target and how it will be measured. Record "no change from current behavior" explicitly rather than leaving the quality out.

## REQ-07 — Validate requirements before building

**Applies when:** moving a requirement from `draft` to `agreed` · **Enforcement:** review · **Check:** the owner agreed, the checklist passed, and no open question blocks the work.

A requirement is ready to build when the owner has agreed to it, the people who will build and test it have reviewed it, every open question is answered or turned into an accepted assumption, and the [review checklist](#requirement-review-checklist) passes. Prototypes help here for user-facing changes ([UX-01](../frontend/ui-prototyping.md#ux-01--prototype-new-or-significantly-changed-interfaces-before-building-them)). Record the agreement in the file's revision history (who and when).

## REQ-08 — Change requirements through revisions, never silently

**Applies when:** an agreed requirement needs to change · **Enforcement:** review · **Check:** the revision history records each change with a reason and the owner's agreement.

- An agreed requirement changes only through a new revision: the change, the reason, who agreed, and the date. Large changes become a new requirement that supersedes the old one.
- When implementation reveals that the requirement is wrong or incomplete, stop and raise it with the owner. Do not build different behavior and update the requirement afterwards, and do not build the requirement as written when it is known to be wrong.
- Changes during implementation that affect scope, cost or schedule are made visible to the owner before they are accepted.

## REQ-09 — Trace requirements to plans, code, tests and releases

**Applies when:** planning, committing, testing or releasing work for a requirement · **Enforcement:** review + tool · **Check:** every acceptance criterion maps to at least one test, and the release notes list the requirement IDs delivered.

- Plans and pull requests name the requirement IDs they implement.
- Commit messages reference the requirement in a trailer, for example `Refs: R-0042`.
- Tests that verify an acceptance criterion carry its ID as a tag, or in a short comment where the test framework has no tags, for example `R-0042.AC-3`. Before a requirement is marked `implemented`, every acceptance criterion has at least one passing test or a documented manual check.
- Release notes list the requirement IDs delivered, and the requirement's status changes to `implemented` in the same release.

With these links, anyone can answer "why does this code exist?" and "is this requirement built and tested?" from the repository alone.

## Requirement review checklist

Use this when reviewing a requirement ([REQ-07](#req-07--validate-requirements-before-building)):

1. The problem, who has it and why it matters are stated, separately from any solution.
2. Every functional requirement is atomic and has acceptance criteria with concrete examples, including error and boundary cases.
3. No vague words remain; every quality expectation has a measurable target ([REQ-06](#req-06--state-non-functional-requirements-with-measurable-targets)).
4. Out-of-scope items are listed, so reviewers can tell what was left out on purpose.
5. Conflicts with existing requirements and behavior are named and resolved ([REQ-04](#req-04--analyze-for-conflicts-gaps-and-impact)).
6. Open questions are answered or turned into accepted assumptions.
7. Terms match the project glossary.
8. Builders and testers have confirmed that it is feasible and testable.
9. The owner has agreed, and the agreement is recorded.
