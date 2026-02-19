import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'you-will-never-guess-key-asset-system'
    
    # Database Configuration
    # Ensure you have created the database 'asset_management' in MySQL
    # Update username and password as per your local MySQL setup
    DB_USERNAME = os.environ.get('asset_user') or 'root'
    DB_PASSWORD = os.environ.get('asset123') or 'simple'
    DB_HOST = os.environ.get('127.0.0.1') or 'localhost'
    DB_NAME = 'asset_management'
    
    SQLALCHEMY_DATABASE_URI = f"mysql+pymysql://{DB_USERNAME}:{DB_PASSWORD}@{DB_HOST}/{DB_NAME}"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # Uploads
    UPLOAD_FOLDER = os.path.join(os.path.abspath(os.path.dirname(__file__)), 'static/uploads')
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB max upload size
