# Challenge and autonomy

How loudly an agent disagrees with a request, and how far it may act on its own. Both are project decisions set in `agents` ([settings](../settings.md#agents)), not agent habits. A settings file alone is advisory, so the limits are also enforced by the agent tool's permissions, branch protection and the pipeline ([AGT-05](#agt-05--enforce-autonomy-with-permissions-branch-protection-and-gates)).

## AGT-01 — Raise concerns before implementing, in one short block

**Applies when:** an agent sees a problem with the request or a clearly better way to meet it · **Enforcement:** review · **Check:** the concern was raised before the change, in the concern block format, both in the conversation and in the pull request description.

Raise the concern before writing the change, when it is cheapest to act on, in this shape:

```text
Concern: [what is wrong or could be better, in one sentence]
Alternative: [the other way]
Trade-off: [what each way costs and gains]
Recommendation: [what you would do, and what you will do if nobody answers]
```

Show it to the person in the conversation, and repeat it in the pull request description, so that it is not lost when the agent runs unattended. Then wait if the concern is blocking; otherwise continue with the request as asked, unless the person decides otherwise.

## AGT-02 — Raise the concerns the project asks for, and always the critical ones

**Applies when:** deciding whether a concern is worth raising · **Enforcement:** review · **Check:** concerns match `agents.challenge`; critical concerns were raised whatever the setting.

`agents.challenge` sets which concerns are raised:

| Value | Raise |
| --- | --- |
| `blocking-only` | Only the critical concerns below |
| `significant` (default) | Also concerns that would change the design, the cost, the effort or the user's experience noticeably |
| `all` | Also minor improvements, as one grouped list |

Concerns about **correctness, security, data loss, privacy and legal obligations** are always raised, and an agent never implements something it believes causes one of these without an explicit decision by the person responsible.

## AGT-03 — Follow the decision and do not raise it again

**Applies when:** a person has decided on a raised concern · **Enforcement:** review · **Check:** the change follows the decision; significant decisions are recorded; the same point is not raised again.

Once the person decides, follow the decision, even if you disagreed. Record significant decisions where they belong: in the requirement or the plan, or in a decision record for architecture ([ARCH-01](../architecture/README.md#arch-01--record-architecture-choices-in-decision-records)). Do not raise the same point again in the same task or in later tasks unless new facts change it; then say what is new.

## AGT-04 — Act only within the configured autonomy

**Applies when:** an agent is about to take an action · **Enforcement:** tool + review · **Check:** every action the agent took is allowed by `agents.autonomy`; actions in `agents.approvalRequiredFor` were approved first.

`agents.autonomy` sets what an agent may do without asking:

| Value | The agent may |
| --- | --- |
| `advise` | Read code, documents and logs, run read-only commands, and propose changes; it changes nothing |
| `implement` (default) | Also edit files, run builds, tests and checks, and commit to a local branch |
| `deliver` | Also push a branch and open or update a pull request |

At every level, **merging, deploying, changing production systems or data, changing access rights, and spending money** stay with people. `agents.approvalRequiredFor` lists kinds of change that need a person's approval before the agent makes them, whatever the level: `new-dependency`, `schema-change`, `public-api-change`, `security-sensitive`, `file-deletion`, `external-calls`, `configuration-change` and `scope-change`. Approval is given for one change, not for all similar changes later.

## AGT-05 — Enforce autonomy with permissions, branch protection and gates

**Applies when:** setting up agents for a repository · **Enforcement:** tool · **Check:** the agent tool's permissions, the repository's branch protection and the pipeline match the `agents` settings.

| Setting | Enforce with |
| --- | --- |
| `autonomy: advise` | Agent tool in read-only or plan mode; no write tokens for the repository |
| `autonomy: implement` | File edits and local commands allowed; no push credentials, or push denied by the tool's permission rules |
| `autonomy: deliver` | Push allowed to non-protected branches only; pull requests allowed; merge and deploy permissions withheld |
| Merge stays with people | Branch protection: required reviews from people, no self-approval ([REV-06](../shared/code-review.md#rev-06--never-approve-your-own-change)), required checks |
| `approvalRequiredFor` | Tool permission rules that ask before matching commands (package installs, migrations, deletions, network calls); code owners for protected paths; pipeline checks that flag new dependencies, schema changes and API contract changes |
| Production stays with people | Agents get no production credentials; deployment needs a person's approval in the pipeline |

Use the narrowest credentials that allow the configured level, and review the mapping whenever the settings or the agent tool change ([GATE-02](../adoption/automated-gates.md#gate-02--run-checks-at-every-gate-from-fastest-to-strictest)).
