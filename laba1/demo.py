from app import app


def run(app):
    client = app.test_client()

    def check(method, path, expected, **kwargs):
        response = client.open(path, method=method, **kwargs)
        print(method, path, response.status_code, response.get_json(silent=True))
        assert response.status_code == expected

    check("GET", "/health", 200)


if __name__ == "__main__":
    run(app)
