import os
from flask import Flask # type: ignore
from flask_cors import CORS # type: ignore
from flask_jwt_extended import JWTManager # type: ignore
from dotenv import load_dotenv # type: ignore

from models import init_db
from api import init_routes
from api_auth_utils import limiter

load_dotenv()

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

app = Flask(__name__,
            static_folder=os.path.join(BASE_DIR, '..', 'frontend'),
            static_url_path='',
            template_folder=os.path.join(BASE_DIR, '..', 'frontend'))

_default_origins = "http://localhost:5173,http://127.0.0.1:5173"
allowed_origins = [
    origin.strip()
    for origin in os.environ.get("ALLOWED_ORIGINS", _default_origins).split(",")
    if origin.strip()
]

CORS(app, resources={r"/api/*": {"origins": allowed_origins}})

DEBUG = os.environ.get("FLASK_DEBUG", "false").strip().lower() in ("1", "true", "yes", "on")

database_url = os.environ.get("DATABASE_URL", "").strip()
if not database_url:
    raise RuntimeError("DATABASE_URL is required. Set it in backend/.env or the deployment environment.")

if database_url.startswith("postgres://"):
    database_url = "postgresql+psycopg://" + database_url[len("postgres://"):]
elif database_url.startswith("postgresql://"):
    database_url = "postgresql+psycopg://" + database_url[len("postgresql://"):]
elif not database_url.startswith("postgresql+psycopg://"):
    if os.environ.get("CIVICDESK_TESTING") != "1" or not database_url.startswith("sqlite://"):
        raise RuntimeError("DATABASE_URL must use PostgreSQL with the psycopg driver.")

jwt_secret_key = os.environ.get("JWT_SECRET_KEY", "").strip()
if not jwt_secret_key:
    raise RuntimeError("JWT_SECRET_KEY is required. Set it in backend/.env or the deployment environment.")

app.config["SQLALCHEMY_DATABASE_URI"] = database_url
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.config["JWT_SECRET_KEY"] = jwt_secret_key
app.config["UPLOAD_FOLDER"] = os.environ.get("UPLOAD_FOLDER") or os.path.join(BASE_DIR, "Uploads")
app.config["DEBUG"] = DEBUG
app.config["RATELIMIT_STORAGE_URI"] = os.environ.get("RATELIMIT_STORAGE_URI", "memory://")
app.config["RATELIMIT_DEFAULT"] = "300 per hour"

jwt = JWTManager(app)
limiter.init_app(app)

admin_config = {
    "name": os.getenv("ADMIN_NAME"),
    "email": os.getenv("ADMIN_EMAIL"),
    "phone": os.getenv("ADMIN_PHONE"),
    "password": os.getenv("ADMIN_PASSWORD"),
}

init_db(app, admin_config)
init_routes(app)

if __name__ == '__main__':
    app.run(debug=DEBUG)