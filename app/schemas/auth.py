from pydantic import BaseModel, EmailStr

class RegisterIn(BaseModel):
    nombre: str
    email: EmailStr
    password: str

class TokenOut(BaseModel):
    access_token: str
    token_type: str = "bearer"
