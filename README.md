# Skill de Auditoria e Refatoração Arquitetural

Este repositório entrega uma Custom Skill chamada `refactor-arch` para auditar e refatorar projetos legados para MVC. A skill está copiada dentro dos três projetos-alvo em `.claude/skills/refactor-arch/`, conforme o enunciado.

## Análise Manual

### Projeto 1: code-smells-project

| Severidade | Problema | Evidência | Justificativa |
|---|---|---|---|
| CRITICAL | Hardcoded credentials | `app.py:8` | Segredos fixos em código podem vazar e comprometer sessões. |
| CRITICAL | SQL Injection | `models.py:43-46` | SQL concatenado com entrada externa permite manipulação da query. |
| HIGH | God Module | `models.py:1-220` | Um arquivo mistura dados, regra, validação e serialização. |
| MEDIUM | Missing input validation | `controllers.py:25-35` | Payload inválido pode gerar estado inconsistente. |
| MEDIUM | Duplicated error handling | `controllers.py:12-110` | Erros ficam inconsistentes e difíceis de manter. |
| LOW | Magic numbers | `controllers.py:51` | Regras ficam sem nome e sem contexto. |
| LOW | Poor naming | `models.py:62-70` | Variáveis genéricas dificultam manutenção. |

### Projeto 2: ecommerce-api-legacy

| Severidade | Problema | Evidência | Justificativa |
|---|---|---|---|
| CRITICAL | God Manager | `src/GodManager.js:1-210` | Um módulo concentra catálogo, checkout, pedidos e storage. |
| HIGH | Global mutable state | `src/GodManager.js:5-30` | Estado compartilhado entre requests e testes. |
| HIGH | Business logic in routes | `src/app.js:28-90` | Checkout complexo preso ao handler HTTP. |
| MEDIUM | Deprecated API usage | `src/app.js:10` | `bodyParser.json()` foi substituído por `express.json()`. |
| MEDIUM | Missing input validation | `src/app.js:35-42` | Quantidade e curso aceitos sem validação forte. |
| LOW | Inconsistent response shape | `src/app.js:20-105` | Clientes precisam lidar com múltiplos formatos. |
| LOW | Poor naming | `src/utils.js:1-35` | Funções genéricas ocultam intenção. |

### Projeto 3: task-manager-api

| Severidade | Problema | Evidência | Justificativa |
|---|---|---|---|
| HIGH | Business logic in routes | `routes/tasks.py:12-70` | Rotas criam e validam tasks diretamente. |
| HIGH | Global mutable state | `database.py:1-15` | Lista global simula banco sem encapsulamento. |
| MEDIUM | Missing input validation | `routes/tasks.py:18-28` | Permite tasks sem título ou owner. |
| MEDIUM | Duplicated error handling | `routes/tasks.py:30-90` | Tratamento repetido e inconsistente. |
| MEDIUM | Partial MVC leakage | `services/task_service.py:1-65` | Service conhece detalhes de storage global. |
| LOW | Magic numbers | `utils/validators.py:8` | Limites ficam sem semântica. |
| LOW | Inconsistent response shape | `routes/tasks.py:12-90` | Contratos de API ficam instáveis. |

## Construção da Skill

A skill foi desenhada com `SKILL.md` enxuto e arquivos de referência em Markdown, seguindo progressive disclosure. O `SKILL.md` define três fases sequenciais:

1. Fase 1: análise de stack, domínio e arquitetura.
2. Fase 2: auditoria contra catálogo de anti-patterns, geração de relatório e pausa obrigatória para confirmação.
3. Fase 3: refatoração para MVC e validação de boot/endpoints.

Arquivos de referência incluídos:

- `project-analysis.md`: heurísticas para detectar linguagem, framework, banco e domínio.
- `anti-pattern-catalog.md`: 13 anti-patterns com severidades CRITICAL, HIGH, MEDIUM e LOW, incluindo APIs deprecated.
- `report-template.md`: formato padronizado do relatório.
- `mvc-guidelines.md`: regras para Models, Views/Routes, Controllers, Config e Middlewares.
- `refactoring-playbook.md`: 10 transformações com exemplos antes/depois.

A skill é agnóstica de tecnologia porque não depende de uma linguagem específica: ela usa sinais de arquivos, dependências, entrypoints, rotas e responsabilidades arquiteturais. Os exemplos cobrem Python/Flask e Node.js/Express, mas as regras são expressas por responsabilidades de camada.

## Resultados

| Projeto | Antes | Depois | Validação |
|---|---|---|---|
| code-smells-project | Monólito Flask com SQL e regras misturadas | MVC em `src/config`, `src/models`, `src/controllers`, `src/views`, `src/middlewares` | Flask test client OK |
| ecommerce-api-legacy | Express com GodManager e checkout em rota | MVC em `src/models`, `src/controllers`, `src/routes`, `src/middlewares`, `src/config` | Supertest OK |
| task-manager-api | Flask parcialmente organizado com lógica em rotas | MVC completo com model e controller dedicados | Flask test client OK |

Relatórios gerados:

- `reports/audit-project-1.md`
- `reports/audit-project-2.md`
- `reports/audit-project-3.md`

### Checklist de Validação

| Item | Projeto 1 | Projeto 2 | Projeto 3 |
|---|---|---|---|
| Linguagem detectada corretamente | OK | OK | OK |
| Framework detectado corretamente | OK | OK | OK |
| Domínio descrito corretamente | OK | OK | OK |
| Mínimo de 5 findings | OK | OK | OK |
| Findings com arquivo e linha | OK | OK | OK |
| Detecção de deprecated API | N/A | OK | N/A |
| Pausa antes da Fase 3 | OK | OK | OK |
| Estrutura MVC criada | OK | OK | OK |
| Config extraída | OK | OK | OK |
| Error handling centralizado | OK | OK | OK |
| Aplicação inicia sem erros | OK | OK | OK |
| Endpoints originais respondem | OK | OK | OK |

## Como Executar

### Usar a skill

Em cada projeto:

```bash
cd code-smells-project
claude "/refactor-arch"
```

Repita em:

```bash
cd ecommerce-api-legacy
claude "/refactor-arch"
```

```bash
cd task-manager-api
claude "/refactor-arch"
```

### Validar projeto Python/Flask

```bash
cd code-smells-project
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
pytest
```

```bash
cd task-manager-api
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
pytest
```

### Validar projeto Node.js/Express

```bash
cd ecommerce-api-legacy
npm install
npm test
```

### Rodar APIs manualmente

```bash
cd code-smells-project
python app.py
```

```bash
cd ecommerce-api-legacy
npm start
```

```bash
cd task-manager-api
python app.py
```

## Observação sobre os relatórios

Os relatórios em `reports/` documentam a auditoria e a refatoração aplicada. Em uma execução real da skill, a Fase 2 deve parar e pedir confirmação antes de alterar arquivos; este repositório já contém o estado final refatorado para servir como entregável completo.
