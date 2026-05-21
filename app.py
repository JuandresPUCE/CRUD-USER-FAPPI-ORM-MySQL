# app.py

from fastapi import FastAPI
from routers import router
from database import engine, Base, create_database

# Crear la app
app = FastAPI(title="API CRUD de usuarios")

# Evento de inicio (mejor que ejecutar create_all directamente)
@app.on_event("startup")
def startup():
    create_database()  # Crear base de datos si no existe
    Base.metadata.create_all(bind=engine)  # Crear tablas

# Incluir rutas
app.include_router(router, prefix="/api")

# Rutas básicas
@app.get("/")
def read_root():
    return {"message": "API CRUD de usuarios funcionando"}

@app.get("/health")
def health_check():
    return {"status": "ok"}