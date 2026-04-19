from flask import Flask, request, jsonify
from flask_cors import CORS
import os

app = Flask(__name__)
CORS(app)

arts = []

@app.route('/arts', methods=['GET'])
def get_arts():
    return jsonify(arts)

@app.route('/arts', methods=['POST'])
def add_art():
    data = request.json
    arts.append(data)
    return jsonify({"status": "ok"})

@app.route('/arts/<int:index>', methods=['DELETE'])
def delete_art(index):
    if 0 <= index < len(arts):
        arts.pop(index)
    return jsonify({"status": "deleted"})

port = int(os.environ.get("PORT", 5000))
app.run(host="0.0.0.0", port=port)