# Лабораторная работа 5. Автоматическое тестирование

Проект — каталог электроники. В tests/test_products.py собраны модульные и интеграционные проверки. Каждый интеграционный тест получает отдельную базу.

## Запуск в PowerShell

Открой терминал в папке lab5.

```powershell
docker compose up --build
```

Адрес приложения — http://localhost:8000/products. Остановка — `docker compose down`.

## Тесты и покрытие

```powershell
python -m pip install -r requirements-dev.txt
python -m coverage run --source=service,repository,routes -m unittest discover -s tests -v
python -m coverage report -m
```

## Демонстрация

Установи зависимости командой `python -m pip install -r requirements.txt` и выполни `python demo.py`. Скрипт отправляет запросы через тестовый клиент Flask и выводит ответы. Данные демонстрации хранятся во временной базе.

## Вопрос для защиты

Что проверяет mock? Что сервис передаёт очищенные данные репозиторию. Интеграционный тест проводит запрос через Flask до временной базы SQLite.
