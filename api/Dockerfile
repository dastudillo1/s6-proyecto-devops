# Imagen base oficial de Python, con versión específica (no "latest").
FROM python:3.12-slim

# Directorio de trabajo dentro del contenedor.
WORKDIR /app

# Se copian primero las dependencias para aprovechar la caché de capas.
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Se copia el código de la API.
COPY src/ ./src/

# Se crea un usuario sin privilegios para no ejecutar como root.
RUN useradd --create-home appuser
USER appuser

# Puerto interno de la API (no se publica al equipo anfitrión).
EXPOSE 5000

CMD ["python", "src/app.py"]