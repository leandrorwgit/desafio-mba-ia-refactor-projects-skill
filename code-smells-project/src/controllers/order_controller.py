class OrderController:
    def __init__(self, product_model, order_model):
        self.product_model = product_model
        self.order_model = order_model

    def create_order(self, payload):
        usuario_id = int(payload.get("usuario_id", 0))
        items = payload.get("items", [])
        if usuario_id <= 0 or not isinstance(items, list) or not items:
            raise ValueError("usuario_id e items são obrigatórios")

        total = 0.0
        normalized_items = []
        for item in items:
            product_id = int(item.get("produto_id", 0))
            quantity = int(item.get("quantidade", 0))
            if product_id <= 0 or quantity <= 0:
                raise ValueError("produto_id e quantidade devem ser positivos")
            product = self.product_model.get_by_id(product_id)
            if not product:
                raise ValueError("Produto não encontrado")
            total += product["preco"] * quantity
            normalized_items.append((product_id, quantity))

        for product_id, quantity in normalized_items:
            self.product_model.decrement_stock(product_id, quantity)
        return self.order_model.create(usuario_id, round(total, 2))

    def list_orders(self):
        return self.order_model.list_all()
