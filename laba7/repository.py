import sqlite3
from flask import abort


class ProductRepository:
    def __init__(self, db):
        self.db = db

    def all(self):
        return [dict(row) for row in self.db.execute("SELECT * FROM products ORDER BY id")]

    def get(self, product_id):
        row = self.db.execute("SELECT * FROM products WHERE id=?", (product_id,)).fetchone()
        if row is None:
            abort(404, "Товар не найден")
        return dict(row)

    def save(self, name, price, product_id=None):
        try:
            if product_id is None:
                cursor = self.db.execute("INSERT INTO products(name,price) VALUES (?,?)", (name, price))
                product_id = cursor.lastrowid
            else:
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
            cursor = self.db.execute("DELETE FROM products WHERE id=?", (product_id,))
        except sqlite3.IntegrityError:
            self.db.rollback()
            abort(409, "Товар уже входит в заказ")
        if cursor.rowcount == 0:
            abort(404, "Товар не найден")
        self.db.commit()
