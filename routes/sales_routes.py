from flask import Blueprint, request, jsonify
from services.sales_service import get_sales

sales_bp = Blueprint("sales", __name__)

@sales_bp.route("/", methods=["GET"])
def fetch_sales():
    try:
        params = request.args.to_dict()
        data, total = get_sales(params)
        return jsonify({
            "success": True,
            "data": data,
            "total": total,
            "page": int(params.get("page", 1)),
            "limit": 10
        }), 200
    except Exception as e:
        return jsonify({"success": False, "message": str(e)}), 500
