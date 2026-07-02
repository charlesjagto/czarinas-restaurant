# app/__init__.py
from flask import Flask, request
from app.extensions import db, csrf
from app.routes.main import main_bp
from app.routes.contact import contact_bp
from app.routes.reservation import reservation_bp
from flask_migrate import Migrate  # ✅ Add this

migrate = Migrate()  # ✅ Initialize migrate object

def create_app():
    app = Flask(__name__)
    app.config.from_object('config.Config')

    # Initialize extensions
    db.init_app(app)
    csrf.init_app(app)
    migrate.init_app(app, db)  # ✅ This line is critical

    # Register blueprints
    app.register_blueprint(main_bp)
    app.register_blueprint(contact_bp)
    app.register_blueprint(reservation_bp)

    @app.after_request
    def add_header(response):
        """Add cache control for static files"""
        if response.cache_control.max_age is None and '/static/' in request.path:
            response.cache_control.max_age = 31536000  # 1 year
        return response

    return app
