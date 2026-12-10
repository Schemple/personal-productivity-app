from uuid import UUID
from pydantic import BaseModel, EmailStr

class UserResponse(BaseModel):
    id: UUID
    email: EmailStr
    name: str
    current_balance: str

class PasswordChange(BaseModel):
    current_password: str
    new_password: str
    new_password_confirm: str