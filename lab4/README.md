# Лабораторная работа 4. Слои приложения и SQLite

Проект — каталог электроники. routes.py принимает запрос, service.py проверяет данные, repository.py выполняет SQL. Путь к файлу базы задаётся через DATABASE.

## Запуск в PowerShell

Открой терминал в папке lab4.

```powershell
docker compose up --build
```

Адрес приложения — http://localhost:8000/products. Остановка — `docker compose down`.

## Демонстрация

Установи зависимости командой `python -m pip install -r requirements.txt` и выполни `python demo.py`. Скрипт отправляет запросы через тестовый клиент Flask и выводит ответы. Данные демонстрации хранятся во временной базе.

## Вопрос для защиты

Как работает DI? Обработчик передаёт экземпляр ProductRepository в конструктор ProductService. Сервис можно проверить с тестовой заменой репозитория.
