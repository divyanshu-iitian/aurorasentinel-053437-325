# main.py
from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return {'message': 'Hello, AuroraSentinel!'}

def run_app():
    app.run(debug=True, host='0.0.0.0', port=5000)

if __name__ == '__main__':
    run_app()