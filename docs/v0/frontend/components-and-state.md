# Components and state

How to write components and manage state so that screens stay predictable and easy to change. Independent of framework; [structure](structure.md) covers where the code lives.

## FE-07 — Give each component one responsibility and an explicit interface

**Applies when:** writing or changing a component · **Enforcement:** review · **Check:** the component's purpose fits in one sentence, and everything it needs comes in through its inputs.

A component either shows something or coordinates a part of a screen, not both at length. Everything it depends on arrives through its declared inputs (properties, parameters, slots) and everything it reports leaves through declared outputs (callbacks, events); it does not reach into global objects or other components' internals. Split a component when it grows several unrelated reasons to change, not merely because it is long. Follow the local component conventions first ([GEN-03](../shared/working-principles.md#gen-03--follow-the-local-dialect-first)).

## FE-08 — Keep one source of truth for each piece of state, as local as possible

**Applies when:** adding state · **Enforcement:** review · **Check:** each value is stored in one place, at the lowest level that serves every reader.

Classify state before storing it:

| Kind | Where it lives |
| --- | --- |
| Server data (orders, users) | A data-fetching cache owned by the data-access layer, not copied into component state |
| Navigation state (current page, filters, sort, selected tab) | The URL, so it survives reloads and can be shared |
| Form input | The form, until submitted |
| Interface state (open menus, hover) | The component that uses it |
| State shared by many features (signed-in user, theme) | A shared store, kept small |

Do not copy the same value into several places and then synchronize them.

## FE-09 — Derive values instead of storing them

**Applies when:** a value can be computed from other state · **Enforcement:** review · **Check:** no stored state duplicates what can be computed.

Totals, filtered lists, "is valid" flags and display labels are computed from the state they depend on, not stored and updated separately; stored copies drift out of date. Cache an expensive computation only when a measurement shows the need.

## FE-10 — Keep side effects at the edges and clean them up

**Applies when:** a component starts requests, timers, subscriptions or listeners · **Enforcement:** review + test · **Check:** every effect has a cleanup, and stale results cannot overwrite newer ones.

Start side effects in well-defined places (data-access layer, effect hooks or lifecycle methods), never during rendering. Every subscription, timer and listener is removed when the component goes away. When the user can trigger a new request before the old one finishes (typing in a search box), cancel or ignore the old one so a late response cannot replace a newer one.

## FE-11 — Take visual values from design tokens

**Applies when:** writing styles · **Enforcement:** tool + review · **Check:** no hard-coded colors, font sizes, spacing or breakpoints outside the token definitions; a style linter enforces it where available.

Design tokens are the single source for colors, typography, spacing, radii, shadows, breakpoints and motion, shared by the design system, the product and prototypes ([FE-03](structure.md#fe-03--build-user-interfaces-from-a-shared-design-system)). Name tokens by purpose (`color-text-danger`), not by value (`red-600`), so themes, dark mode and right-to-left layouts change values without changing components.
