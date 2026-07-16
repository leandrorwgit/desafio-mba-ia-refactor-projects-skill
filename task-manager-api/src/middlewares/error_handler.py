from flask import jsonify

def register_error_handlers(app):
    @app.errorhandler(ValueError)
    def handle_value_error(error):
        return jsonify({"error": str(error)}), 400

    @app.errorhandler(LookupError)
    def handle_lookup_error(error):
        return jsonify({"error": str(error)}), 404

    @app.errorhandler(Exception)
    def handle_unexpected_error(error):
        return jsonify({"error": "Erro interno controlado"}), 500
