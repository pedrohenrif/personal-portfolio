# portfolio/__init__.py

from flask import Flask

def create_app():
    """
    Cria e configura uma instância da aplicação Flask.
    """
    app = Flask(__name__)

    with app.app_context():
        from .main import routes
        app.register_blueprint(routes.main_bp)

    return app