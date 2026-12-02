import unittest
from tempfile import TemporaryDirectory
from pathlib import Path
from unittest.mock import Mock
from werkzeug.exceptions import UnprocessableEntity
from app.main import create_app
from app.service import ProductService


class ServiceTests(unittest.TestCase):
    def test_trims_name(self):
        repo = Mock()
        ProductService(repo).save({"name": "  USB  ", "price": 1})
        repo.save.assert_called_once_with("USB", 1, None)

    def test_invalid_prices_never_reach_repository(self):
        for price in [0, -1, True, 10000001, "12"]:
            with self.subTest(price=price):
                repo = Mock()
                with self.assertRaises(UnprocessableEntity):
                    ProductService(repo).save({"name": "USB", "price": price})
                repo.save.assert_not_called()


class ApiTests(unittest.TestCase):
    def setUp(self):
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.client = create_app(str(Path(folder.name) / "test.db")).test_client()

        login = {"login": "tester", "password": "test-password"}
        self.client.post("/auth/register", json=login)
        self.client.post("/auth/login", json=login)

    def test_lifecycle(self):
        payload = {"name": "USB", "price": 10000000}
        result = self.client.post("/products", json=payload)
        self.assertEqual(result.status_code, 201)
        path = result.headers["Location"]
        self.assertEqual(self.client.get(path).json["price"], payload["price"])
        self.assertEqual(self.client.post("/products", json=payload).status_code, 409)
        self.assertEqual(self.client.put(path, json={**payload, "price": 1}).json["price"], 1)
        self.assertEqual(len(self.client.get("/products").json), 1)
        self.assertEqual(self.client.delete(path).status_code, 204)
        self.assertEqual(self.client.get(path).status_code, 404)

    def test_invalid_input(self):
        for data in [{"name": " ", "price": 1}, {"name": "x"*81, "price": 1}, {}]:
            self.assertEqual(self.client.post("/products", json=data).status_code, 422)
        self.assertEqual(self.client.post("/products", json=[]).status_code, 400)
