from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_jwt_extended import JWTManager
from .config import Config

db = SQLAlchemy()
migrate = Migrate()
jwt = JWTManager()

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    db.init_app(app)
    migrate.init_app(app, db)
    jwt.init_app(app)

    from app.api import auth
    app.register_blueprint(auth.auth_bp, url_prefix='/api/auth')

    # Additional blueprints will be registered here as we build modules
    # from app.api import students, attendance, etc.
    # app.register_blueprint(students.bp, url_prefix='/api/students')

    @app.route('/')
    def index():
        return {'message': 'School Information System API'}

    @app.route('/health')
    def health():
        return {'status': 'healthy'}

    return app