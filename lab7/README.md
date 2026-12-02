# Лабораторная работа 7. Транзакции и индексы

Проект — каталог электроники. Цена заказа фиксируется при покупке. Пара покупатель/ключ уникальна. Повтор с другим товаром получает 409.

## Запуск в PowerShell

Открой терминал в папке lab7.

```powershell
$env:SECRET_KEY = python -c "import secrets; print(secrets.token_hex(32))"
docker compose up --build
```

Адрес приложения — http://localhost:8000/products. Остановка — `docker compose down`.

## Демонстрация

Установи зависимости командой `python -m pip install -r requirements.txt` и выполни `python demo.py`. Скрипт отправляет запросы через тестовый клиент Flask и выводит ответы. Данные демонстрации хранятся во временной базе.
