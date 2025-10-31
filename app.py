
from flask import Flask, request, jsonify
import json, os

app = Flask(__name__)
DATA_FILE = "/data/messages.json"

os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)
if not os.path.exists(DATA_FILE):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump([], f, ensure_ascii=False)

def load_messages():
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def save_messages(messages):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(messages, f, indent=2, ensure_ascii=False)

@app.route("/messages", methods=["GET"])
def get_messages():
    return jsonify(load_messages()), 200

@app.route("/messages", methods=["POST"])
def add_message():
    try:
        data = request.get_json(force=True, silent=False)
    except Exception:
        return jsonify({"error": "Некорректный JSON"}), 400

    if not data or "text" not in data or not isinstance(data["text"], str) or not data["text"].strip():
        return jsonify({"error": "Поле 'text' (string) обязательно"}), 400

    messages = load_messages()
    new_item = {"id": len(messages) + 1, "text": data["text"].strip()}
    messages.append(new_item)
    save_messages(messages)
    return jsonify(new_item), 201

@app.errorhandler(404)
def not_found(_):
    return jsonify({"error": "Not found"}), 404

@app.errorhandler(405)
def method_not_allowed(_):
    return jsonify({"error": "Method not allowed"}), 405

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
