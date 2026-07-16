from flask import Flask

from src.config.settings import SECRET_KEY
from src.controllers.task_controller import TaskController
from src.middlewares.error_handler import register_error_handlers
from src.models.task_model import TaskModel
from src.routes.task_routes import register_routes

def create_app():
    app = Flask(__name__)
    app.config["SECRET_KEY"] = SECRET_KEY
    task_model = TaskModel()
    task_controller = TaskController(task_model)
    app.register_blueprint(register_routes(task_controller))
    register_error_handlers(app)
    return app

app = create_app()

if __name__ == "__main__":
    app.run(debug=False, port=5001)
