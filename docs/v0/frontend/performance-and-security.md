# Performance and security

Fast pages and safe browsers. Both are measured and checked in the pipeline, not left to good intentions.

## FE-22 — Set performance targets and check them in the pipeline

**Applies when:** building or changing pages · **Enforcement:** tool · **Check:** the pipeline fails when a page exceeds its budget.

Unless the requirements state otherwise, aim for the "good" Core Web Vitals thresholds at the 75th percentile of real users: Largest Contentful Paint within 2.5 seconds, Interaction to Next Paint within 200 milliseconds, and Cumulative Layout Shift below 0.1. Turn them into budgets the pipeline can check (bundle size, number of requests, lab measurements of key pages), and measure real users in production where possible.

## FE-23 — Load only what the page needs

**Applies when:** adding dependencies, images, fonts or routes · **Enforcement:** review + tool · **Check:** new dependencies are justified by size; heavy code and images load when needed.

Check the size of a dependency before adding it and prefer the platform's own features. Split code by route and load rarely used features on demand. Serve images in modern formats at the displayed size, with explicit dimensions so the layout does not jump, and load images below the fold lazily. Limit font files and weights. Give static files content-based names so they can be cached for a long time.

## FE-24 — Never put untrusted content into the page as code

**Applies when:** displaying data that users, other systems or URLs supply · **Enforcement:** tool + review · **Check:** no raw HTML insertion without sanitizing; a content security policy is in place.

Let the framework escape output; do not bypass it with raw HTML insertion unless the content is sanitized by a maintained sanitizer. Never build scripts, styles or URLs by concatenating untrusted values, and allow only safe URL schemes in links. Send a content security policy that forbids inline scripts and limits script sources, as a second line of defense.

## FE-25 — Keep tokens and secrets out of reach of scripts

**Applies when:** handling authentication or configuration in the frontend · **Enforcement:** review · **Check:** no secrets in the frontend code or bundle; session tokens are not readable by scripts where the architecture allows it.

Everything shipped to a browser or app is public: never put API keys with real power, credentials or private configuration in it ([GEN-08](../shared/working-principles.md#gen-08--protect-secrets-and-sensitive-data)). Prefer session cookies marked `HttpOnly`, `Secure` and `SameSite` over tokens in local storage, which any injected script can read; when cookies are used, protect state-changing requests against cross-site request forgery. Keep authorization on the server: hiding a button is a convenience, not a control.

## FE-26 — Control third-party code

**Applies when:** adding a package, script, font or widget from a third party · **Enforcement:** tool + review · **Check:** dependencies are scanned in the pipeline; external scripts are pinned and listed.

Every third-party package and script runs with the page's full rights. Add one only with a reason, scan dependencies for known vulnerabilities in the pipeline, keep lock files committed, and pin external scripts with subresource integrity where they are loaded from other origins. Keep a list of third-party scripts and the data they receive, for the privacy requirements.
