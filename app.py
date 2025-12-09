from flask import Flask, jsonify, request
from flask_cors import CORS
from routes.sales_routes import sales_bp  # make sure this exists

def create_app():
    app = Flask(__name__)
    CORS(app)

    @app.route("/health")
    def health():
        return jsonify({"status": "ok"}), 200

    app.register_blueprint(sales_bp, url_prefix="/api/sales")
    return app


if __name__ == "__main__":
    create_app().run(host="0.0.0.0", port=5000, debug=True)
