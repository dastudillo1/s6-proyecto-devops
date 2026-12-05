# Catálogo de documentos: proyecto DevOps (Set A)

Solución web local con un frontend (Nginx) y una API (Python Flask) que muestra un catálogo simulado de documentos, sus categorías y el estado del servicio. Se ejecuta con Docker Compose y se valida con un pipeline de GitHub Actions.

Repositorio: https://github.com/dastudillo1/s6-proyecto-devops

## Arquitectura

Navegador → frontend (Nginx, `localhost:8080`) → api (Flask, puerto interno 5000)

- El frontend sirve la página y reenvía `/api/` y `/health` al servicio `api` por el nombre de servicio de Compose.
- La API no se publica al equipo: usa `expose`, no `ports`.
- Ambos servicios comparten la red `red_catalogo`. No se usan volúmenes porque los datos son simulados y no hay nada que persistir.

## Requisitos

- Docker Desktop con Docker Compose
- Git
- Navegador web
- Opcional, para las pruebas locales: Python 3.12 o superior

## Instalación y configuración

1. Clonar el repositorio:
   ```
   git clone https://github.com/dastudillo1/s6-proyecto-devops.git
   cd s6-proyecto-devops
   ```
2. Crear el archivo de variables a partir del ejemplo (en Windows CMD):
   ```
   copy .env.example .env
   ```
   En Linux o macOS: `cp .env.example .env`. Los valores del ejemplo son ficticios; el archivo `.env` no se versiona.

## Ejecución

1. Abrir Docker Desktop y esperar a que el motor esté activo.
2. Comprobar que el puerto 8080 está libre (`docker ps`).
3. Validar la configuración:
   ```
   docker compose config --quiet
   ```
4. Construir y levantar los servicios:
   ```
   docker compose up -d --build
   ```
5. Comprobar el estado (ambos servicios deben aparecer `healthy`):
   ```
   docker compose ps
   ```

## Verificación

- Abrir http://localhost:8080: debe verse el catálogo con 5 documentos y "Estado del servicio: ok".
- `curl http://localhost:8080/health` debe responder `{"servicio":"api","status":"ok"}`.
- `curl http://localhost:5000/health` debe fallar, porque la API no está expuesta al equipo.
- Revisar registros: `docker compose logs api` y `docker compose logs frontend`.

## Pruebas

Las pruebas verifican `/health` y `/api/documentos` con el cliente de pruebas de Flask:

```
python -m venv .venv
.venv\Scripts\activate
pip install -r api/requirements.txt
pip install pytest
pytest api/tests -v
```

Resultado esperado: `3 passed`.

## Pipeline de integración continua

El archivo `.github/workflows/ci-pipeline.yml` se ejecuta en cada push o pull request hacia `main` y encadena cuatro jobs: `build` (construye las imágenes), `test` (pytest), `validar-compose` (`docker compose config --quiet`) y `deploy-simulado` (solo muestra el comando que se usaría, sin publicar en servidores externos).

## Detener el entorno

```
docker compose down
```

## Seguridad: credenciales y datos sensibles

- Las variables sensibles se leen desde el entorno; `compose.yaml` solo usa referencias `${VARIABLE:-valor}`.
- El repositorio incluye `.env.example` con valores ficticios.
- `.gitignore` excluye `.env`, `.venv/`, `.pytest_cache/` y archivos de estado, y antes de cada commit se revisó con `git status` que `.env` no estuviera en la lista.
- Las imágenes usan versiones fijas (`python:3.12-slim`, `nginx:1.27-alpine`) y la API se ejecuta con un usuario sin privilegios.

## Nota sobre el healthcheck del frontend

El healthcheck usa `http://127.0.0.1:80/` y no `localhost`, porque dentro del contenedor `localhost` se resolvía a IPv6 y Nginx escucha solo en IPv4, lo que dejaba el servicio en `unhealthy` aunque funcionaba.

## Estructura

```
frontend/   Dockerfile, nginx.conf y página del catálogo
api/        Dockerfile, código Flask y pruebas
config/     Configuración complementaria
evidencias/ Capturas del funcionamiento local
.github/workflows/ci-pipeline.yml
compose.yaml, .env.example, .gitignore, README.md
```