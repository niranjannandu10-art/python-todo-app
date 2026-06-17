from flask import Flask, jsonify, send_from_directory

app = Flask(__name__)

tasks = [{"task": "Learn Docker", "completed": False}]

@app.route('/')
def home():
    # Serve the index.html file from the current directory
    return send_from_directory('.', 'index.html')

@app.route('/tasks', methods=['GET'])
def get_tasks():
    return jsonify(tasks)

if __name__ == '__main__':
    app.run(debug=True)
