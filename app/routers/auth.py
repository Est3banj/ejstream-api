from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.models.usuario import Usuario
from app.security.hashing import hash_password, verify_password
from app.security.jwt import create_access_token
from app.schemas.auth import RegisterIn, TokenOut

router = APIRouter(prefix="/api/v1/auth", tags=["auth"])

@router.post("/register", status_code=201)
def register(payload: RegisterIn, db: Session = Depends(get_db)):
    exists = db.query(Usuario).filter(Usuario.correo == payload.email).first()
    if exists:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Correo ya registrado")
    user = Usuario(correo=payload.email, contrasena=hash_password(payload.password), nombre=payload.nombre)
    db.add(user)
    db.commit()
    db.refresh(user)
    return {"id": user.id_usuario, "nombre": user.nombre, "email": user.correo}

@router.post("/login", response_model=TokenOut)
def login(payload: RegisterIn, db: Session = Depends(get_db)):
    # Reutilizamos RegisterIn para evitar crear otro schema (email+password)
    user = db.query(Usuario).filter(Usuario.correo == payload.email).first()
    if not user or not verify_password(payload.password, user.contrasena):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Credenciales inválidas")
    token = create_access_token(subject=user.correo)
    return TokenOut(access_token=token)
