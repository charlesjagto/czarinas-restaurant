import os

# Development fallback only — real deployments must set SECRET_KEY in the
# environment. create_app() refuses to start in production without it.
_DEV_SECRET = "dev-only-not-for-production"


class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", _DEV_SECRET)
    SQLALCHEMY_DATABASE_URI = os.environ.get("DATABASE_URL", "sqlite:///database.db")
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    WTF_CSRF_ENABLED = True

    @staticmethod
    def is_dev_secret(app):
        return app.config["SECRET_KEY"] == _DEV_SECRET
