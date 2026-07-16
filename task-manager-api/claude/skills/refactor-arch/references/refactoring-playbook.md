# Refactoring Playbook

## 1. Extract Hardcoded Secret

Before:
```python
app.config["SECRET_KEY"] = "minha-chave-super-secreta-123"
```
After:
```python
SECRET_KEY = os.getenv("SECRET_KEY", "dev-only-change-me")
```

## 2. Parameterize SQL

Before:
```python
cursor.execute(f"select * from users where id = {user_id}")
```
After:
```python
cursor.execute("select * from users where id = ?", (user_id,))
```

## 3. Move Route Logic to Controller

Before:
```javascript
app.post('/checkout', (req, res) => { /* totals, stock, payment */ })
```
After:
```javascript
router.post('/checkout', checkoutController.checkout)
```

## 4. Extract Repository/Model

Before:
```python
products = sqlite3.connect(DB).execute("select * from products")
```
After:
```python
products = product_model.list_products()
```

## 5. Centralize Error Handling

Before:
```javascript
try { ... } catch (e) { res.status(500).json({error: e.message}) }
```
After:
```javascript
app.use(errorHandler)
```

## 6. Replace Global Mutable State

Before:
```python
tasks = []
```
After:
```python
class TaskModel:
    def __init__(self): self._tasks = {}
```

## 7. Add Boundary Validation

Before:
```javascript
const qty = req.body.qty
```
After:
```javascript
const qty = parsePositiveInt(req.body.qty, 'qty')
```

## 8. Replace Deprecated API

Before:
```javascript
app.use(bodyParser.json())
```
After:
```javascript
app.use(express.json())
```

## 9. Extract Magic Numbers

Before:
```python
if days > 90: ...
```
After:
```python
MAX_LOOKBACK_DAYS = 90
if days > MAX_LOOKBACK_DAYS: ...
```

## 10. Preserve Endpoint Contracts

Before refactoring, list endpoints and sample responses. After refactoring, probe the same endpoints with curl, Flask test client, pytest, jest, or supertest.
