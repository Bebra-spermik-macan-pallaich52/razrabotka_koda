# API «Клиенты и тарифы»

Практическая работа по разработке кода. FastAPI, SQLModel, Pydantic, PostgreSQL через psycopg, JWT и Argon2.

## Запуск

Нужен Python 3.10 или новее. Выполняйте команды из папки выбранной версии.

```bash
python -m venv .venv
```

Активация в Windows PowerShell — `.venv\Scripts\Activate.ps1`. В Linux и macOS — `source .venv/bin/activate`.

```bash
python -m pip install -r requirements.txt
```

Для запуска с SQLite достаточно установить зависимости. База `telecom.db` и локальный ключ JWT `.secret_key` создаются автоматически. Запускайте команды из папки `v4`.

Для PostgreSQL создайте пустую базу, скопируйте `.env.example` в `.env` и укажите `DATABASE_URL=postgresql+psycopg://postgres:пароль@localhost:5432/telecom`. Сгенерируйте значение для `SECRET_KEY` командой `python -c "import secrets; print(secrets.token_urlsafe(32))"`.

```bash
python -m app.core.create_user admin admin_anna "Анна Смирнова"
python -m app.core.create_user manager manager_ivan "Иван Иванов"
python -m uvicorn app.main:app --reload
```

Команда создания сотрудника запрашивает пароль. После запуска откройте [Swagger UI](http://localhost:8000/api/v1/docs).

## Авторизация

1. Выполните `POST /auth/login` в Swagger. В JSON укажите `username` и `password` созданного сотрудника.
2. Скопируйте `access_token` из ответа. Нажмите **Authorize** и вставьте токен без слова `Bearer`.
3. Проверьте вход через `GET /auth/me`. Токен действует 30 минут.

Гостю доступны список тарифов и общая статистика. Менеджер работает с клиентами и просматривает статистику по тарифам. Менеджер и администратор могут удалять клиентов по пункту 3.9 задания. Создавать, редактировать и удалять тарифы может администратор. При удалении тарифа клиенты сохраняются, а их привязка к этому тарифу снимается.

`GET /clients/search/phone` принимает полный номер или его начало, например `+7`. В URL, собранном вручную, плюс в параметре запроса пишется как `%2B`. При подключении тарифа через `PATCH /clients/tarif` передайте `phone` и `id_tarif` как параметры запроса.

## Тестирование

```bash
python -m pytest -q
```

Тесты используют отдельную базу SQLite в памяти.
