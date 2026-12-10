# Code style and structure

These rules describe how to express a change so that reviewers can follow it. They are defaults within the local dialect ([GEN-03](working-principles.md#gen-03--follow-the-local-dialect-first)), not a mandatory template. Examples are language-neutral pseudo-code; stack-specific idioms are in the optional [stack notes](../stacks/README.md).

## CODE-01 — Keep the business sequence visible

**Applies when:** writing or extending an operation · **Enforcement:** review · **Check:** the method reads top to bottom as business stages.

Write a typical operation as a readable sequence: obtain context, validate or load the values it needs, make decisions, prepare a request or entity, perform the operation, update state and build the response.

Introduce meaningful intermediate values such as `validation`, `customer`, `providerRequest`, `result` or `response`. A value used once can still be a useful inspection point. Keep distinct calls and state changes visible rather than folding them into a fluent chain or a return expression merely to shorten the method.

```text
order  = repository.findOrder(request.id)
result = mapper.toOrderDto(order)
return Response.ok(result)
```

Do not invent a variable for every property access or a helper for every statement. Thin controller delegation, simple repository returns and compact mapping rules can stay short.

## CODE-02 — Express validation and eligibility as explicit decisions

**Applies when:** adding validation or eligibility checks · **Enforcement:** review · **Check:** each distinct failure keeps its own check and outcome.

Place guards before the work they protect. Keep related checks separate when each selects its own error, message code or outcome; a null check followed by an inactive check is not interchangeable with one combined predicate when the failures differ.

```text
validation = validator.validate(input)
if validation is not valid:
    return Result.from(validation)
```

Preserve nested `if`/`else if` when it expresses a hierarchy of business cases. Separate `if` statements may deliberately re-inspect state after an awaited update; do not merge them into `else if` because the cases look exclusive. Do not introduce a new common validation framework to replace a working local pattern.

## CODE-03 — Use ordinary loops for stepwise work

**Applies when:** iterating over items · **Enforcement:** review · **Check:** loops match the local idiom; no async side effects in synchronous iteration helpers.

Use a plain for-each loop when each item involves several property changes, an accumulator, awaited work or per-item decisions. Use an indexed loop when position matters, and verify its bounds. Use a while loop for polling or queue consumption with the existing cancellation, scope and delay conventions.

Higher-order iteration helpers (a collection's for-each method, map or similar) are fine for short enrichments and should be kept when extending an existing block that uses them. Do not put asynchronous side effects inside a synchronous iteration helper, and do not mechanically convert existing calls in either direction.

## CODE-04 — Keep queries and fluent APIs in their natural contexts

**Applies when:** writing queries or fluent configuration · **Enforcement:** review · **Check:** queries are not rewritten as loops or materialized early.

Query expressions (LINQ, stream APIs, ORM queries), projections, mapping profiles, validation rules and dependency registration are naturally fluent. Do not rewrite a query as a manual loop to look imperative. Do not materialize ORM queries early: translation, filtering, tracking, ordering and execution timing are behavior.

## CODE-05 — Match decision complexity to the neighbors

**Applies when:** writing branches and conditions · **Enforcement:** review · **Check:** branch shape and comparison style match the method family.

Use explicit branches for distinct business actions or several assignments; use a simple ternary to choose one value. Switch statements and pattern-matching expressions can both be appropriate. Preserve the existing grouping of compound predicates, even when operands commute, because the grouping often mirrors the domain. Keep comparison and null-handling style (explicit `== false` versus negation, null checks, null-safe operators) consistent with the surrounding method family.

## CODE-06 — Preserve each project's result and error vocabulary

**Applies when:** returning results or failures · **Enforcement:** review · **Check:** no new result wrapper; existing codes and messages unchanged.

Reuse the existing response type and the local mechanism for expected failures. Do not add a new generic success/failure wrapper, or turn domain failures into exceptions (or the reverse) for stylistic consistency. Preserve error codes, flags and user-visible messages. Existing misspelled public identifiers are compatibility details: keep them, but do not copy misspellings into new names.

## CODE-07 — Show side effects in business order and preserve save ownership

**Applies when:** code with side effects or persistence · **Enforcement:** review · **Check:** side effects keep their order; the save owner is unchanged.

Keep payment, confirmation, persistence, queue submission, status changes and reversal as visible sequential statements or clearly named domain helpers. Preserve who commits: some projects save through a unit of work in the service, others save inside repository methods. Do not move saves between layers to make projects uniform. Do not parallelize dependent calls or collapse distinct states without verifying their semantics.

## CODE-08 — Construct results explicitly

**Applies when:** building DTOs, requests or results · **Enforcement:** review · **Check:** no new mapping style introduced without a task reason.

Object initializers with one property per line are a good default for DTOs, requests and entities. Use the established mapper for routine fields and keep business-specific enrichment visible. Do not introduce a new mapping library, builder or record convention just to express the same mapping in fewer lines. A direct `return new ...` is fine when no intermediate stage is meaningful.

## CODE-09 — Extract helpers at recognizable domain boundaries

**Applies when:** extracting helpers · **Enforcement:** review · **Check:** each helper names a domain step.

Good helper boundaries are validation, preparing a command, translating a status, creating a request or response, writing a ledger entry and performing a named workflow stage. Name helpers with a verb and a domain noun (`ValidateTransfer`, `CreateReceipt`). Do not add a helper per assignment, a generic workflow engine or an arbitrary line limit.

## CODE-10 — Keep class responsibilities recognizable

**Applies when:** adding classes or moving responsibilities · **Enforcement:** review · **Check:** new code sits in the existing component family.

Typical layering: controllers delegate, services orchestrate, repositories query and persist, provider clients translate external requests and failures. Add code to the existing component family. Where a project has deliberate exceptions (for example a controller that decrypts an envelope before delegating), keep them during unrelated work. Do not add layers or remove interfaces, inheritance or generics to make projects look alike.

## CODE-11 — Handle exceptions at the boundary already responsible for them

**Applies when:** handling errors · **Enforcement:** tool + review · **Check:** stack traces are preserved; no swallowed exceptions.

Keep the existing distinction between expected validation failures, provider failures and unexpected exceptions. Log beside the external call or in its failure path. Rethrow in the way that preserves the original stack trace. Do not wrap every method in `try/catch`. Never copy existing defects as style: swallowed exceptions, hardcoded secrets, insecure randomness or missing null guards are not conventions.

## CODE-12 — Keep null handling and async expression local

**Applies when:** null handling and asynchronous code · **Enforcement:** tool + review · **Check:** idioms match the file; build and analyzers pass.

Use the null-handling and async idioms of the surrounding code. Await important sequential operations visibly. Preserve cancellation and disposal contracts. Do not add or remove async context settings across unrelated code as a cleanup. The compiler target, language version and build checks still decide which syntax is allowed.

## CODE-13 — Preserve the local naming and formatting dialect

**Applies when:** editing any file · **Enforcement:** tool · **Check:** the formatter and linter report no changes outside the task.

Keep the containing file's brace style, indentation, namespace style, field naming (prefixes or none), inferred versus explicit types and async suffix habits. Keep a neighbor's braceless single-statement guard if that is the local shape; use braces for multi-statement blocks. Preserve file encoding and line endings. Do not reproduce accidental double semicolons or trailing whitespace.

## CODE-14 — Let supporting DSLs keep their own expression

**Applies when:** editing DSL code (validation rules, mappings, SQL, templates) · **Enforcement:** review · **Check:** the DSL keeps its own idiom.

Validation rule builders, mapping profiles, registration code, SQL scripts and templates follow their own idioms. Keep the dialect of the adjacent script or file; do not promote one script's style into a project-wide policy.

## CODE-15 — Follow the local test conventions

**Applies when:** writing tests in an existing suite · **Enforcement:** review · **Check:** new tests follow the suite's fixtures, structure and naming.

Inside an existing test suite, follow its fixtures, setup/act/assert structure, naming and assertion library. Do not introduce a new test framework or impose another suite's style without a task reason. Verification must still meet the change's correctness needs; the [testing part](../testing/README.md) says which tests a change needs.

## CODE-16 — Write comments in the configured language and policy

**Applies when:** writing comments · **Enforcement:** review · **Check:** comments use the configured language and policy and explain why.

Write code comments in the `codeComments.language` setting (default `en`), regardless of the documentation languages. Keep identifiers in the language the code already uses. Follow `codeComments.policy` ([settings](../settings.md)):

- **`minimal`** — comment only where the code would otherwise be misleading or non-obvious.
- **`explain-why`** (default) — `minimal`, plus the reasons behind constraints, workarounds, ordering and non-obvious decisions.
- **`document-public-api`** — `explain-why`, plus documentation comments (XML doc, JSDoc, docstrings, …) on every public type and member you add or change.

Under every policy:

- Explain *why*, not *what* the next line does. Do not narrate the code or restate names.
- Do not leave commented-out code, change history or author notes; version control records those.
- Update or remove a comment in the same change that makes it wrong.
- Do not add comments to unrelated code to satisfy the policy ([GEN-02](working-principles.md#gen-02--stay-within-the-authorized-scope)).
- Do not put secrets, personal data or internal ticket content that must not be published into comments.
