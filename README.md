# Каталог электроники · Лабораторные работы 1–8

Единое приложение на Python, Flask и SQLite. Посетитель просматривает каталог. После входа пользователь может добавить товар, оформить заказ и изменить свой профиль.

```sh
cd labs
docker compose up --build -d
```

Открой [каталог](https://localhost:8443/) или [Swagger UI](https://localhost:8443/docs/). Для проверки на защите используй [сценарий с запросами и ожидаемыми ответами](labs/README.md).

| Работа | Что показать |
|---|---|
| 1. HTTP и Docker | GET /health, [сборка](labs/Dockerfile) и [запуск сервисов](labs/compose.yaml) |
| 2. REST и OpenAPI | Создание, чтение, изменение и удаление товара через [API](labs/app/openapi.json) |
| 3. Валидация | [Проверки названия и цены](labs/app/service.py), ошибки 422 и 409 |
| 4. Архитектура | [Обработчик](labs/app/routes.py) передаёт репозиторий в сервис, [репозиторий](labs/app/repository.py) выполняет SQL |
| 5. Тесты | [Модульные тесты с mock и проверки HTTP с временной БД](labs/tests/test_products.py) |
| 6. Состояние пользователя | [Регистрация, вход, выход и профиль](labs/app/auth.py), [миграции](labs/app/migrations) |
| 7. Транзакции | [Оформление заказа и обработка повторов](labs/app/orders.py), [сравнение планов запроса](labs/show_index.py) |
| 8. Безопасность | [HTTPS и раздача статики](labs/nginx), [CORS](labs/app/security.py), проверка владельца при изменении профиля |

[План лабораторных работ преподавателя](https://github.com/lexforfree/web_prog/blob/main/lab_plan.md)
