from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.db.session import get_db
from app.security.deps import get_current_user
from app.schemas.orders import OrderIn, OrderOut
from app.models.pedido import Pedido
from app.models.detalle_pedido import DetallePedido
from app.models.servicio import Servicio
from app.models.termino import TerminoCondicion
from app.models.usuario import Usuario

router = APIRouter(prefix="/api/v1", tags=["orders"])

@router.post("/orders", response_model=OrderOut, status_code=201)
def create_order(payload: OrderIn, db: Session = Depends(get_db), current: Usuario = Depends(get_current_user)):
    if not payload.detalles:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="El pedido debe tener al menos un detalle")
    # Validar término
    termino = db.query(TerminoCondicion).get(payload.id_termino)
    if not termino:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Término inválido")
    # Validar servicios
    for d in payload.detalles:
        if not db.query(Servicio).get(d.id_servicio):
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=f"Servicio {d.id_servicio} inválido")
    pedido = Pedido(id_usuario=current.id_usuario, id_termino=payload.id_termino, dias_servicio=payload.dias_servicio, estado_pedido="CREADO")
    db.add(pedido)
    db.flush()
    total = 0.0
    for d in payload.detalles:
        dp = DetallePedido(id_pedido=pedido.id_pedido, id_servicio=d.id_servicio, cantidad=int(d.cantidad), precio_unitario=float(d.precio_unitario))
        db.add(dp)
        total += float(d.precio_unitario) * int(d.cantidad)
    db.commit()
    db.refresh(pedido)
    return {"id_pedido": pedido.id_pedido, "estado_pedido": pedido.estado_pedido, "total": round(total, 2)}

@router.get("/orders/my", response_model=List[dict])
def my_orders(db: Session = Depends(get_db), current: Usuario = Depends(get_current_user)):
    pedidos = db.query(Pedido).filter(Pedido.id_usuario == current.id_usuario).all()
    return [{"id_pedido": p.id_pedido, "dias_servicio": p.dias_servicio, "estado_pedido": p.estado_pedido} for p in pedidos]

@router.get("/orders/{id}", response_model=dict)
def get_order(id: int, db: Session = Depends(get_db), current: Usuario = Depends(get_current_user)):
    p = db.query(Pedido).get(id)
    if not p or p.id_usuario != current.id_usuario:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Pedido no encontrado")
    detalles = db.query(DetallePedido).filter(DetallePedido.id_pedido == p.id_pedido).all()
    items = [{"id_detalle": d.id_detalle_pedido, "id_servicio": d.id_servicio, "cantidad": d.cantidad, "precio_unitario": float(d.precio_unitario)} for d in detalles]
    return {"id_pedido": p.id_pedido, "dias_servicio": p.dias_servicio, "estado_pedido": p.estado_pedido, "detalles": items, "id_termino": p.id_termino}
