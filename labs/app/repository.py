import sqlite3
from flask import abort


class ProductRepository:
    def __init__(self, db, actor=None):
        self.db = db
        self.actor = actor

    def all(self):
        return [dict(row) for row in self.db.execute("SELECT * FROM products ORDER BY id")]

    def get(self, product_id):
        row = self.db.execute("SELECT * FROM products WHERE id=?", (product_id,)).fetchone()
        if row is None:
            abort(404, "Товар не найден")
        return dict(row)

    def require_owner(self, product_id):
        owner = self.get(product_id)["owner"]
        if owner is not None and owner != self.actor:
            abort(403, "Товар принадлежит другому пользователю")

    def save(self, name, price, product_id=None):
        try:
            if product_id is None:
                cursor = self.db.execute("INSERT INTO products(name,price,owner) VALUES (?,?,?)", (name, price, self.actor))
                product_id = cursor.lastrowid
            else:
                self.db.execute("BEGIN IMMEDIATE")
                self.require_owner(product_id)
                cursor = self.db.execute("UPDATE products SET name=?, price=? WHERE id=?", (name, price, product_id))
                if cursor.rowcount == 0:
                    abort(404, "Товар не найден")
            result = self.get(product_id)
            self.db.commit()
            return result
        except sqlite3.IntegrityError:
            self.db.rollback()
            abort(409, "Название уже занято")

    def delete(self, product_id):
        try:
            self.db.execute("BEGIN IMMEDIATE")
            self.require_owner(product_id)
            cursor = self.db.execute("DELETE FROM products WHERE id=?", (product_id,))
        except sqlite3.IntegrityError:
            self.db.rollback()
            abort(409, "Товар уже входит в заказ")
        if cursor.rowcount == 0:
            abort(404, "Товар не найден")
        self.db.commit()
