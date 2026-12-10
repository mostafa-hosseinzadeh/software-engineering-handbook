# Team practices

How people (and the agents working with them) communicate, share knowledge, decide and use AI tools. These practices decide how much of the rest of the handbook actually happens.

## TEAM-01 — Write issues that someone else can act on

**Applies when:** opening an issue, bug report or task · **Enforcement:** review · **Check:** the issue states its type, context, expected outcome and how to verify it; bug reports have reproduction steps.

Write each issue so that someone without your context, human or agent, can act on it: a title that says what, the task type ([WORK-01](../work/README.md#work-01--name-the-task-type-before-starting)), the context and why it matters, the expected outcome or acceptance criteria, and links to the requirement, logs or screenshots. Bug reports add expected and actual behavior, steps to reproduce, the version and environment. One issue per problem.

## TEAM-02 — Report status in the same shape every time

**Applies when:** giving a status update on work · **Enforcement:** review · **Check:** the update says what is done, what is next, what is blocked, and what risks or decisions are pending.

Use one short shape for every status update, in meetings, chats and agent handoffs: **done** (with evidence), **next**, **blocked** (on what, and who can unblock it), and **risks and decisions needed**. Say early when something slips ([PLAN-06](planning-and-estimation.md#plan-06--re-plan-when-facts-change)), and never report work as done that is not ([GEN-07](../shared/working-principles.md#gen-07--report-honestly)).

## TEAM-03 — Share knowledge so no area depends on one person

**Applies when:** an area of the system is understood by only one person · **Enforcement:** review · **Check:** every important area has documentation and at least two people who can work on it.

Spread knowledge through reviews by different people, pairing on unfamiliar areas, short walkthroughs of significant changes, and documentation written as part of the work ([DOC-02](../shared/documentation.md#doc-02--synchronize-documentation-with-significant-changes)). Keep an onboarding guide in the documentation repository that gets a new team member, or a new agent session, from nothing to a first merged change: how to build and run the system, the project settings, the architecture document, and where things live. Update it whenever a newcomer finds a gap.

## TEAM-04 — Make clear who decides, and escalate with options

**Applies when:** a decision is needed, or people disagree · **Enforcement:** review · **Check:** each decision has a named decider; escalations present options and a recommendation; decisions are recorded.

For each kind of decision, know who decides: the requirement owner for what is built, the team or its lead for how, the architecture owners for decisions that are expensive to reverse. Discuss with evidence and a time limit; when people still disagree, escalate to the decider with the options, their trade-offs and a recommendation, not with a complaint. Record the decision where it belongs (requirement, plan or decision record), and once it is made, follow it, even if you disagreed.

## TEAM-05 — Use AI tools responsibly

**Applies when:** using AI assistants or agents for any work · **Enforcement:** review · **Check:** only approved tools receive project data; AI output is reviewed and owned by a person; the project's policy on disclosure is followed.

- **Data:** share code, documents and data only with AI tools the organization has approved for that kind of data. Never give secrets, credentials or real personal data to an AI tool that is not approved for them ([GEN-08](../shared/working-principles.md#gen-08--protect-secrets-and-sensitive-data)).
- **Accountability:** the person who submits or approves AI-generated work is accountable for it as if they had written it. They must understand it ([REF-05](../shared/refactoring-and-modernization.md#ref-05--do-not-merge-changes-you-cannot-explain)) and verify it ([FLOW-05](../shared/change-workflow.md#flow-05--verify-before-saying-done)).
- **Review:** AI-generated changes are reviewed like any other change; an AI review never replaces a human approval ([REV-06](../shared/code-review.md#rev-06--never-approve-your-own-change)).
- **Licenses and facts:** check that generated code does not copy material with incompatible licenses, and that claims, references and numbers produced by AI are verified before they are relied on.
- **Disclosure:** follow the project's policy on marking AI-assisted work, for example in commit trailers or pull request descriptions.
