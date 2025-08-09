from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import List
from app.db.session import get_db
from app.models.categoria import Categoria
from app.models.servicio import Servicio
from app.schemas.catalog import CategoryIn, CategoryOut, ServiceIn, ServiceOut
from app.security.deps import get_current_user

router = APIRouter(prefix="/api/v1", tags=["catalog"])

@router.get("/categories", response_model=List[CategoryOut])
def list_categories(db: Session = Depends(get_db)):
    cats = db.query(Categoria).all()
    return [{"id": c.id_categoria, "nombre_categoria": c.nombre_categoria} for c in cats]

@router.post("/categories", status_code=201)
def create_category(payload: CategoryIn, db: Session = Depends(get_db), user=Depends(get_current_user)):
    exists = db.query(Categoria).filter(Categoria.nombre_categoria == payload.nombre_categoria).first()
    if exists:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Categoría ya existe")
    c = Categoria(nombre_categoria=payload.nombre_categoria)
    db.add(c)
    db.commit()
    db.refresh(c)
    return {"id": c.id_categoria, "nombre_categoria": c.nombre_categoria}

@router.get("/services", response_model=List[ServiceOut])
def list_services(page: int = Query(1, ge=1), size: int = Query(10, ge=1, le=100), category_id: int | None = None, db: Session = Depends(get_db)):
    q = db.query(Servicio)
    if category_id:
        q = q.filter(Servicio.id_categoria == category_id)
    services = q.offset((page-1)*size).limit(size).all()
    return [{
        "id": s.id_servicio,
        "id_categoria": s.id_categoria,
        "nombre_servicio": s.nombre_servicio,
        "descripcion": s.descripcion,
        "precio": float(s.precio),
        "imagen_url": s.imagen_url
    } for s in services]

@router.get("/services/{id}", response_model=ServiceOut)
def get_service(id: int, db: Session = Depends(get_db)):
    s = db.query(Servicio).get(id)
    if not s:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Servicio no encontrado")
    return {
        "id": s.id_servicio,
        "id_categoria": s.id_categoria,
        "nombre_servicio": s.nombre_servicio,
        "descripcion": s.descripcion,
        "precio": float(s.precio),
        "imagen_url": s.imagen_url
    }

@router.post("/services", status_code=201)
def create_service(payload: ServiceIn, db: Session = Depends(get_db), user=Depends(get_current_user)):
    cat = db.query(Categoria).get(payload.id_categoria)
    if not cat:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Categoría inválida")
    s = Servicio(
        id_categoria=payload.id_categoria,
        nombre_servicio=payload.nombre_servicio,
        descripcion=payload.descripcion,
        precio=payload.precio,
        imagen_url=payload.imagen_url
    )
    db.add(s)
    db.commit()
    db.refresh(s)
    return {"id": s.id_servicio}
