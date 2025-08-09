from sqlalchemy import Integer, ForeignKey, DECIMAL
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db.session import Base

class DetallePedido(Base):
    __tablename__ = "detalle_pedido"
    id_detalle_pedido: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    id_pedido: Mapped[int] = mapped_column(ForeignKey("pedido.id_pedido"), nullable=False)
    id_servicio: Mapped[int] = mapped_column(ForeignKey("servicio.id_servicio"), nullable=False)
    cantidad: Mapped[int] = mapped_column(Integer, nullable=False, default=1)
    precio_unitario: Mapped[float] = mapped_column(DECIMAL(10,2), nullable=False)

    pedido = relationship("Pedido", back_populates="detalles")
    servicio = relationship("Servicio", back_populates="detalles")
