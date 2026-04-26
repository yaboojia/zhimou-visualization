import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

# Database - use SQLite for development, MySQL for production
DATABASE_URL = os.environ.get('DATABASE_URL', f'sqlite:///{os.path.join(BASE_DIR, "data", "zhimou.db")}')

# Flask
SECRET_KEY = os.environ.get('SECRET_KEY', 'zhimou-secret-key-2026')
DEBUG = os.environ.get('DEBUG', 'True') == 'True'
HOST = os.environ.get('HOST', '0.0.0.0')
PORT = int(os.environ.get('PORT', 5000))

# MySQL config (for production)
MYSQL_CONFIG = {
    'host': os.environ.get('MYSQL_HOST', 'localhost'),
    'port': int(os.environ.get('MYSQL_PORT', 3306)),
    'user': os.environ.get('MYSQL_USER', 'admin'),
    'password': os.environ.get('MYSQL_PASSWORD', 'zhimou2026'),
    'database': os.environ.get('MYSQL_DATABASE', 'zhimou_shop'),
    'charset': 'utf8mb4',
}

# Data config
DATA_DIR = os.path.join(BASE_DIR, 'data', 'sample')
