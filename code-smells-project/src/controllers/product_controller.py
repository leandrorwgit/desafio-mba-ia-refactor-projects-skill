class ProductController:
    def __init__(self, product_model):
        self.product_model = product_model

    def list_products(self):
        return self.product_model.list_all()
