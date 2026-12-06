from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
# Разрешаем сайту обращаться к серверу (чтобы не было ошибки CORS)
CORS(app) 

# Создаем тестовую базу данных в памяти
applications = []

# Тестовый маршрут (главная страница сервера)
@app.route('/')
def home():
    return "Сервер DropFrag успешно запущен!"

# Маршрут для получения заявок (GET запрос)
@app.route('/api/applications', methods=['GET'])
def get_applications():
    return jsonify(applications)

# Маршрут для создания новой заявки (POST запрос)
@app.route('/api/applications', methods=['POST'])
def add_application():
    data = request.json
    # Если данных нет, выдаем ошибку
    if not data or not data.get('name'):
        return jsonify({"error": "Введите название лота"}), 400
    
    new_app = {
        "id": len(applications) + 1,
        "user": data.get('user', 'Аноним'),
        "type": data.get('type', 'usernames'),
        "name": data.get('name'),
        "reason": data.get('reason', 'Без комментария')
    }
    
    applications.append(new_app)
    print(f"📩 Новая заявка от {new_app['user']} на {new_app['name']}")
    
    return jsonify({"success": True, "application": new_app}), 201

if __name__ == '__main__':
    # Запускаем сервер на порту 5000
    app.run(debug=True, port=5000)