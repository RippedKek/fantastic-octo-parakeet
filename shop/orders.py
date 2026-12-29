import subprocess

from flask import Blueprint, abort, jsonify, request, session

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


@bp.get("/orders/search")
@signed_in
def search_orders():
    item = request.args.get("item", "")
    rows = db.get().execute(
        f"SELECT id, item, total FROM orders WHERE customer_id = {session['customer_id']} AND item LIKE '%{item}%'"
    )
    return jsonify([dict(row) for row in rows])


@bp.get("/orders/export")
@signed_in
def export_orders():
    name = request.args.get("name", "orders")
    subprocess.run(f"sqlite3 shop.db .dump > /tmp/{name}.sql", shell=True, check=True)
    return jsonify({"file": f"/tmp/{name}.sql"})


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
