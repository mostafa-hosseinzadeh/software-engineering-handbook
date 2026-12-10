# Security baseline

The handbook's security rules follow the [OWASP Application Security Verification Standard (ASVS) 5.0](https://owasp.org/www-project-application-security-verification-standard/). These rules are the minimum every change follows; ASVS is the full checklist a project verifies against at its chosen level.

## SEC-01 — Choose an ASVS level and verify against it

**Applies when:** starting a project, or before a release that changes security-relevant behavior · **Enforcement:** review · **Check:** `security.asvsLevel` is set and the last verification against it is recorded.

Set `security.asvsLevel` ([settings](../settings.md#security-level)): `1` for low-risk applications, `2` (default) for most applications that handle personal or business data, `3` for applications where a breach would be severe (payments, health, critical infrastructure). Verify the application against the chosen level's requirements, record the result and the gaps, and track gaps as tasks. The table maps ASVS chapters to the handbook rules that implement them.

| ASVS 5.0 chapter | Handbook rules |
| --- | --- |
| V1 Encoding and Sanitization, V2 Validation and Business Logic | [SEC-02](#sec-02--treat-all-input-as-untrusted-at-every-trust-boundary), [CODE-02](code-style.md#code-02--express-validation-and-eligibility-as-explicit-decisions), [FE-15](../frontend/data-and-forms.md#fe-15--validate-on-the-client-for-the-user-on-the-server-for-correctness), [FE-24](../frontend/performance-and-security.md#fe-24--never-put-untrusted-content-into-the-page-as-code) |
| V3 Web Frontend Security | [FE-24](../frontend/performance-and-security.md#fe-24--never-put-untrusted-content-into-the-page-as-code) to [FE-26](../frontend/performance-and-security.md#fe-26--control-third-party-code) |
| V4 API and Web Service | [API](../backend/api-design.md) rules, [SEC-04](#sec-04--authorize-every-request-on-the-server) |
| V5 File Handling | [SEC-06](#sec-06--handle-files-as-hostile) |
| V6 Authentication, V7 Session Management, V9 Self-contained Tokens, V10 OAuth and OIDC | [SEC-03](#sec-03--use-proven-authentication-and-session-handling), [FE-25](../frontend/performance-and-security.md#fe-25--keep-tokens-and-secrets-out-of-reach-of-scripts) |
| V8 Authorization | [SEC-04](#sec-04--authorize-every-request-on-the-server), [API-08](../backend/api-design.md#api-08--keep-authorization-and-response-metadata-on-actions), [INT-02](../backend/integrations-and-payments.md#int-02--assign-authorization-checks-to-one-owning-layer) |
| V11 Cryptography, V12 Secure Communication, V14 Data Protection | [SEC-05](#sec-05--protect-data-in-transit-and-at-rest-with-standard-cryptography), [GEN-08](working-principles.md#gen-08--protect-secrets-and-sensitive-data) |
| V13 Configuration | [CONF-01](configuration-and-dependencies.md#conf-01--keep-configuration-out-of-code-and-validate-it-at-startup), [CONF-02](configuration-and-dependencies.md#conf-02--keep-secrets-in-a-secret-store-never-in-the-repository), [DEP-01](configuration-and-dependencies.md#dep-01--add-dependencies-deliberately) to [DEP-03](configuration-and-dependencies.md#dep-03--scan-dependencies-for-vulnerabilities-and-licenses) |
| V15 Secure Coding and Architecture | [SEC-07](#sec-07--threat-model-significant-changes), [architecture](../architecture/README.md) |
| V16 Security Logging and Error Handling | [LOG-04](../backend/logging.md#log-04--never-log-secrets-or-unnecessary-personal-data), [LOG-07](../backend/logging.md#log-07--keep-audit-logs-separate-from-diagnostic-logs), [ERR](error-handling.md) rules |
| V17 WebRTC | Not covered; projects using WebRTC verify against the chapter directly |

## SEC-02 — Treat all input as untrusted at every trust boundary

**Applies when:** receiving data from users, other systems, files, URLs, headers or messages · **Enforcement:** review + test · **Check:** input is validated on the server by allow-list; queries are parameterized; output is encoded for its context.

Validate type, length, range and format of every input on the server, preferring allow-lists of what is accepted over lists of what is forbidden. Build database queries, commands and paths with parameters, never by concatenating input. Encode output for where it goes (HTML, URLs, JSON, logs, shell). Deserialize only into known types. Identity and permissions come from the authenticated session, never from values the caller sends ([GEN-08](working-principles.md#gen-08--protect-secrets-and-sensitive-data)).

## SEC-03 — Use proven authentication and session handling

**Applies when:** implementing sign-in, sessions, tokens or account recovery · **Enforcement:** review · **Check:** authentication uses a maintained library or identity provider; no home-made protocols, password storage or token formats.

Do not build authentication, password hashing, token formats or single sign-on yourself; use the platform's maintained libraries or an identity provider through standard protocols (OAuth 2 and OpenID Connect). Require multi-factor authentication for administrative access. Sessions and tokens expire, can be revoked, and are renewed after sign-in and privilege changes. Validate every token's signature, issuer, audience and expiry.

## SEC-04 — Authorize every request on the server

**Applies when:** exposing any operation or data · **Enforcement:** review + test · **Check:** every endpoint checks permission on the server, deny by default; tests show users cannot reach other users' objects.

Check on the server, for every request, that the caller may perform this action on this specific object, not just that they are signed in. Deny by default: a new endpoint without an explicit rule is closed. Look objects up within the caller's scope (their account, their tenant) so that changing an identifier in a request cannot reach someone else's data. Test both allowed and forbidden cases ([TEST-17](../testing/backend.md#test-17--test-api-behavior-including-failures)).

## SEC-05 — Protect data in transit and at rest with standard cryptography

**Applies when:** sending, storing or processing sensitive data · **Enforcement:** review · **Check:** all connections use TLS; sensitive data at rest is encrypted; only standard algorithms from maintained libraries are used.

Encrypt every connection, internal ones included, with current TLS. Encrypt sensitive data at rest, and keep keys in a key management service, separate from the data. Use only standard algorithms through maintained libraries; never invent or modify cryptography. Collect and keep only the personal data the requirements need, for as long as they need it.

## SEC-06 — Handle files as hostile

**Applies when:** accepting uploads or reading files whose content or name comes from outside · **Enforcement:** review + test · **Check:** uploads have size and type limits checked on content, are stored outside the web root under generated names, and are never executed.

Limit file size and number, check the type from the content rather than the name or declared type, store uploads outside directories the web server serves or executes, under names the application generates, and scan them where the risk warrants. Never build file system paths from user input without normalizing and confining them to the intended directory.

## SEC-07 — Threat-model significant changes

**Applies when:** designing a new feature, integration or data flow that handles sensitive data or crosses a trust boundary · **Enforcement:** review · **Check:** the design records the threats considered and the mitigations chosen.

For significant changes, ask as part of [design and planning](../work/design-and-planning.md): what are we building, what can go wrong, what will we do about it, and did we do a good job? Use the data flow diagram or C4 views of the design ([DOC-07](documentation.md#doc-07--draw-architecture-with-c4-and-design-with-uml-as-text)) and record the threats and mitigations next to the requirement. Have security-sensitive changes reviewed by someone with security experience.
