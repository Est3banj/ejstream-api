from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from app.db.session import get_db
from app.models.termino import TerminoCondicion

router = APIRouter(prefix="/api/v1", tags=["terms"])

@router.get("/terms", response_model=List[dict])
def list_terms(db: Session = Depends(get_db)):
    items = db.query(TerminoCondicion).all()
    return [{"id": t.id_termino, "descripcion": t.descripcion_termino} for t in items]
