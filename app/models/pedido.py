from sqlalchemy import Integer, ForeignKey, DateTime, String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from datetime import datetime, timezone
from app.db.session import Base

class Pedido(Base):
    __tablename__ = "pedido"
    id_pedido: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    id_usuario: Mapped[int] = mapped_column(ForeignKey("usuario.id_usuario"), nullable=False)
    id_termino: Mapped[int] = mapped_column(ForeignKey("termino_condicion.id_termino"), nullable=False)
    fecha_entrega: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)
    dias_servicio: Mapped[int] = mapped_column(Integer, nullable=False)
    estado_pedido: Mapped[str] = mapped_column(String(50), nullable=False, default="CREADO")

    usuario = relationship("Usuario", back_populates="pedidos")
    termino = relationship("TerminoCondicion", back_populates="pedidos")
    detalles = relationship("DetallePedido", back_populates="pedido", cascade="all, delete-orphan")
