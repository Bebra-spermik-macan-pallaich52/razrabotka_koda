Четыре варианта Python-клиента ОСАГО.

Запуск из папки выбранного варианта в PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
$env:OSAGO_USERNAME = "ваш логин"
$env:OSAGO_PASSWORD = "ваш пароль"
.\.venv\Scripts\python.exe main.py
```

main.py выполняет авторизацию и GET списка договоров. Остальные методы находятся в services/.
