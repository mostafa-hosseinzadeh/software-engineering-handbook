# Stack note: .NET

How to satisfy handbook rules with .NET, ASP.NET Core and Entity Framework Core (EF Core). Verify each API against the project's target framework.

| Rule | In .NET |
| --- | --- |
| [CODE-03](../shared/code-style.md#code-03--use-ordinary-loops-for-stepwise-work) | Do not pass `async` lambdas to `List<T>.ForEach`; they become fire-and-forget `async void` calls. Use `foreach` with `await`. |
| [CODE-11](../shared/code-style.md#code-11--handle-exceptions-at-the-boundary-already-responsible-for-them) | Rethrow with `throw;`, not `throw ex;`, to keep the stack trace. |
| [CODE-12](../shared/code-style.md#code-12--keep-null-handling-and-async-expression-local) | Keep `ConfigureAwait(false)` usage as the project has it: common in libraries, usually absent in application code. |
| [CODE-16](../shared/code-style.md#code-16--write-comments-in-the-configured-language-and-policy) | Documentation comments are XML doc comments (`///`). |
| [API-06](../backend/api-design.md#api-06--expose-api-documentation-only-in-development) | Register Swagger UI and the OpenAPI document endpoints only inside `if (app.Environment.IsDevelopment())`; do not rely on `#if DEBUG`. |
| [REL-04](../shared/retries-and-idempotency.md#rel-04--keep-accepted-work-alive-when-the-request-ends) | `HttpContext.RequestAborted` is the request's cancellation token. Run accepted work in a hosted service or queue and resolve its dependencies in a new scope (`IServiceScopeFactory`); do not capture `HttpContext` or a request-scoped `DbContext`. |
| [DATA-01](../backend/data-and-persistence.md#data-01--allocate-ids-through-the-data-access-layer) | Query the next ID with the typed `DbSet` and nullable `MaxAsync`, not raw SQL. When retries on failure are enabled, run the whole unit of work in `Database.CreateExecutionStrategy().ExecuteAsync(...)`. |
| [DATA-05](../backend/data-and-persistence.md#data-05--database-tests-two-independent-default-off-modes) | Keep connection strings under `ConnectionStrings` (for example `ConnectionStrings:TestWriteConnection`). For SQL Server, disposable tests may use named LocalDB databases (`Server=(localdb)\MSSQLLocalDB;Database=<unique name>`), which run only on Windows; fail clearly when LocalDB is unavailable. Schema validation must not call `Migrate`, `EnsureCreated`, `EnsureDeleted` or `SaveChanges`. |
