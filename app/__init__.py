from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
from flasgger import Swagger

db = SQLAlchemy()


def create_app():
    app = Flask(__name__)
    app.config.from_pyfile("../config.py")

    db.init_app(app)
    CORS(app)
    Swagger(app)

    from app.routes.esp import esp_bp
    from app.routes.tester import tester_bp
    from app.routes.gps import gps_bp
    from app.routes.environment import env_bp
    from app.routes.performance import performance_bp
    from app.routes.diagnostics import diagnostics_bp
    from app.routes.main import main_bp

    app.register_blueprint(esp_bp)
    app.register_blueprint(tester_bp)
    app.register_blueprint(gps_bp)
    app.register_blueprint(env_bp)
    app.register_blueprint(performance_bp)
    app.register_blueprint(diagnostics_bp)
    app.register_blueprint(main_bp)

    return app
