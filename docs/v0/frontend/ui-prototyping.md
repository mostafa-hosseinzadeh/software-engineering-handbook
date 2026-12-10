# UI and UX prototyping

Prototyping tests how a user interface looks and works before it is built, when changes are still cheap. These rules sit between [requirements](../../ROADMAP.md#15-requirements-engineering-comes-first) and implementation. A *technical* prototype, which tests whether something can be built, is a different task: see the [prototype card](../work/prototype.md).

## UX-01 — Prototype new or significantly changed interfaces before building them

**Applies when:** a requirement adds a screen or flow, or changes how users complete a task · **Enforcement:** review · **Check:** the feature's plan links an agreed prototype, or states why none was needed.

Match the fidelity to the open question:

| Fidelity | Answers | Typical form |
| --- | --- | --- |
| Low | Is the flow right? What is on each screen, in which order? | Wireframes, sketches, grey boxes |
| High | Does it look and feel right? Is it clear without explanation? | Styled, clickable screens with realistic content |

Skip the prototype for small changes that reuse an existing pattern (a new field in a known form, a new column in a known table) and say so in the plan. Link every prototype to the requirement IDs it covers, so reviewers can check that it covers every acceptance criterion, including empty, error and loading states.

## UX-02 — Keep prototypes where the settings say

**Applies when:** creating or changing a prototype · **Enforcement:** review · **Check:** the prototype is in the configured tool and location, and everyone who reviews it can open it.

`frontend.prototyping.tool` selects the tool, and `frontend.prototyping.location` and `frontend.prototyping.path` say where prototypes live: in the frontend repository (default) or the documentation repository, which matters only when they are separate ([repositories](../settings.md#repositories)). See [choosing a prototyping tool](../settings.md#prototyping-tool).

- **`html` (default).** Static HTML and CSS files, with a little script only where interaction needs it: no build step, no framework, no calls to real services, and fake but realistic data. They open in any browser, are reviewed as diffs, and can be written and read by agents. Reuse the product's design tokens or style sheet when they exist, by copying or linking, so prototypes look like the product.
- **External tools** (`figma`, `penpot`, `excalidraw`, `quant-ux`). Commit a short record in the configured location for each prototype: a link to the file in the tool, exported images or a PDF of the key screens, the requirement IDs, and the date. The tool is where it is edited, but the repository is where it is found and remembered, so knowledge is not lost when access to the tool changes.

## UX-03 — Prototypes are not production code

**Applies when:** implementing a feature that has a prototype · **Enforcement:** review · **Check:** no application code imports, copies or serves prototype files.

A prototype is built quickly and skips the rules that production code follows: accessibility details, error handling, security, tests. Build the real feature from the requirement and the prototype as a reference, following the frontend rules. Never ship, import or deploy prototype files, and do not grow a prototype into the product. Shared design tokens are the exception: they belong to the product and prototypes use them, not the other way round.

## UX-04 — Validate prototypes with users and record what was learned

**Applies when:** a prototype is ready for review · **Enforcement:** review · **Check:** findings and decisions are recorded next to the requirement.

- Walk through the prototype with the people who own the requirement, and, for important flows, test it with a few representative users doing real tasks without guidance. Watch where they hesitate; do not explain the interface.
- Check accessibility already at this stage: reading and focus order, visible labels, contrast, target sizes, and right-to-left layouts when a right-to-left language is supported ([TEST-25](../testing/frontend.md#test-25--test-localization-and-right-to-left-layouts)).
- Record findings and decisions with the requirement, and update the requirement when the prototype changed it.
- Once the feature is built, the product is the source of truth: mark the prototype as implemented or superseded instead of keeping it in sync.
