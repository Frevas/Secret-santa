from flask import Flask, request, jsonify, render_template
import json
import random
import os

app = Flask(__name__)

DB_FILE = 'santa_data.json'


def init_db():
    if not os.path.exists(DB_FILE):
        default_data = {
            "participants": [
                "Иван Иванов",
                "Мария Петрова",
                "Алексей Сидоров",
                "Елена Смирнова",
                "Петр Кузнецов",
                "Ольга Васнецова"
            ],
            "assignments": {},
            "already_chosen": []  # Новое поле: кто уже выбирал
        }
        with open(DB_FILE, 'w', encoding='utf-8') as f:
            json.dump(default_data, f, ensure_ascii=False, indent=2)


def load_db():
    init_db()
    with open(DB_FILE, 'r', encoding='utf-8') as f:
        return json.load(f)


def save_db(data):
    with open(DB_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/api/participants')
def get_participants():
    db = load_db()
    # Возвращаем только тех, кто еще не выбирал
    available = [p for p in db["participants"] if p not in db["already_chosen"]]
    return jsonify(available)


@app.route('/api/choose', methods=['POST'])
def choose_santa():
    db = load_db()
    data = request.json
    name = data.get('name')

    if not name or name not in db["participants"]:
        return jsonify({"error": "Имя не найдено"}), 400

    # Если уже выбирал
    if name in db["already_chosen"]:
        return jsonify({
            "already_chosen": True,
            "recipient": db["assignments"].get(name, "неизвестно")
        })

    # Доступные получатели: все кроме себя и уже выбранных как получатели
    available = [p for p in db["participants"]
                 if p != name and p not in db["assignments"].values()]

    if not available:
        return jsonify({"error": "Нет доступных получателей"}), 400

    # Случайный выбор
    recipient = random.choice(available)

    # Сохраняем назначение
    db["assignments"][name] = recipient
    db["already_chosen"].append(name)  # Добавляем в список выбравших
    save_db(db)

    return jsonify({
        "success": True,
        "recipient": recipient
    })


@app.route('/api/status')
def get_status():
    db = load_db()
    return jsonify({
        "total": len(db["participants"]),
        "chosen": len(db["already_chosen"]),
        "remaining": len(db["participants"]) - len(db["already_chosen"])
    })


@app.route('/api/reset', methods=['POST'])
def reset_game():
    db = load_db()
    data = request.json
    password = data.get('password')

    HOST_PASSWORD = "102938475652"

    if password != HOST_PASSWORD:
        return jsonify({"error": "Неверный пароль"}), 403

    # Сброс БД
    db["assignments"] = {}
    db["already_chosen"] = []
    save_db(db)

    return jsonify({"success": True})


@app.route('/api/test')
def test():
    return jsonify({"status": "ok", "message": "Сервер работает!"})


if __name__ == '__main__':
    print("=" * 50)
    print("🎅 Сервер Тайного Санты запускается...")
    print("http://localhost:5000/")
    print("=" * 50)

    init_db()
    app.run(host='0.0.0.0', port=5000, debug=True)