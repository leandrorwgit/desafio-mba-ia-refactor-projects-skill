# Project Analysis Heuristics

## Language and Framework Detection

- Python: `requirements.txt`, `pyproject.toml`, `.py` files.
- Flask: imports from `flask`, `Flask(__name__)`, decorators such as `@app.route` or `Blueprint`.
- Node.js: `package.json`, `.js` or `.ts` files.
- Express: dependency `express`, `express()`, `app.get`, `router.post`.
- Database indicators: `sqlite3`, SQL strings, ORM imports, `mongoose`, `sequelize`, `knex`.

## Architecture Mapping

Inspect entry points, route declarations, data access, business rules, validation, and error handling. Classify as:

- Single-file monolith: app, routes, SQL, and business logic in one file.
- God module: one large module handles multiple domains.
- Partial MVC: some folders exist but responsibilities leak across layers.
- MVC: routes, controllers, models, config, and middleware separated.

## Domain Detection

Infer the domain from endpoint nouns, table names, model names, and seed data. Examples: products/orders/users means e-commerce; courses/cart/checkout means LMS commerce; tasks/projects/users means task management.

## Phase 1 Output

Print:

```text
================================
PHASE 1: PROJECT ANALYSIS
================================
Language:      <language>
Framework:     <framework>
Dependencies:  <key dependencies>
Domain:        <domain>
Architecture:  <summary>
Source files:  <n> files analyzed
DB tables:     <tables or collections>
================================
```
