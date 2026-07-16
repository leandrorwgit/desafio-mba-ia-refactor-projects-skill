from flask import Blueprint, jsonify, request

def register_routes(product_controller, order_controller):
    api = Blueprint("api", __name__)

    @api.get("/health")
    def health():
        return jsonify({"status": "ok"})

    @api.get("/produtos")
    def list_products():
        return jsonify(product_controller.list_products())

    @api.get("/pedidos")
    def list_orders():
        return jsonify(order_controller.list_orders())

    @api.post("/pedidos")
    def create_order():
        order = order_controller.create_order(request.get_json(silent=True) or {})
        return jsonify(order), 201

    return api
