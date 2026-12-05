# Pruebas automáticas de la API del catálogo de documentos (Set A).
import sys
import os

# Permite importar app.py desde la carpeta src.
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from app import app


def cliente():
    app.config["TESTING"] = True
    return app.test_client()


def test_health_responde_ok():
    # El endpoint de estado debe responder 200 y status "ok".
    respuesta = cliente().get("/health")
    assert respuesta.status_code == 200
    assert respuesta.get_json()["status"] == "ok"


def test_documentos_devuelve_catalogo():
    # El endpoint contextual debe devolver el catálogo simulado.
    respuesta = cliente().get("/api/documentos")
    datos = respuesta.get_json()
    assert respuesta.status_code == 200
    assert datos["total"] == len(datos["documentos"])
    assert datos["total"] == 10


def test_documentos_incluyen_categoria():
    # Cada documento debe indicar su categoría (requisito del caso).
    respuesta = cliente().get("/api/documentos")
    for doc in respuesta.get_json()["documentos"]:
        assert "categoria" in doc
        assert doc["categoria"]