from flask import Flask

app = Flask(__name__)


@app.get("/health")
def health():
    return {"status": "ok", "service": "electronics"}

from itertools import count
from threading import RLock
from flask import abort, request, url_for

items = {}
ids = count(1)
lock = RLock()


@app.get("/products")
def listing():
    with lock:
        return list(items.values())


@app.get("/products/<int:product_id>")
def detail(product_id):
    with lock:
        if product_id not in items:
            abort(404, "Товар не найден")
        return items[product_id]


def save(product_id=None):
    data = request.get_json()
    if not isinstance(data, dict):
        abort(400, "Ожидается объект")
    name, price = data.get("name"), data.get("price")
    if not isinstance(name, str) or type(price) is not int:
        abort(422, "Ожидаются строка name и целое число price")
    with lock:
        if product_id is not None:
            detail(product_id)

        if product_id is None:
            product_id = next(ids)
        result = {"id": product_id, "name": name, "price": price}
        items[product_id] = result
        return result


@app.post("/products")
def create():
    result = save()
    return result, 201, {"Location": url_for("detail", product_id=result["id"])}


@app.put("/products/<int:product_id>")
def update(product_id):
    return save(product_id)


@app.delete("/products/<int:product_id>")
def delete(product_id):
    with lock:
        detail(product_id)
        del items[product_id]
    return "", 204
