from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from config import config

db = SQLAlchemy()
login_manager = LoginManager()

# app/__init__.py

# ... (garder le début avec Flask, SQLAlchemy, etc.)

def create_app(config_name="default"):
    app = Flask(__name__)
    app.config.from_object(config[config_name])

    db.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = 'auth.login'

    # Blueprints
    # C'est ici que VS Code râle si les fichiers n'existent pas
    #from app.routes.main import main_bp
    from app.routes.auth import auth_bp
    #from app.routes.competences import comp_bp

    #app.register_blueprint(main_bp)
    app.register_blueprint(auth_bp, url_prefix="/auth")
    #app.register_blueprint(comp_bp, url_prefix="/competences")
    
    with app.app_context():
        db.create_all()
    from app.routes.main import main_bp
    app.register_blueprint(main_bp)
    return app