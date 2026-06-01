from flask import Flask, jsonify, request

app = Flask(__name__)

# Shuru me 1 task list me hai
tasks = [
    {"id": 1, "task": "Learn Flask API"},
    {"id": 2, "task": "Get Python Job"}
]

@app.route('/')
def home():
    return "<h1>Hello Bhai! My ToDo API is Running</h1>"

@app.route('/tasks', methods=['GET'])
def get_tasks():
    return jsonify({"tasks": tasks})

@app.route('/tasks', methods=['POST'])
def add_task():
    new_task = request.get_json()
    new_task["id"] = len(tasks) + 1
    tasks.append(new_task)
    return jsonify({"message": "Task added!", "task": new_task}), 201

if __name__ == '__main__':
    app.run(debug=True, port=5000)