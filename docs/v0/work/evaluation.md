# Evaluation

Knowledge task: compare candidate solutions against criteria, with benchmarks where needed.

- **Typical request:** "Choose a message broker for order events."
- **Requirement:** The decision to make, the candidates, the criteria with their weights, and a time box.
- **Read:** [WORK-05](README.md#work-05--knowledge-tasks-change-nothing-and-show-their-evidence), [WORK-06](README.md#work-06--time-box-open-ended-work), [GEN-10](../shared/working-principles.md#gen-10--fit-the-solution-to-the-problem-neither-over-engineered-nor-over-simplified), [GEN-07](../shared/working-principles.md#gen-07--report-honestly).
- **May change:** nothing in the main branch. Benchmark code lives in a separate branch or folder and is not merged.
- **Before starting:** agree the candidates, the criteria with their weights (for example fit to requirements, operational cost, team familiarity, licensing, performance), and what would rule a candidate out.
- **Deliver:** a comparison table of candidates against criteria; benchmark method, environment and raw results so they can be repeated; a recommendation with its main tradeoff; and, when the choice is architectural, a draft architecture decision record.
- **Done when:** the decision owner can choose from the document.
- **Review focus:** were criteria fixed before results were known, are benchmarks fair and repeatable, does the recommendation follow from the evidence?
