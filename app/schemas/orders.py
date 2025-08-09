from pydantic import BaseModel, conint, condecimal
from typing import List

class OrderDetailIn(BaseModel):
    id_servicio: int
    cantidad: conint(gt=0)
    precio_unitario: condecimal(max_digits=10, decimal_places=2)

class OrderIn(BaseModel):
    dias_servicio: conint(gt=0)
    detalles: List[OrderDetailIn]
    id_termino: int

class OrderOut(BaseModel):
    id_pedido: int
    estado_pedido: str
    total: float
