from src.models.database import get_connection

class OrderModel:
    def create(self, usuario_id, total):
        with get_connection() as connection:
            cursor = connection.execute(
                "INSERT INTO pedidos (usuario_id, total, status) VALUES (?, ?, ?)",
                (usuario_id, total, "created"),
            )
            return {"id": cursor.lastrowid, "usuario_id": usuario_id, "total": total, "status": "created"}

    def list_all(self):
        with get_connection() as connection:
            rows = connection.execute("SELECT id, usuario_id, total, status FROM pedidos ORDER BY id").fetchall()
            return [dict(row) for row in rows]
