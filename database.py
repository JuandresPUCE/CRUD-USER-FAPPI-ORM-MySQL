# database.py

from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker, declarative_base

# Credenciales MySQL
MYSQL_USER = "root"
MYSQL_PASSWORD = "admin"
MYSQL_HOST = "localhost"
MYSQL_PORT = 3306
MYSQL_DB = "bd_py_mysql"

# URL de conexión a MySQL (sin especificar base de datos)
MYSQL_URL = f"mysql+pymysql://{MYSQL_USER}:{MYSQL_PASSWORD}@{MYSQL_HOST}:{MYSQL_PORT}"

# URL final de conexión a la base de datos específica
DATABASE_URL = f"{MYSQL_URL}/{MYSQL_DB}"

# Crear el motor de SQLAlchemy
engine = create_engine(
    DATABASE_URL,
    echo=True  # logs SQL (útil en desarrollo)
)

# Crear la base de datos si no existe
def create_database():
    """Crea la base de datos si no existe"""
    try:
        # Conectar sin especificar la base de datos
        temp_engine = create_engine(MYSQL_URL)
        with temp_engine.connect() as conn:
            conn.execute(text(f"CREATE DATABASE IF NOT EXISTS {MYSQL_DB}"))
            conn.commit()
        temp_engine.dispose()
    except Exception as e:
        print(f"Error al crear la base de datos: {e}")

# Crear la sesión de SQLAlchemy
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)
# Base para modelos SQLAlchemy
Base = declarative_base()

# Dependency para FastAPI
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()