from sqlalchemy import String, Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db.session import Base

class Categoria(Base):
    __tablename__ = "categoria"
    id_categoria: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    nombre_categoria: Mapped[str] = mapped_column(String(100), nullable=False, unique=True)

    servicios = relationship("Servicio", back_populates="categoria")
