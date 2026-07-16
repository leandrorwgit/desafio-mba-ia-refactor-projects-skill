# MVC Guidelines

## Target Layers

- `config/`: reads environment variables, centralizes constants, never hardcodes secrets.
- `models/`: data access and persistence abstractions only. No HTTP request/response objects.
- `controllers/`: application flow, use-case orchestration, calls models/services, returns serializable data.
- `views/` or `routes/`: route declarations, parameter extraction, status codes, request/response mapping.
- `middlewares/`: error handling, validation, auth, logging and other cross-cutting concerns.
- `app` or `server`: composition root that wires config, app, routes and middleware.

## Rules

- Routes should be thin.
- Controllers should not contain SQL strings.
- Models should not import Flask or Express response objects.
- Config must use environment values with safe defaults for local development.
- Input validation belongs at the boundary or in dedicated validators.
- Errors should be converted into consistent API responses by middleware.
