from sqlalchemy import Integer, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db.session import Base

class TerminoCondicion(Base):
    __tablename__ = "termino_condicion"
    id_termino: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    descripcion_termino: Mapped[str] = mapped_column(Text, nullable=False)

    pedidos = relationship("Pedido", back_populates="termino")
