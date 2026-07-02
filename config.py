import os

from dotenv import load_dotenv

load_dotenv()  # reads .env so `python run.py` and `flask ...` behave the same

# Development fallback only — real deployments must set SECRET_KEY in the
# environment. create_app() refuses to start in production without it.
_DEV_SECRET = "dev-only-not-for-production"


class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", _DEV_SECRET)
    SQLALCHEMY_DATABASE_URI = os.environ.get("DATABASE_URL", "sqlite:///database.db")
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    WTF_CSRF_ENABLED = True

    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"
    SESSION_COOKIE_SECURE = os.environ.get("APP_ENV") == "production"

    # Admin dashboard login; /admin stays disabled until this is set.
    ADMIN_PASSWORD = os.environ.get("ADMIN_PASSWORD")

    # Outgoing notification mail; notifications are skipped until MAIL_SERVER
    # is configured. MAIL_TO defaults to the restaurant address in app/restaurant.py.
    MAIL_SERVER = os.environ.get("MAIL_SERVER")
    MAIL_PORT = int(os.environ.get("MAIL_PORT", "587"))
    MAIL_USERNAME = os.environ.get("MAIL_USERNAME")
    MAIL_PASSWORD = os.environ.get("MAIL_PASSWORD")
    MAIL_FROM = os.environ.get("MAIL_FROM")
    MAIL_TO = os.environ.get("MAIL_TO")

    @staticmethod
    def is_dev_secret(app):
        return app.config["SECRET_KEY"] == _DEV_SECRET
