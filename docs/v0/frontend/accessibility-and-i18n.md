# Accessibility and internationalization

Interfaces that everyone can use, in every supported language and direction. Testing of both is in [frontend testing](../testing/frontend.md).

## FE-17 — Build on semantic HTML and support the keyboard

**Applies when:** building any interactive element · **Enforcement:** tool + review · **Check:** every action works with the keyboard alone, with visible focus, and automated checks pass ([TEST-22](../testing/frontend.md#test-22--check-accessibility-automatically-and-by-hand)).

Meet WCAG 2.2 level AA unless the project's requirements state otherwise. Use the native element for the job (`button`, `a`, `label`, `input`, headings, lists, landmarks) before adding roles and attributes; a clickable `div` is a defect. Every interactive element is reachable and usable by keyboard in a logical order, with a visible focus indicator. Every input has a visible label, every image a text alternative (empty for decoration), and colors meet contrast requirements without carrying meaning alone.

## FE-18 — Manage focus and announce changes

**Applies when:** content changes without a page load (dialogs, routing, notifications, validation) · **Enforcement:** review · **Check:** focus moves to the new content and back, and screen readers announce status changes.

When a dialog opens, move focus into it, keep it there, and return it to the triggering element on close. After client-side navigation, move focus to the new page's main heading. Announce asynchronous results such as "saved" or "3 results" through live regions. Respect the user's reduced-motion setting.

## FE-19 — Keep all user-facing text out of the code

**Applies when:** adding or changing text users see · **Enforcement:** tool + review · **Check:** no user-facing strings are hard-coded in components; each supported locale has every key.

Put every user-facing text, including error messages, accessible labels and page titles, in translation resources with stable keys. Build messages with placeholders and plural rules from the translation library, never by joining fragments, because word order and plural forms differ between languages. Check in the pipeline that every supported locale has every key.

## FE-20 — Format with the user's locale

**Applies when:** displaying dates, times, numbers, currencies or names · **Enforcement:** review · **Check:** formatting uses the locale-aware APIs of the platform, not hand-written patterns.

Format dates, numbers, currencies and lists with locale-aware formatting, using the user's locale, time zone and, where the product supports it, calendar (for example the Persian calendar). Store and send values in neutral formats (ISO 8601 dates in UTC, plain numbers); convert only for display. Accept localized digits in input and normalize them ([FE-16](data-and-forms.md#fe-16--make-forms-forgiving)).

## FE-21 — Support right-to-left layouts from the start

**Applies when:** the product supports a right-to-left language, or might · **Enforcement:** review + test · **Check:** layouts use logical directions, and each direction is tested ([TEST-25](../testing/frontend.md#test-25--test-localization-and-right-to-left-layouts)).

Set the document's language and direction from the locale. Write styles with logical properties (start and end, not left and right) so layouts mirror automatically. Mirror icons that show direction (arrows, progress) but not those that do not (play buttons, logos, checkmarks). Isolate text of unknown direction, such as user names or English terms inside Persian text, so it does not reorder its surroundings. Keep numbers, code, email addresses and URLs left-to-right inside right-to-left text.
