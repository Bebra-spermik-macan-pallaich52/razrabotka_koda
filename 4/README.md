# Практическая работа № 4

Сценарий обращается к API страхования. Он создаёт водителя, собственника, страхователя, автомобиль и объект страхования, затем запрашивает расчёт договора.

## Запуск в PowerShell

Выполните из папки `4` с Python 3.10 или новее.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
$env:AGENTAPP_USERNAME = "ваш логин"
$env:AGENTAPP_PASSWORD = "ваш пароль"
.\.venv\Scripts\python.exe main.py
```

Данные в `main.py` приведены для примера. Перед запуском подставьте данные объектов и актуальные даты для своего тестового сценария.
