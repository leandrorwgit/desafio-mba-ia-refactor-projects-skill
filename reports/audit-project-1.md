# Architecture Audit Report: code-smells-project

## Project Analysis

- Language: Python
- Framework: Flask 3.1.1
- Domain: E-commerce API de produtos, usuários e pedidos
- Architecture before refactor: monólito com rotas, SQL, validação e regras misturadas
- Files analyzed: 4 legacy files

## Summary

| Severity | Count |
|---|---:|
| CRITICAL | 2 |
| HIGH | 2 |
| MEDIUM | 3 |
| LOW | 2 |

## Findings

### [CRITICAL] Hardcoded Credentials

- File: `app.py:8-8`
- Description: chave secreta fixa no código da aplicação.
- Impact: exposição de segredo e risco de sessões forjadas.
- Recommendation: mover para `src/config/settings.py` lendo `SECRET_KEY` do ambiente.

### [CRITICAL] SQL Injection

- File: `models.py:43-46`
- Description: consultas SQL montadas por concatenação com parâmetros de request.
- Impact: entrada maliciosa pode alterar comandos SQL.
- Recommendation: usar queries parametrizadas nos models.

### [HIGH] God Module

- File: `models.py:1-220`
- Description: persistência, cálculo de pedido, validação e serialização no mesmo arquivo.
- Impact: baixa testabilidade e alto risco de regressão.
- Recommendation: separar models, controllers e routes por domínio.

### [HIGH] Business Logic in Routes

- File: `controllers.py:18-90`
- Description: handlers HTTP calculam total, validam estoque e gravam pedido.
- Impact: acoplamento forte entre HTTP e regra de negócio.
- Recommendation: mover fluxo para `OrderController`.

### [MEDIUM] Missing Input Validation

- File: `controllers.py:25-35`
- Description: payload de pedido aceito sem validação de tipos e valores positivos.
- Impact: erros 500 e estados inválidos.
- Recommendation: validar `usuario_id`, `produto_id` e `quantidade`.

### [MEDIUM] Duplicated Error Handling

- File: `controllers.py:12-110`
- Description: respostas de erro repetidas em múltiplas rotas.
- Impact: respostas inconsistentes e manutenção difícil.
- Recommendation: centralizar em middleware.

### [MEDIUM] N+1 Query Pattern

- File: `models.py:80-98`
- Description: busca produto individual dentro de loop de itens.
- Impact: degrada performance com pedidos maiores.
- Recommendation: buscar em lote ou encapsular acesso no model.

### [LOW] Magic Numbers

- File: `controllers.py:51-51`
- Description: limites e percentuais fixos sem nome.
- Impact: regra pouco clara.
- Recommendation: extrair constantes nomeadas.

### [LOW] Poor Naming

- File: `models.py:62-70`
- Description: variáveis genéricas como `x`, `p` e `r`.
- Impact: reduz legibilidade.
- Recommendation: renomear para termos de domínio.

## Refactoring Complete

- Criada estrutura MVC em `src/`.
- Configuração extraída para `src/config/settings.py`.
- Queries parametrizadas em `src/models/`.
- Rotas finas em `src/views/routes.py`.
- Fluxo de pedidos em `src/controllers/order_controller.py`.
- Error handling centralizado.

## Validation

- `python -m py_compile src/**/*.py`: OK
- Flask test client `GET /health`: OK
- Flask test client `GET /produtos`: OK
