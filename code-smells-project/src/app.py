from flask import Flask

from src.config.settings import SECRET_KEY, TESTING
from src.controllers.order_controller import OrderController
from src.controllers.product_controller import ProductController
from src.middlewares.error_handler import register_error_handlers
from src.models.database import init_db
from src.models.order_model import OrderModel
from src.models.product_model import ProductModel
from src.views.routes import register_routes

def create_app():
    app = Flask(__name__)
    app.config.update(SECRET_KEY=SECRET_KEY, TESTING=TESTING)
    init_db()

    product_model = ProductModel()
    order_model = OrderModel()
    product_controller = ProductController(product_model)
    order_controller = OrderController(product_model, order_model)

    app.register_blueprint(register_routes(product_controller, order_controller))
    register_error_handlers(app)
    return app

app = create_app()

if __name__ == "__main__":
    app.run(debug=False)
