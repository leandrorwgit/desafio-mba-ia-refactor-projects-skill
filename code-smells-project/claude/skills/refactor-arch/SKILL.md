---
name: refactor-arch
description: Audit and refactor legacy projects into MVC architecture across Python/Flask, Node.js/Express, and similar web stacks. Use when asked to detect stack, classify MVC/SOLID/security findings with file and line evidence, generate audit reports, pause for confirmation, refactor to MVC, and validate boot plus endpoints.
---

# Refactor Arch

Use this skill to audit and refactor a web codebase to MVC while preserving behavior.

## Mandatory Workflow

Run the phases in order.

### Phase 1: Project Analysis

1. Inspect repository files with fast search tools.
2. Detect language, framework, package manager, database style, entry point, domain, endpoints, and current architecture.
3. Print a concise summary with stack, dependencies, domain, source file count, and architectural shape.
4. Read `references/project-analysis.md` when stack/framework detection is uncertain.

### Phase 2: Architecture Audit

1. Read `references/anti-pattern-catalog.md` and compare the codebase against the catalog.
2. Produce findings with severity, title, exact file and line range, description, impact, and recommendation.
3. Sort findings by severity: CRITICAL, HIGH, MEDIUM, LOW.
4. Save the report using the format in `references/report-template.md`.
5. Stop and ask the user to confirm before modifying files.

Do not perform Phase 3 until confirmation is received.

### Phase 3: MVC Refactoring

1. Read `references/mvc-guidelines.md` and `references/refactoring-playbook.md`.
2. Create or improve MVC layers:
   - Models: persistence and data access abstractions.
   - Views/Routes: route declarations and request/response boundaries.
   - Controllers: orchestration of use cases.
   - Config: environment-driven settings.
   - Middlewares: cross-cutting error handling and validation.
3. Remove hardcoded secrets, raw SQL concatenation, deprecated APIs, god objects, duplicated validation, and route-level business logic.
4. Preserve public endpoints and response contracts unless the audit report explicitly documents a safer replacement.
5. Validate by booting the app and probing representative endpoints. Run tests when available.
6. Print a completion summary with changed structure and validation results.

## Reference Loading

- For stack detection and architecture mapping, read `references/project-analysis.md`.
- For finding definitions, read `references/anti-pattern-catalog.md`.
- For report shape, read `references/report-template.md`.
- For target architecture, read `references/mvc-guidelines.md`.
- For concrete before/after transformations, read `references/refactoring-playbook.md`.

## Safety Rules

- Never hardcode credentials or API keys.
- Prefer parameterized queries and strict input validation.
- Do not expose stack traces or sensitive values in responses.
- Do not delete user code without preserving behavior through tests or endpoint checks.
- Keep commits scoped to the audited project.
