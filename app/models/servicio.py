from sqlalchemy import String, Integer, ForeignKey, DECIMAL, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db.session import Base

class Servicio(Base):
    __tablename__ = "servicio"
    id_servicio: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    id_categoria: Mapped[int] = mapped_column(ForeignKey("categoria.id_categoria"), nullable=False)
    nombre_servicio: Mapped[str] = mapped_column(String(100), nullable=False)
    descripcion: Mapped[str | None] = mapped_column(Text, nullable=True)
    precio: Mapped[float] = mapped_column(DECIMAL(10,2), nullable=False, default=0.0)
    imagen_url: Mapped[str | None] = mapped_column(String(255), nullable=True)

    categoria = relationship("Categoria", back_populates="servicios")
    detalles = relationship("DetallePedido", back_populates="servicio")
