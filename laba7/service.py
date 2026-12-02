from flask import abort


class ProductService:
    def __init__(self, repository):
        self.repository = repository

    def save(self, data, product_id=None):
        if not isinstance(data, dict):
            abort(400, "Ожидается JSON-объект")
        name = data.get("name")
        price = data.get("price")
        if not isinstance(name, str) or not 1 <= len(name.strip()) <= 80:
            abort(422, "Название должно содержать от 1 до 80 символов")
        if type(price) is not int or not 1 <= price <= 10000000:
            abort(422, "Цена в рублях должна быть целым числом от 1 до 10000000")
        return self.repository.save(name.strip(), price, product_id)
