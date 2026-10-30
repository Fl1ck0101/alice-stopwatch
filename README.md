# ALICE STOPWATCH SKILL

Навык секундомера для Яндекс.Алисы

## Команды:
- "Старт" / "Запусти" - запустить секундомер
- "Стоп" / "Останови" - остановить секундомер
- "Сброс" / "Обнули" - сбросить секундомер
- "Сколько прошло" / "Время" - узнать прошедшее время
- "Помощь" - список команд
- "Выход" - закрыть навык

## Использование:
1. "Алиса, запусти секундомер"
2. "Старт"
3. "Сколько прошло?"
4. "Стоп"

## Деплой:

### Render.com:
1. Создай новый Web Service
2. Подключи GitHub репозиторий
3. Build Command: `pip install -r requirements.txt`
4. Start Command: `gunicorn app:app`
5. Скопируй URL (например: https://alice-stopwatch.onrender.com)

### Railway.app:
1. New Project → Deploy from GitHub
2. Автоматически определит Python app
3. Скопируй URL

### Регистрация в Yandex Dialogs:
1. Зайди на https://dialogs.yandex.ru/developer
2. Создай навык → "Webhook"
3. Webhook URL: `https://твой-домен.com/webhook`
4. Название: "Секундомер"
5. Активационная фраза: "секундомер"
6. Сохрани и протестируй в консоли

## Тестирование локально:
```bash
pip install -r requirements.txt
python app.py
```

Сервер запустится на http://localhost:5000

Отправь POST запрос на /webhook для теста:
```bash
curl -X POST http://localhost:5000/webhook \
  -H "Content-Type: application/json" \
  -d '{
    "request": {"command": "старт"},
    "session": {"new": false, "user_id": "test"},
    "version": "1.0"
  }'
```
