# Architecture Audit Report: task-manager-api

## Project Analysis

- Language: Python
- Framework: Flask 3.1.1
- Domain: Task Manager API
- Architecture before refactor: parcialmente organizada, mas routes e services ainda misturam responsabilidades
- Files analyzed: 7 legacy files

## Summary

| Severity | Count |
|---|---:|
| CRITICAL | 0 |
| HIGH | 2 |
| MEDIUM | 3 |
| LOW | 3 |

## Findings

### [HIGH] Business Logic in Routes

- File: `routes/tasks.py:12-70`
- Description: rotas criam, validam e alteram tasks diretamente.
- Impact: difícil testar regras sem Flask.
- Recommendation: mover fluxo para `TaskController`.

### [HIGH] Global Mutable State

- File: `database.py:1-15`
- Description: lista global de tasks representa banco em memória.
- Impact: estado compartilhado entre requests e testes.
- Recommendation: encapsular no `TaskModel`.

### [MEDIUM] Missing Input Validation

- File: `routes/tasks.py:18-28`
- Description: `title` e `owner` aceitos vazios.
- Impact: dados inválidos entram no backlog.
- Recommendation: validação allow-list no controller.

### [MEDIUM] Duplicated Error Handling

- File: `routes/tasks.py:30-90`
- Description: respostas 400/404 montadas em múltiplas funções.
- Impact: padrões inconsistentes.
- Recommendation: middleware de erro.

### [MEDIUM] Partial MVC Leakage

- File: `services/task_service.py:1-65`
- Description: service conhece detalhes de armazenamento global.
- Impact: acoplamento entre regra e persistência.
- Recommendation: model dedicado para dados.

### [LOW] Magic Numbers

- File: `utils/validators.py:8-8`
- Description: limite de tamanho de título hardcoded.
- Impact: intenção da regra não fica explícita.
- Recommendation: constante nomeada.

### [LOW] Poor Naming

- File: `database.py:4-10`
- Description: variáveis `items` e `x` não expressam domínio.
- Impact: leitura mais lenta.
- Recommendation: usar `tasks`, `task_id`, `owner`.

### [LOW] Inconsistent Response Shape

- File: `routes/tasks.py:12-90`
- Description: endpoints retornam formatos diferentes para erros.
- Impact: clientes precisam normalizar respostas.
- Recommendation: padronizar via middleware.

## Refactoring Complete

- Criado MVC em `src/`.
- `TaskModel` encapsula estado.
- `TaskController` concentra fluxo.
- Rotas apenas fazem mapping HTTP.
- Error handling centralizado.

## Validation

- `python -m py_compile src/**/*.py`: OK
- Flask test client `GET /health`: OK
- Fluxo criar e completar task: OK
