import os
from datetime import date

from flask import Flask, render_template, request

from app.extensions import db, csrf
from flask_migrate import Migrate

migrate = Migrate()


def create_app(config_overrides=None):
    app = Flask(__name__)
    app.config.from_object("config.Config")
    if config_overrides:
        app.config.update(config_overrides)

    from config import Config

    if Config.is_dev_secret(app):
        if os.environ.get("APP_ENV") == "production":
            raise RuntimeError(
                "SECRET_KEY is not set. Set the SECRET_KEY environment "
                "variable before running in production."
            )
        app.logger.warning(
            "Using the development SECRET_KEY. Set SECRET_KEY (and "
            "APP_ENV=production) before deploying."
        )

    db.init_app(app)
    csrf.init_app(app)
    migrate.init_app(app, db)

    from app.routes.main import main_bp
    from app.routes.contact import contact_bp
    from app.routes.reservation import reservation_bp
    from app.routes.admin import admin_bp

    app.register_blueprint(main_bp)
    app.register_blueprint(contact_bp)
    app.register_blueprint(reservation_bp)
    app.register_blueprint(admin_bp)

    from app.restaurant import RESTAURANT

    @app.context_processor
    def inject_globals():
        return {"current_year": date.today().year, "restaurant": RESTAURANT}

    @app.errorhandler(404)
    def page_not_found(error):
        return render_template(
            "error.html",
            code=404,
            heading="Page Not Found",
            message="The page you're looking for isn't on our menu. "
                    "It may have been moved or never existed.",
        ), 404

    @app.errorhandler(500)
    def internal_error(error):
        db.session.rollback()
        return render_template(
            "error.html",
            code=500,
            heading="Something Went Wrong",
            message="We hit a snag in the kitchen. Please try again in a moment.",
        ), 500

    @app.cli.command("reservations")
    def list_reservations():
        """Print upcoming reservations (usage: flask reservations)."""
        from app.models import Reservation

        upcoming = (
            Reservation.query.filter(Reservation.date >= date.today())
            .order_by(Reservation.date, Reservation.time)
            .all()
        )
        if not upcoming:
            print("No upcoming reservations.")
        for r in upcoming:
            note = f" — {r.message}" if r.message else ""
            print(f"{r.date} {r.time:%H:%M}  {r.guests:>2} guests  "
                  f"{r.name}  {r.phone}{note}")

    @app.cli.command("messages")
    def list_messages():
        """Print the latest contact messages (usage: flask messages)."""
        from app.models import Contact

        for m in Contact.query.order_by(Contact.id.desc()).limit(20).all():
            print(f"#{m.id} {m.name} <{m.email}> — {m.subject}: {m.message}")

    @app.after_request
    def add_headers(response):
        if response.cache_control.max_age is None and "/static/" in request.path:
            response.cache_control.max_age = 31536000  # 1 year
            return response

        response.headers.setdefault(
            "Content-Security-Policy",
            "default-src 'self'; "
            "script-src 'self' https://cdn.jsdelivr.net; "
            "style-src 'self' https://cdn.jsdelivr.net https://fonts.googleapis.com 'unsafe-inline'; "
            "font-src https://fonts.gstatic.com; "
            "img-src 'self' data:; "
            "frame-src https://www.google.com; "
            "base-uri 'self'; form-action 'self'; object-src 'none'; "
            "frame-ancestors 'self'",
        )
        response.headers.setdefault("X-Content-Type-Options", "nosniff")
        response.headers.setdefault("Referrer-Policy", "strict-origin-when-cross-origin")
        response.headers.setdefault("X-Frame-Options", "SAMEORIGIN")
        return response

    return app
