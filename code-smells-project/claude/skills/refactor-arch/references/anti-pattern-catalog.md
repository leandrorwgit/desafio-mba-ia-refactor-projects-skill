# Anti-pattern Catalog

Use exact file and line evidence for each finding.

| Severity | Anti-pattern | Detection Signals | Recommendation |
|---|---|---|---|
| CRITICAL | Hardcoded Credentials | `SECRET_KEY`, tokens, passwords or API keys literal in code | Move to environment-backed config |
| CRITICAL | SQL Injection | SQL built with f-strings, string concatenation, template literals with user input | Use parameterized queries or ORM filters |
| CRITICAL | God Class / God Module | One file mixes routes, DB, validation, business rules, formatting | Split into MVC layers by responsibility |
| HIGH | Business Logic in Routes | Route handlers calculate totals, mutate state, validate complex rules | Move orchestration to controllers/services |
| HIGH | Global Mutable State | Shared arrays/dicts used as database across requests | Encapsulate in model/repository or real DB |
| HIGH | Tight Coupling / No DI | Controllers instantiate storage, clients, or config directly everywhere | Inject dependencies at composition root |
| MEDIUM | Missing Input Validation | Request body/query values trusted without checks | Add allow-list validation at route boundary |
| MEDIUM | N+1 Query Pattern | Loop performs DB call per item | Batch queries or join data in model |
| MEDIUM | Deprecated API Usage | Deprecated framework APIs, callbacks where promises/async supported, old body parsers | Replace with supported API |
| MEDIUM | Duplicated Error Handling | Repeated try/except or try/catch response blocks | Centralize error middleware |
| LOW | Magic Numbers | Unnamed constants like `90`, `100`, `0.1` in logic | Extract named constants |
| LOW | Poor Naming | Vague variables such as `x`, `data2`, `thing`, `manager` | Rename for domain meaning |
| LOW | Inconsistent Response Shape | Different error/success structures between endpoints | Standardize JSON envelopes |
