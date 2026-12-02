# Лабораторная работа 2. REST API каталога

Проект — каталог электроники. Товары хранятся в памяти процесса. Поля товара — название и целая цена в рублях.

## Запуск в PowerShell

Открой терминал в папке lab2.

```powershell
docker compose up --build
```

Адрес приложения — http://localhost:8000/products. Остановка — `docker compose down`.

## Демонстрация

Установи зависимости командой `python -m pip install -r requirements.txt` и выполни `python demo.py`. Скрипт отправляет запросы через тестовый клиент Flask и выводит ответы.
