from fastapi import FastAPI
from app.db.session import engine, Base, SessionLocal
from app.models import usuario, categoria, servicio, termino, pedido, detalle_pedido  # noqa: F401
from app.routers import auth as auth_router
from app.routers import users as users_router
from app.routers import catalog as catalog_router
from app.routers import orders as orders_router
from app.routers import terms as terms_router
from sqlalchemy.orm import Session

app = FastAPI(title="EJStream API", version="1.0.0")

# Crear tablas
Base.metadata.create_all(bind=engine)

# Semillas mínimas para probar
def seed():
    from app.models.categoria import Categoria
    from app.models.servicio import Servicio
    from app.models.termino import TerminoCondicion
    db: Session = SessionLocal()
    if not db.query(Categoria).first():
        video = Categoria(nombre_categoria="Video")
        musica = Categoria(nombre_categoria="Música")
        db.add_all([video, musica])
        db.flush()
        db.add_all([
            Servicio(id_categoria=video.id_categoria, nombre_servicio="Netflix Premium", descripcion="4K UHD", precio=12.99),
            Servicio(id_categoria=video.id_categoria, nombre_servicio="Disney+ Duo", descripcion="1080p", precio=9.99),
        ])
    if not db.query(TerminoCondicion).first():
        db.add_all([
            TerminoCondicion(descripcion_termino="Uso personal, no compartible."),
            TerminoCondicion(descripcion_termino="Prohibida la reventa.")
        ])
    db.commit()
    db.close()

seed()

# Routers
app.include_router(auth_router.router)
app.include_router(users_router.router)
app.include_router(catalog_router.router)
app.include_router(orders_router.router)
app.include_router(terms_router.router)

@app.get("/")
def root():
    return {"message": "EJStream API ok"}
