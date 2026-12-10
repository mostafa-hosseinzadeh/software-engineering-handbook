# Design reviews and privacy by design

Reviewing a design before it is built, while changes are cheap. The architecture rules say how designs are recorded ([ARCH-01](../architecture/README.md#arch-01--record-architecture-choices-in-decision-records), [ARCH-04](../architecture/README.md#arch-04--document-the-architecture-from-the-template-with-c4-views)); this page says when and how they are reviewed.

## DES-01 — Review designs for changes that are expensive to undo

**Applies when:** any trigger below applies · **Enforcement:** review · **Check:** the design was reviewed before implementation started, and the outcome is recorded.

A design review is required before building when a change:

- adds a service, module, data store or external integration;
- adds or changes a public API, event or contract used by others;
- changes the database schema of large or critical tables, or migrates data;
- handles sensitive data, money, authentication or authorization;
- changes the structural style or a pattern ([ARCH-05](../architecture/README.md#arch-05--change-the-architecture-deliberately-and-gradually));
- affects several teams, or is expected to take more than a few weeks.

Smaller changes are reviewed through their plan ([FLOW-04](../shared/change-workflow.md#flow-04--move-from-requirement-to-plan-to-change-to-review)).

## DES-02 — Review the design against a fixed set of questions

**Applies when:** holding a design review · **Enforcement:** review · **Check:** the review record answers each question or marks it not applicable.

1. **Requirements:** does the design meet the requirement, including its non-functional requirements ([REQ-06](requirements.md#req-06--state-non-functional-requirements-with-measurable-targets))?
2. **Alternatives:** were simpler options considered, and why were they rejected ([ARCH-02](../architecture/README.md#arch-02--choose-the-simplest-structure-that-meets-the-requirements))?
3. **Fit:** does it follow the architecture's style and dependency rules?
4. **Security:** what threats were considered, and how are they mitigated ([SEC-07](../shared/security.md#sec-07--threat-model-significant-changes))?
5. **Privacy:** does it follow [DES-03](#des-03--build-privacy-in-from-the-start)?
6. **Data:** who owns which data, how it is migrated, and how it stays consistent?
7. **Operations:** how is it monitored and alerted on ([OBS-02](../operations/monitoring-and-observability.md#obs-02--measure-the-golden-signals-and-the-business)), deployed and rolled back ([CD-04](../delivery/pipelines-and-deployment.md#cd-04--roll-out-gradually-and-know-how-to-go-back))?
8. **Cost and effort:** what will it cost to build and to run?
9. **Risks and open questions:** what could go wrong, and what is still unknown?

Include the people who will build, test and run it, and someone not involved in the design. Decisions that are expensive to reverse are recorded in decision records ([ARCH-01](../architecture/README.md#arch-01--record-architecture-choices-in-decision-records)).

## DES-03 — Build privacy in from the start

**Applies when:** a design collects, stores, processes or shares personal data · **Enforcement:** review · **Check:** the design lists each kind of personal data with its purpose, legal basis, retention, access and deletion.

- **Minimize:** collect only the personal data the purpose needs; prefer aggregated or pseudonymized data where it is enough.
- **Purpose and basis:** state why each kind of data is collected and on what basis (contract, consent, legal duty), and do not reuse it for other purposes without a new basis.
- **Retention and deletion:** define how long each kind is kept and how it is deleted, including from backups, logs, caches and event stores ([ES-06](../architecture/event-sourcing.md#es-06--plan-for-personal-data-and-erasure-before-the-first-event)).
- **Access:** limit who and what can read it, and record access to sensitive data ([LOG-07](../backend/logging.md#log-07--keep-audit-logs-separate-from-diagnostic-logs)).
- **Rights:** make it possible to export, correct and delete a person's data when the applicable law gives them that right.
- **Sharing:** list every third party that receives personal data, including analytics and monitoring tools.

Involve the person responsible for privacy in the organization when the change is significant.

## DES-04 — Record the review outcome

**Applies when:** a design review ends · **Enforcement:** review · **Check:** the outcome, the conditions and the follow-up tasks are recorded with the design.

Record the outcome (approved, approved with conditions, or needs another review), the conditions, the decisions made and the follow-up tasks, next to the design in the documentation repository. Link the design and its review from the requirement and the plan.
