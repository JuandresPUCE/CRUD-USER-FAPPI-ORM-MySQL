# segundo 
# repository/user_repository.py

from sqlalchemy.orm import Session
from models import User


class UserRepository:

    @staticmethod
    def get_all(db: Session):
        return db.query(User).all()

    @staticmethod
    def create(db: Session, username, name, password):
        user = User(
            username=username,
            name=name,
            password=password
        )
        db.add(user)
        db.commit()
        db.refresh(user)
        return user

    @staticmethod
    def delete(db: Session, user_id):
        user = db.query(User).filter(User.id == user_id).first()
        if not user:
            return False

        db.delete(user)
        db.commit()
        return True

    @staticmethod
    def update(db: Session, user_id, username, name, password):
        user = db.query(User).filter(User.id == user_id).first()
        if not user:
            return False

        user.username = username
        user.name = name
        user.password = password

        db.commit()
        return user

    @staticmethod
    def call_sp_create_user(db: Session, email, name, password):
        """Ejecuta el stored procedure sp_create_user"""
        from sqlalchemy import text
        try:
            db.execute(
                text("CALL sp_create_user(:email, :name, :password)"),
                {"email": email, "name": name, "password": password}
            )
            db.commit()
            return {"success": True, "message": "Usuario creado"}
        except Exception as e:
            db.rollback()
            return {"success": False, "error": str(e)}