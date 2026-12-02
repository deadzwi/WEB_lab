from flask import Blueprint, request, url_for
from app.auth import current_user
from app.db import database
from app.repository import ProductRepository
from app.service import ProductService

products = Blueprint("products", __name__, url_prefix="/products")


@products.get("")
def listing():
    return ProductRepository(database()).all()


@products.get("/<int:product_id>")
def detail(product_id):
    return ProductRepository(database()).get(product_id)


@products.post("")
def create():
    result = ProductService(ProductRepository(database(), current_user())).save(request.get_json())
    return result, 201, {"Location": url_for("products.detail", product_id=result["id"])}


@products.put("/<int:product_id>")
def update(product_id):
    return ProductService(ProductRepository(database(), current_user())).save(request.get_json(), product_id)


@products.delete("/<int:product_id>")
def delete(product_id):
    ProductRepository(database(), current_user()).delete(product_id)
    return "", 204
