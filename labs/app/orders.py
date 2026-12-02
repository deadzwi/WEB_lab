import sqlite3
from flask import Blueprint, abort, request
from app.auth import current_user
from app.db import database

orders = Blueprint("orders", __name__, url_prefix="/orders")
LIST_SQL = """SELECT o.id, p.name, o.price FROM orders AS o
              JOIN products AS p ON p.id=o.product
              WHERE o.buyer=? ORDER BY o.id DESC LIMIT 50"""


@orders.get("")
def listing():
    return [dict(row) for row in database().execute(LIST_SQL, (current_user(),))]


@orders.post("")
def create():
    buyer = current_user()
    data = request.get_json()
    key = request.headers.get("Idempotency-Key", "")
    if not isinstance(data, dict) or type(data.get("product")) is not int or not 1 <= len(key) <= 100:
        abort(422, "Нужны целое поле product и заголовок Idempotency-Key")
    db = database()
    with db:
        db.execute("BEGIN IMMEDIATE")
        old = db.execute("SELECT id,product FROM orders WHERE buyer=? AND request_key=?", (buyer, key)).fetchone()
        if old:
            if old["product"] != data["product"]:
                abort(409, "Ключ связан с другим товаром")
            return {"id": old["id"]}, 200
        item = db.execute("SELECT price FROM products WHERE id=?", (data["product"],)).fetchone()
        if item is None:
            abort(404, "Товар не найден")
        updated = db.execute("UPDATE products SET available=available-1 WHERE id=? AND available>0", (data["product"],))
        if updated.rowcount == 0:
            abort(409, "Товар уже забронирован")
        row = db.execute("INSERT INTO orders(buyer,product,price,request_key) VALUES (?,?,?,?)",
                         (buyer, data["product"], item["price"], key))
        return {"id": row.lastrowid}, 201

@orders.delete("/<int:order_id>")
def cancel(order_id):
    buyer = current_user()
    db = database()
    with db:
        db.execute("BEGIN IMMEDIATE")
        row = db.execute("SELECT buyer,product FROM orders WHERE id=?", (order_id,)).fetchone()
        if row is None:
            abort(404, "Заказ не найден")
        if row["buyer"] != buyer:
            abort(403, "Отменить заказ может только покупатель")
        db.execute("DELETE FROM orders WHERE id=?", (order_id,))
        db.execute("UPDATE products SET available=available+1 WHERE id=?", (row["product"],))
    return "", 204
