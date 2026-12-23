
from datetime import date, timedelta
from flask import Flask, jsonify, request

app = Flask(__name__)

TARIFFS = {
    "monthly": 650.0,
    "student": 325.0,
    "pack10": 110.0,
}

ORDERS = {}
NEXT_ORDER_ID = 1


@app.route("/", methods=["GET"])
def index():
    return jsonify({
        "service": "Transport Ticket Ordering Service (Variant 25)",
        "status": "ok",
        "tariffs": TARIFFS,
    }), 200


@app.route("/orders", methods=["GET"])
def list_orders():
    return jsonify(list(ORDERS.values())), 200


@app.route("/orders", methods=["POST"])
def create_order():
    global NEXT_ORDER_ID
    data = request.get_json(silent=True) or {}
    passenger_id = str(data.get("passenger_id", "")).strip().upper()
    doc_type = str(data.get("doc_type", "monthly")).strip()
    months = int(data.get("months", 1))
    discount = float(data.get("discount_percent", 0.0))

    if not passenger_id or doc_type not in TARIFFS or months <= 0:
        return jsonify({"error": "invalid payload"}), 400

    amount = round(TARIFFS[doc_type] * months * (1.0 - discount / 100.0), 2)
    start_dt = date.today()
    end_dt = start_dt + timedelta(days=30 * months)
    order_id = NEXT_ORDER_ID
    NEXT_ORDER_ID += 1

    order = {
        "order_id": order_id,
        "doc_id": f"TKT-{order_id:04d}",
        "passenger_id": passenger_id,
        "doc_type": doc_type,
        "amount": amount,
        "issued_at": start_dt.isoformat(),
        "expires_at": end_dt.isoformat(),
        "status": "CONFIRMED",
    }
    ORDERS[order_id] = order
    return jsonify(order), 201


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
