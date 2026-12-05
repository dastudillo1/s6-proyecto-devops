# API del catálogo de documentos (Set A).
# Entrega datos simulados; no usa base de datos ni información real.
from flask import Flask, jsonify
import os

app = Flask(__name__)

# Catálogo simulado de documentos de una unidad administrativa.
# Todos los datos son ficticios.
DOCUMENTOS = [
    {"id": 1, "titulo": "Manual de procedimientos internos", "categoria": "Procedimientos", "version": "2.1"},
    {"id": 2, "titulo": "Formulario de solicitud de permisos", "categoria": "Formularios", "version": "1.4"},
    {"id": 3, "titulo": "Acta de reunión mensual", "categoria": "Actas", "version": "1.0"},
    {"id": 4, "titulo": "Circular sobre horarios de atención", "categoria": "Circulares", "version": "3.0"},
    {"id": 5, "titulo": "Instructivo de archivo documental", "categoria": "Procedimientos", "version": "1.2"},
]


@app.route("/health")
def health():
    # Endpoint de estado: permite comprobar que el servicio responde.
    return jsonify({"status": "ok", "servicio": "api"}), 200


@app.route("/api/documentos")
def documentos():
    # Endpoint contextual: devuelve el catálogo con su categoría.
    return jsonify({"total": len(DOCUMENTOS), "documentos": DOCUMENTOS}), 200


if __name__ == "__main__":
    # 0.0.0.0 es necesario para que otros contenedores puedan llegar a la API.
    puerto = int(os.environ.get("API_PORT", "5000"))
    app.run(host="0.0.0.0", port=puerto)