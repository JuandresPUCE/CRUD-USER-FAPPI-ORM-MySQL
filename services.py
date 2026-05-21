# 3ro servicios
# services/user_service.py

from sqlalchemy.orm import Session
from repositories import UserRepository


class UserService:

    @staticmethod
    def get_all_users(db: Session):
        return UserRepository.get_all(db)

    @staticmethod
    def create_user(db: Session, username, name, password):
        # Validaciones
        if not username or not name or not password:
            raise ValueError("Todos los campos son requeridos")

        if len(username) < 3:
            raise ValueError("Username mínimo 3 caracteres")
        if len(name) < 2:
            raise ValueError("Nombre mínimo 2 caracteres")
        if len(password) < 6:
            raise ValueError("Password mínimo 6 caracteres")

        return UserRepository.create(db, username, name, password)

    @staticmethod
    def delete_user(db: Session, user_id):
        if not user_id:
            raise ValueError("ID requerido")

        return UserRepository.delete(db, user_id)

    @staticmethod
    def update_user(db: Session, user_id, username, name, password):
        if not user_id:
            raise ValueError("ID requerido")

        if not username or not name or not password:
            raise ValueError("Todos los campos son requeridos")

        if len(username) < 3:
            raise ValueError("Username mínimo 3 caracteres")

        return UserRepository.update(db, user_id, username, name, password)