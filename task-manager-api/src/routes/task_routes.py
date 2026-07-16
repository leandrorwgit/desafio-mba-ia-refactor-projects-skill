from flask import Blueprint, jsonify, request

def register_routes(task_controller):
    api = Blueprint("api", __name__)

    @api.get("/health")
    def health():
        return jsonify({"status": "ok"})

    @api.get("/tasks")
    def list_tasks():
        return jsonify(task_controller.list_tasks())

    @api.post("/tasks")
    def create_task():
        return jsonify(task_controller.create_task(request.get_json(silent=True) or {})), 201

    @api.post("/tasks/<int:task_id>/complete")
    def complete_task(task_id):
        return jsonify(task_controller.complete_task(task_id))

    return api
