import json
import os

DB_FILE = 'santa_data.json'


def create_or_fix_db():
    """Создает новую БД или исправляет существующую"""

    participants = [
        "Иван Иванов",
        "Мария Петрова",
        "Алексей Сидоров",
        "Елена Смирнова",
        "Петр Кузнецов",
        "Ольга Васнецова"
    ]

    if os.path.exists(DB_FILE):
        # Исправляем существующую БД
        with open(DB_FILE, 'r', encoding='utf-8') as f:
            data = json.load(f)

        # Сохраняем существующих участников если они есть
        if 'participants' in data and data['participants']:
            participants = data['participants']

        # Создаем новую структуру с правильными ключами
        new_data = {
            "participants": participants,
            "assignments": {},
            "already_chosen": []
        }

        print("✅ Существующая БД исправлена")
    else:
        # Создаем новую БД
        new_data = {
            "participants": participants,
            "assignments": {},
            "already_chosen": []
        }

        print("✅ Новая БД создана")

    # Сохраняем файл
    with open(DB_FILE, 'w', encoding='utf-8') as f:
        json.dump(new_data, f, ensure_ascii=False, indent=2)

    print(f"📁 Файл: {DB_FILE}")
    print(f"👥 Участники: {len(new_data['participants'])} человек")
    print("🎯 Игра готова к запуску!")


if __name__ == '__main__':
    create_or_fix_db()