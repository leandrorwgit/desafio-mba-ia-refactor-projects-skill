from src.models.database import get_connection

class ProductModel:
    def list_all(self):
        with get_connection() as connection:
            rows = connection.execute("SELECT id, nome, preco, estoque FROM produtos ORDER BY id").fetchall()
            return [dict(row) for row in rows]

    def get_by_id(self, product_id):
        with get_connection() as connection:
            row = connection.execute("SELECT id, nome, preco, estoque FROM produtos WHERE id = ?", (product_id,)).fetchone()
            return dict(row) if row else None

    def decrement_stock(self, product_id, quantity):
        with get_connection() as connection:
            product = connection.execute("SELECT estoque FROM produtos WHERE id = ?", (product_id,)).fetchone()
            if product is None:
                return False
            if product["estoque"] < quantity:
                raise ValueError("Estoque insuficiente")
            connection.execute("UPDATE produtos SET estoque = estoque - ? WHERE id = ?", (quantity, product_id))
            return True
