# Лабораторная работа 1. Первый HTTP-сервер

Проект — каталог электроники. Сервер отвечает на запрос о состоянии.

## Запуск в PowerShell

Открой терминал в папке lab1.

```powershell
docker compose up --build
```

Адрес приложения — http://localhost:8000/health. Остановка — `docker compose down`.

## Демонстрация

Установи зависимости командой `python -m pip install -r requirements.txt` и выполни `python demo.py`. Скрипт отправляет запросы через тестовый клиент Flask и выводит ответы.
