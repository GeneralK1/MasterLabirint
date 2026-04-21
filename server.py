import os
import uuid
from flask import Flask, request, send_file, jsonify, make_response
from master_maze import MasterMaze # Импортируем ваш класс из файла master_maze.py

app = Flask(__name__)

# Папка для временных файлов
TEMP_FOLDER = 'temp_pdfs'
if not os.path.exists(TEMP_FOLDER):
    os.makedirs(TEMP_FOLDER)

@app.route('/generate', methods=['POST'])
def generate_maze():
    try:
        # Получаем данные от фронтенда (JSON)
        data = request.json
        width = int(data.get('width', 20))
        height = int(data.get('height', 20))

        # Ограничения безопасности
        if not (5 <= width <= 50) or not (5 <= height <= 50):
            return jsonify({"error": "Размер должен быть от 5 до 50 метров"}), 400

        # Генерация уникального имени файла
        unique_id = str(uuid.uuid4())
        filename = f"maze_{unique_id}.pdf"
        filepath = os.path.join(TEMP_FOLDER, filename)

        # Создаем лабиринт
        maze = MasterMaze(width, height)
        maze.generate_maze()
        maze.create_entrance()
        maze.enforce_constraints()
        
        # Сохраняем PDF (используем наш метод, но передаем путь)
        # ВАЖНО: Убедитесь, что в классе MasterMaze метод draw_and_save_pdf принимает путь
        maze.draw_and_save_pdf(filepath)

        # Отправляем файл пользователю
        response = make_response(send_file(filepath, mimetype='application/pdf', as_attachment=True, download_name=f"Maze_{width}x{height}.pdf"))
        
        # Удаляем файл после отправки (опционально, можно настроить очистку по расписанию)
        # os.remove(filepath) 
        
        return response

    except Exception as e:
        print(f"Ошибка генерации: {e}")
        return jsonify({"error": "Произошла ошибка при генерации лабиринта"}), 500

if __name__ == '__main__':
    # Запуск сервера на порту 5000
    app.run(host='0.0.0.0', port=5000, debug=True)