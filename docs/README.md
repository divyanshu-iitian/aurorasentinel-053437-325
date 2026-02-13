import os
from flask import Flask, request, jsonify
from flask_cors import CORS
from core.engine import Engine
from api.routes import create_routes

app = Flask(__name__)
CORS(app)

engine = Engine()

@app.route('/api/disaster', methods=['POST'])
def handle_disaster():
    data = request.json
    response = engine.process_disaster(data)
    return jsonify(response), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)