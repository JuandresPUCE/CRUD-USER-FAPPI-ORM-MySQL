# schemas/user.py

from pydantic import BaseModel


# Para crear usuario (request)
class UserCreate(BaseModel):
    username: str
    name: str
    password: str


# Para responder (response)
class UserResponse(BaseModel):
    id: int
    username: str
    name: str

    class Config:
        orm_mode = True