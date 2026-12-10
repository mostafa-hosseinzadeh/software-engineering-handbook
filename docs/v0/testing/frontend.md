# Testing: frontend

Frontend-specific testing rules, on top of the [core rules](core.md). The rules they verify are in the [frontend part](../frontend/README.md). Independent of framework and rendering technology.

## TEST-20 — Test components through what the user perceives and does

**Applies when:** testing user-interface components or screens · **Enforcement:** review · **Check:** tests find elements by role, label or text and act through user events.

The more a test resembles real use, the more confidence it gives. Find elements the way users and assistive technology do: by accessible role, label and visible text, with dedicated test identifiers only where nothing else is stable. Interact through user events (typing, clicking, keyboard navigation), and assert on what is shown, announced or sent. Do not assert on internal component state, private functions, styling class names or markup structure that users cannot perceive ([TEST-03](core.md#test-03--test-behavior-through-public-interfaces)).

## TEST-21 — Fake the network at its boundary and cover every UI state

**Applies when:** a component or screen loads or sends data · **Enforcement:** test · **Check:** loading, empty, error, slow and retry states each have a test.

Replace the backend at the network boundary with fakes that return realistic responses that match the API contract ([TEST-16](backend.md#test-16--verify-contracts-at-service-and-api-boundaries)), rather than replacing the application's own data modules. For every data-driven view, test the loading, success, empty, error and slow-response states, validation messages from the server, and retries: a retried request reuses its idempotency key ([REL-01](../shared/retries-and-idempotency.md#rel-01--correlate-attempts-to-one-logical-operation)) and the user is not able to submit the same action twice.

## TEST-22 — Check accessibility automatically and by hand

**Applies when:** adding or changing user-facing UI · **Enforcement:** tool + review · **Check:** automated accessibility checks pass, and key journeys were checked with keyboard and a screen reader.

Run automated accessibility checks in component and end-to-end tests and fail the build on violations of the project's target (WCAG 2.2 level AA unless the project states otherwise). Automated checks find only part of the problems: for key user journeys, also verify keyboard-only use, visible focus, and screen-reader announcements by hand before release, and record the result.

## TEST-23 — Keep end-to-end tests few, focused and stable

**Applies when:** writing tests that drive the full system through a browser or device · **Enforcement:** review · **Check:** each end-to-end test covers a critical journey and uses no fixed waits.

Use large end-to-end tests only for the critical user journeys (for example sign-in, checkout, the main business flow), and test everything else at smaller sizes ([TEST-13](core.md#test-13--run-each-size-at-the-right-moment-and-keep-the-suite-fast)). Use stable selectors ([TEST-20](#test-20--test-components-through-what-the-user-perceives-and-does)), wait for conditions instead of fixed delays, create each test's data through APIs rather than through the UI, and make tests independent of each other. A failing end-to-end test should point to one journey step.

## TEST-24 — Use visual regression only where appearance is the requirement

**Applies when:** considering screenshot comparison tests · **Enforcement:** review · **Check:** visual baselines exist only for stable, visually critical components, and diffs are reviewed by a person.

Screenshot comparisons are expensive and brittle. Use them for stable components whose appearance matters (design-system components, documents and receipts, charts), in a fixed rendering environment (same browser, fonts, viewport and data). Review every visual diff; never accept new baselines automatically to make a build green ([TEST-08](core.md#test-08--never-weaken-a-test-to-make-a-change-pass)).

## TEST-25 — Test localization and right-to-left layouts

**Applies when:** the interface supports more than one language or a right-to-left language · **Enforcement:** test + review · **Check:** each supported direction and the longest translations render correctly.

For every supported locale, check that text is translated rather than hard-coded, that dates, numbers and currencies use the locale's formats, and that long translations do not break layouts. For right-to-left languages such as Persian, check mirrored layout and icons, text alignment, mixed-direction text (for example English words and code inside Persian), and that left-to-right content such as numbers and code stays left-to-right ([FA-06](../shared/persian-documentation.md#fa-06--layout-fonts-and-direction) applies the same ideas to documents).
