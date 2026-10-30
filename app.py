# === ALICE STOPWATCH SKILL ===
# D:\CLOUDEEE\alice-stopwatch\app.py
# Yandex Dialogs навык - секундомер

from flask import Flask, request, jsonify
import time
from datetime import datetime

app = Flask(__name__)

# Хранилище активных секундомеров (user_id -> start_time)
stopwatches = {}

def get_elapsed_time(user_id):
    """Получить прошедшее время в секундах"""
    if user_id not in stopwatches:
        return 0
    return time.time() - stopwatches[user_id]

def format_time(seconds):
    """Форматировать время в читаемый вид"""
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    secs = int(seconds % 60)

    parts = []
    if hours > 0:
        parts.append(f"{hours} {'час' if hours == 1 else 'часа' if hours < 5 else 'часов'}")
    if minutes > 0:
        parts.append(f"{minutes} {'минуту' if minutes == 1 else 'минуты' if minutes < 5 else 'минут'}")
    if secs > 0 or len(parts) == 0:
        parts.append(f"{secs} {'секунду' if secs == 1 else 'секунды' if secs < 5 else 'секунд'}")

    return " ".join(parts)

@app.route('/webhook', methods=['POST'])
def webhook():
    """Обработчик запросов от Алисы"""
    req = request.json

    # Данные пользователя и сессии
    user_id = req['session']['user_id']
    command = req['request']['command'].lower()

    response_text = ""
    end_session = False

    # Приветствие при запуске навыка
    if req['session']['new']:
        response_text = "Секундомер готов. Скажи 'старт', чтобы начать отсчёт."

    # Команды секундомера
    elif 'старт' in command or 'запусти' in command or 'начать' in command:
        if user_id in stopwatches:
            response_text = "Секундомер уже запущен."
        else:
            stopwatches[user_id] = time.time()
            response_text = "Секундомер запущен!"

    elif 'стоп' in command or 'останови' in command or 'пауза' in command:
        if user_id not in stopwatches:
            response_text = "Секундомер ещё не был запущен."
        else:
            elapsed = get_elapsed_time(user_id)
            formatted = format_time(elapsed)
            del stopwatches[user_id]
            response_text = f"Секундомер остановлен. Прошло: {formatted}."

    elif 'сброс' in command or 'обнули' in command or 'заново' in command:
        if user_id in stopwatches:
            del stopwatches[user_id]
            response_text = "Секундомер сброшен."
        else:
            response_text = "Секундомер не был запущен."

    elif 'сколько' in command or 'время' in command or 'прошло' in command:
        if user_id not in stopwatches:
            response_text = "Секундомер не запущен. Скажи 'старт', чтобы начать."
        else:
            elapsed = get_elapsed_time(user_id)
            formatted = format_time(elapsed)
            response_text = f"Прошло: {formatted}."

    elif 'выход' in command or 'закрой' in command or 'хватит' in command:
        if user_id in stopwatches:
            elapsed = get_elapsed_time(user_id)
            formatted = format_time(elapsed)
            response_text = f"Секундомер остановлен. Итого: {formatted}. До встречи!"
            del stopwatches[user_id]
        else:
            response_text = "До встречи!"
        end_session = True

    elif 'помощь' in command or 'что умеешь' in command or 'команды' in command:
        response_text = """Я умею:
- Старт - запустить секундомер
- Стоп - остановить
- Сброс - обнулить
- Сколько прошло - узнать время
- Выход - закрыть навык"""

    else:
        response_text = "Не понял команду. Скажи 'помощь', чтобы узнать что я умею."

    # Формируем ответ для Алисы
    response = {
        'response': {
            'text': response_text,
            'end_session': end_session
        },
        'version': '1.0'
    }

    return jsonify(response)

@app.route('/health', methods=['GET'])
def health():
    """Health check для хостинга"""
    return jsonify({'status': 'ok', 'active_stopwatches': len(stopwatches)})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
