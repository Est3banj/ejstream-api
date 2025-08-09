from pydantic import BaseModel, condecimal
from typing import Optional

class CategoryIn(BaseModel):
    nombre_categoria: str

class CategoryOut(CategoryIn):
    id: int

class ServiceIn(BaseModel):
    id_categoria: int
    nombre_servicio: str
    descripcion: Optional[str] = None
    precio: condecimal(max_digits=10, decimal_places=2)
    imagen_url: Optional[str] = None

class ServiceOut(ServiceIn):
    id: int
