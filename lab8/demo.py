from tempfile import TemporaryDirectory
from pathlib import Path
from app.main import create_app
import os
import secrets
os.environ.setdefault("SECRET_KEY", secrets.token_hex(32))


def run(app):
    client = app.test_client()

    def check(method, path, expected, **kwargs):
        response = client.open(path, method=method, **kwargs)
        print(method, path, response.status_code, response.get_json(silent=True))
        assert response.status_code == expected

    check("POST", "/auth/register", 201, json={"login": "student", "password": "demo-pass-123"})
    check("POST", "/auth/login", 200, json={"login": "student", "password": "demo-pass-123"})
    check("PUT", "/profiles/1", 200, json={"city": "Калининград"})
    check("PUT", "/profiles/2", 403, json={"city": "Москва"})
    product = {"name": "Монитор", "price": 18000}
    check("POST", "/products", 201, json=product)
    check("GET", "/products/1", 200)
    check("PUT", "/products/1", 200, json={**product, "price": 17500})
    check("POST", "/products", 409, json=product)
    check("PUT", "/products/1", 422, json={**product, "price": 0})
    options = {"json": {"product": 1}, "headers": {"Idempotency-Key": "order-01"}}
    check("POST", "/orders", 201, **options)
    check("POST", "/orders", 200, **options)
    check("GET", "/orders", 200)
    with app.app_context():
        from app.db import database
        from app.orders import LIST_SQL
        for row in database().execute("EXPLAIN QUERY PLAN " + LIST_SQL, (1,)):
            print(row["detail"])
    check("DELETE", "/products/1", 409)
    check("POST", "/orders", 409, json={"product": 1}, headers={"Idempotency-Key": "order-02"})
    check("DELETE", "/orders/1", 204)
    check("DELETE", "/products/1", 204)
    check("POST", "/auth/logout", 204)
    check("GET", "/profiles/1", 401)
    check("POST", "/products", 401, json=product)
    check("POST", "/products", 403, json=product, headers={"Origin": "https://example.org"})


if __name__ == "__main__":
    with TemporaryDirectory() as folder:
        run(create_app(str(Path(folder) / "demo.db")))
