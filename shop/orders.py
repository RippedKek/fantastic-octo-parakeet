from flask import Blueprint, abort, jsonify, session

from shop import db
from shop.auth import signed_in

bp = Blueprint("orders", __name__)


@bp.get("/orders")
@signed_in
def list_orders():
    rows = db.get().execute(
        "SELECT id, item, total FROM orders WHERE customer_id = ? ORDER BY id DESC",
        (session["customer_id"],),
    )
    return jsonify([dict(row) for row in rows])


@bp.get("/orders/total")
@signed_in
def orders_total():
    row = db.get().execute(
        "SELECT COUNT(*) AS orders, COALESCE(SUM(total), 0) AS total FROM orders WHERE customer_id = ?",
        (session["customer_id"],),
    ).fetchone()
    return jsonify(dict(row))


@bp.get("/orders/<int:order_id>")
@signed_in
def one_order(order_id):
    row = db.get().execute(
        "SELECT id, item, total FROM orders WHERE id = ? AND customer_id = ?",
        (order_id, session["customer_id"]),
    ).fetchone()
    if row is None:
        abort(404)
    return jsonify(dict(row))
