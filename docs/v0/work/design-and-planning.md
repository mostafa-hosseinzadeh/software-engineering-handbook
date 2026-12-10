# Design and planning

Knowledge task: turn a goal into a design and an ordered plan.

- **Typical request:** "Plan how we add multi-currency support to invoicing."
- **Requirement:** An agreed requirement file; the design and plan cite its IDs.
- **Read:** [DES-01](../lifecycle/design-reviews.md#des-01--review-designs-for-changes-that-are-expensive-to-undo) to [DES-03](../lifecycle/design-reviews.md#des-03--build-privacy-in-from-the-start), [PLAN-01](../lifecycle/planning-and-estimation.md#plan-01--break-work-into-small-valuable-slices), the [architecture](../architecture/README.md) pages selected by the settings, [ARCH-01](../architecture/README.md#arch-01--record-architecture-choices-in-decision-records), [ARCH-02](../architecture/README.md#arch-02--choose-the-simplest-structure-that-meets-the-requirements), [GEN-10](../shared/working-principles.md#gen-10--fit-the-solution-to-the-problem-neither-over-engineered-nor-over-simplified), [GEN-11](../shared/working-principles.md#gen-11--plan-large-tasks-and-implement-them-gradually), [WORK-05](README.md#work-05--knowledge-tasks-change-nothing-and-show-their-evidence), the chapters of the parts involved.
- **May change:** nothing; the plan itself is the output.
- **Before starting:** the goal, constraints and the people who accept the plan. In brownfield code, [code comprehension](code-comprehension.md) of the affected area.
- **Deliver:** the problem and goal; in and out of scope; the design with the main alternatives considered and why they were rejected; ordered steps that are each small and complete, with how each is verified; risks with rollback; open questions. Record significant architectural choices as architecture decision records.
- **Done when:** the plan is accepted and the first step can start without further questions.
- **Review focus:** does the design meet every requirement and no more, are steps small and independently verifiable, are risks and open questions explicit?
