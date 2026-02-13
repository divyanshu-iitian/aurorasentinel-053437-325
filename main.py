# main.py

from flask import Flask
from core.engine import create_engine
from config.config import load_config

def create_app():
    """
    Creates and returns a configured Flask application instance.
    
    Returns:
        Flask: A configured Flask application instance.
    """
    app = Flask(__name__)
    config = load_config()
    engine = create_engine(config)
    
    # Register routes and services
    from api.routes import register_routes
    from core.services import register_services
    
    register_routes(app)
    register_services(engine, app)
    
    return app

if __name__ == "__main__":
    app = create_app()
    try:
        app.run(host=app.config['HOST'], port=app.config['PORT'])
    except Exception as e:
        print(f"Failed to start the application: {e}")