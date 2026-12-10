# Analysis

Knowledge task: examine a problem in an existing system: root cause, impact, performance or risk.

- **Typical request:** "Why did order sync fail last night, and what else is affected?"
- **Requirement:** The problem, its evidence (reports, logs, metrics) and a time box.
- **Read:** [WORK-05](README.md#work-05--knowledge-tasks-change-nothing-and-show-their-evidence), [WORK-06](README.md#work-06--time-box-open-ended-work), [GEN-04](../shared/working-principles.md#gen-04--missing-evidence-is-uncertainty-not-permission), [GEN-07](../shared/working-principles.md#gen-07--report-honestly).
- **May change:** nothing. Reproduction and measurement happen outside production data, or read-only.
- **Before starting:** the problem statement, the available evidence (logs, metrics, reports) and a time box.
- **Deliver:** what happened, the root cause with its evidence chain, impact and affected scope, contributing factors, and recommended fixes ordered by value and risk. Hypotheses that were ruled out are listed with the reason.
- **Done when:** the root cause is established with evidence, or the remaining hypotheses and the data needed to decide between them are stated.
- **Review focus:** does the evidence support the conclusion, is the impact complete, are fixes concrete enough to become tasks?
