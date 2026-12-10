# Frontend

Rules that apply only to frontend code, independent of any framework. The [shared part](../README.md#contents) applies too; [frontend testing](../testing/frontend.md) covers tests.

| Page | Rules | Covers |
| --- | --- | --- |
| [Structure](structure.md) | FE-01 to FE-06 | Feature-based organization, separating presentation from data access, design system, and micro-frontends when `frontend.style` is `micro-frontends` |
| [Components and state](components-and-state.md) | FE-07 to FE-11 | Component responsibility and interface, where each kind of state lives, derived values, side effects, design tokens |
| [Consuming APIs and forms](data-and-forms.md) | FE-12 to FE-16 | Data-access layer and timeouts, safe retries and no double submit, loading, empty and error states, client and server validation, forgiving forms |
| [Accessibility and internationalization](accessibility-and-i18n.md) | FE-17 to FE-21 | Semantic HTML and keyboard use, focus and announcements, translated text, locale formatting, right-to-left layouts |
| [Performance and security](performance-and-security.md) | FE-22 to FE-26 | Core Web Vitals budgets, loading only what is needed, cross-site scripting, tokens and secrets, third-party code |
| [UI and UX prototyping](ui-prototyping.md) | UX-01 to UX-04 | When and how to prototype, prototyping tools and where prototypes live, keeping prototypes out of production, validating with users |
