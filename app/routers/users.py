from fastapi import APIRouter, Depends
from app.security.deps import get_current_user
from app.schemas.users import UserOut
from app.models.usuario import Usuario

router = APIRouter(prefix="/api/v1/users", tags=["users"])

@router.get("/me", response_model=UserOut)
def me(current: Usuario = Depends(get_current_user)):
    return {"id": current.id_usuario, "nombre": current.nombre, "email": current.correo}
