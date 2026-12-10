# Business documentation

Knowledge task: describe the business rules that existing code implements.

- **Typical request:** "Document how discounts are calculated, from the code."
- **Requirement:** The business area and the audience. The result can seed requirement files for existing behavior.
- **Read:** [WORK-05](README.md#work-05--knowledge-tasks-change-nothing-and-show-their-evidence), [DOC-04](../shared/documentation.md#doc-04--document-what-is-true-and-how-you-know-it), [DOC-05](../shared/documentation.md#doc-05--write-for-the-readers-task), [DOC-06](../shared/documentation.md#doc-06--documentation-languages).
- **May change:** documentation only.
- **Before starting:** the business area, the audience (product, support, engineering) and the documentation language.
- **Deliver:** rules in business language: actors, triggers, conditions, calculations, states and transitions, limits and exceptions, with worked examples labeled as illustrative. Each rule links to the code that implements it. Where code and expected behavior seem to disagree, record the discrepancy as an open question; do not decide which one is right.
- **Done when:** the rules are complete for the agreed area, each is traceable to code, and open questions are listed for the business owner.
- **Review focus:** can a non-engineer follow it, is every rule traceable, are discrepancies reported rather than resolved silently?
