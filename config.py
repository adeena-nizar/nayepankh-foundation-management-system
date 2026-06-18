import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY', 'nayepankh_super_secret_session_key_2026')

    BASE_DIR = os.path.abspath(os.path.dirname(__file__))

    # Get database URL from Render
    raw_db_url = os.environ.get('DATABASE_URL')

    # Fix old postgres prefix issue
    if raw_db_url and raw_db_url.startswith('postgres://'):
        raw_db_url = raw_db_url.replace('postgres://', 'postgresql+psycopg2://', 1)

    SQLALCHEMY_DATABASE_URI = raw_db_url

    SQLALCHEMY_TRACK_MODIFICATIONS = False

    SESSION_COOKIE_SECURE = False
    SESSION_COOKIE_HTTPONLY = True
