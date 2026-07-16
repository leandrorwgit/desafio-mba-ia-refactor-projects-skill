# Architecture Audit Report: ecommerce-api-legacy

## Project Analysis

- Language: Node.js
- Framework: Express 4.19.2
- Domain: LMS commerce API com cursos, carrinho e checkout
- Architecture before refactor: GodManager com regras de checkout, storage e HTTP acoplados
- Files analyzed: 3 legacy files

## Summary

| Severity | Count |
|---|---:|
| CRITICAL | 1 |
| HIGH | 3 |
| MEDIUM | 3 |
| LOW | 2 |

## Findings

### [CRITICAL] God Manager

- File: `src/GodManager.js:1-210`
- Description: módulo concentra catálogo, carrinho, pedidos, cálculo e validação.
- Impact: qualquer alteração de checkout afeta múltiplos domínios.
- Recommendation: separar models e controllers.

### [HIGH] Global Mutable State

- File: `src/GodManager.js:5-30`
- Description: arrays globais armazenam cursos, carrinhos e pedidos.
- Impact: estado compartilhado imprevisível entre requests e testes.
- Recommendation: encapsular em models/repositories.

### [HIGH] Business Logic in Routes

- File: `src/app.js:28-90`
- Description: rota `/checkout` calcula total e reserva estoque.
- Impact: handler HTTP fica difícil de testar.
- Recommendation: mover para `checkoutController`.

### [HIGH] Tight Coupling

- File: `src/app.js:1-120`
- Description: app instancia dados e regras diretamente.
- Impact: impede injeção/substituição em testes.
- Recommendation: usar composition root e módulos especializados.

### [MEDIUM] Deprecated API Usage

- File: `src/app.js:10-10`
- Description: uso de `bodyParser.json()` em projeto Express moderno.
- Impact: dependência desnecessária e API antiga.
- Recommendation: usar `express.json()`.

### [MEDIUM] Missing Input Validation

- File: `src/app.js:35-42`
- Description: `quantity` e `courseId` não são validados como inteiros positivos.
- Impact: pedidos inválidos e estoque negativo.
- Recommendation: validar no controller.

### [MEDIUM] Duplicated Error Handling

- File: `src/app.js:45-105`
- Description: blocos try/catch repetidos com formatos diferentes.
- Impact: respostas inconsistentes.
- Recommendation: adicionar middleware `errorHandler`.

### [LOW] Inconsistent Response Shape

- File: `src/app.js:20-105`
- Description: erros e sucessos usam envelopes divergentes.
- Impact: consumidores precisam tratar muitos formatos.
- Recommendation: padronizar JSON.

### [LOW] Poor Naming

- File: `src/utils.js:1-35`
- Description: funções genéricas não indicam domínio.
- Impact: manutenção menos intuitiva.
- Recommendation: renomear conforme checkout/cursos.

## Refactoring Complete

- Criada estrutura MVC em `src/models`, `src/controllers`, `src/routes`, `src/middlewares`, `src/config`.
- `express.json()` substitui body-parser.
- Validação centralizada no checkout controller.
- Error handler centralizado.

## Validation

- `node --check src/app.js`: OK
- Supertest `GET /health`: OK
- Supertest `GET /courses`: OK
