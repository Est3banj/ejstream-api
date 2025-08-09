from pydantic import BaseModel, EmailStr

class UserOut(BaseModel):
    id: int
    nombre: str
    email: EmailStr
