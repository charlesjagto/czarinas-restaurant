import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY', 'devkey123')
    SQLALCHEMY_DATABASE_URI = 'sqlite:///database.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    WTF_CSRF_ENABLED = True