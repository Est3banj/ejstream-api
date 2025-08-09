# EJStream API (FastAPI)

API de ejemplo para la evidencia **GA7-220501096-AA5-EV03** (Diseño y desarrollo de servicios web) basada en el MER del proyecto formativo.

La documentación interactiva estará en:
- Swagger: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## Variables de entorno

Ver `.env.example`. Por defecto se usa SQLite (`ejstream.db`) para correr sin dependencias.
Si quieres usar MySQL, configura `DATABASE_URL` con el formato:

```
mysql+pymysql://usuario:password@localhost:3306/ejstream
```

## Estructura

```
app/
  core/config.py
  db/session.py
  main.py
  models/ (usuario, servicio, categoria, pedido, detalle_pedido, termino)
  routers/ (auth, users, catalog, orders, terms)
  schemas/ (Pydantic)
  security/ (hashing, jwt, deps)
postman/EJStream.postman_collection.json
```

## Endpoints clave

- `POST /api/v1/auth/register`
- `POST /api/v1/auth/login`
- `GET  /api/v1/users/me` (Auth)
- `GET  /api/v1/categories` | `POST /api/v1/categories` (Auth admin opcional)
- `GET  /api/v1/services` | `GET /api/v1/services/{id}` | `POST /api/v1/services` (Auth admin opcional)
- `GET  /api/v1/terms`
- `POST /api/v1/orders` | `GET /api/v1/orders/my` | `GET /api/v1/orders/{id}` (Auth)

## Postman

Importa `postman/EJStream.postman_collection.json` y ajusta la variable `baseUrl` si es necesario.