from pydantic import BaseModel

class UserResponse(BaseModel):
    id: int
    full_name: str
    phone: str

class UserCreate(BaseModel):
    full_name: str
    phone: str

class UserUpdate(UserCreate):
    pass