# Planning and estimation

Turning agreed requirements into work that can be scheduled, delivered in small pieces and finished. [GEN-11](../shared/working-principles.md#gen-11--plan-large-tasks-and-implement-them-gradually) covers the plan of one large task; this page covers planning and estimating work in general.

## PLAN-01 — Break work into small, valuable slices

**Applies when:** planning a requirement or a feature · **Enforcement:** review · **Check:** each work item can be delivered and verified on its own within a few days, and delivers something testable.

Split work into vertical slices: each one goes through every layer it needs (interface, logic, data) and delivers something a user or tester can see and verify, rather than horizontal pieces ("build all the tables first") that deliver nothing until the end. Each slice maps to acceptance criteria of its requirement ([REQ-05](requirements.md#req-05--write-requirements-that-are-clear-atomic-and-testable)). A slice too large to finish within a few days is split again.

## PLAN-02 — Estimate with ranges, in the project's unit

**Applies when:** estimating work · **Enforcement:** review · **Check:** estimates use `planning.estimationUnit` and show their uncertainty.

Estimate in the unit set by `planning.estimationUnit` ([settings](../settings.md#estimation-unit)): `t-shirt` sizes (default; S, M, L, XL), `story-points`, `ideal-days`, or `none` for teams that only count slices. Estimate together with the people who will do the work, compare with similar finished work, and show uncertainty as a range or a confidence level rather than a single precise number. Items too uncertain to estimate get a time-boxed [research](../work/research.md) or [prototype](../work/prototype.md) task first. Do not pad estimates silently; state risks openly instead.

## PLAN-03 — Make dependencies and risks visible

**Applies when:** planning work that depends on others or carries risk · **Enforcement:** review · **Check:** the plan lists dependencies with owners and dates, and risks with likelihood, impact and response.

List what the work depends on (other teams, external providers, decisions, environments) with an owner and a needed-by date, and plan the order of work around them. List the main risks with their likelihood, impact and response (avoid, reduce, accept, prepare a fallback), and do the riskiest parts early, when there is still time to change course.

## PLAN-04 — Start only what is ready

**Applies when:** starting work on an item · **Enforcement:** review · **Check:** the item meets the definition of ready.

An item is ready when its requirement is agreed ([REQ-07](requirements.md#req-07--validate-requirements-before-building)), its acceptance criteria are known, its dependencies are available or planned, it is small enough ([PLAN-01](#plan-01--break-work-into-small-valuable-slices)), it is estimated, and, where required, a design review or prototype is done. Starting unready work causes the rework and guessing these rules are meant to prevent, for agents even more than for people.

## PLAN-05 — Finish by the definition of done

**Applies when:** declaring an item finished · **Enforcement:** review · **Check:** every point of the definition of done is met, or the gap is recorded and accepted.

An item is done when: every acceptance criterion is met and tested ([REQ-09](requirements.md#req-09--trace-requirements-to-plans-code-tests-and-releases)); the change is reviewed and merged ([REV-06](../shared/code-review.md#rev-06--never-approve-your-own-change)); the pipeline is green ([CD-01](../delivery/pipelines-and-deployment.md#cd-01--run-every-change-through-the-same-pipeline-and-gates)); documentation, user documentation and the changelog are updated ([DOC-02](../shared/documentation.md#doc-02--synchronize-documentation-with-significant-changes)); monitoring covers new behavior where needed ([OBS-02](../operations/monitoring-and-observability.md#obs-02--measure-the-golden-signals-and-the-business)); and the owner has accepted it ([QA-02](quality-assurance.md#qa-02--accept-against-the-acceptance-criteria-and-record-sign-off)). "Done except for tests" is not done.

## PLAN-06 — Re-plan when facts change

**Applies when:** work turns out larger, riskier or different than planned · **Enforcement:** review · **Check:** the plan and estimate are updated, and affected people are told, as soon as the change is known.

When an item grows, a risk occurs or an assumption fails, update the plan and the estimate and tell the people who depend on it right away, with options (reduce scope, move the date, add help). Bad news early is cheap; bad news at the deadline is expensive. Record actual effort next to the estimate, to improve the next estimate.
