import requests
from utils.logger import obtener_logger

logger = obtener_logger("api_qa")
BASE_URL = "https://jsonplaceholder.typicode.com"

def test_api_get_usuarios():
    """Caso API 1 (GET): Valida código 200, estructura de lista, campos clave y tiempo de respuesta."""
    logger.info("Ejecutando GET /users")
    respuesta = requests.get(f"{BASE_URL}/users", timeout=10)

    assert respuesta.status_code == 200
    assert respuesta.elapsed.total_seconds() < 3.0

    usuarios = respuesta.json()
    assert isinstance(usuarios, list)
    assert len(usuarios) > 0

    primer_usuario = usuarios[0]
    assert "id" in primer_usuario
    assert "name" in primer_usuario
    assert "email" in primer_usuario
    assert "@" in primer_usuario["email"]

def test_api_post_crear_recurso():
    """Caso API 2 (POST): Crea un post nuevo y valida código 201 y datos devueltos."""
    payload = {
        "title": "Automatizacion QA Final",
        "body": "Prueba de creacion de recurso via requests",
        "userId": 1
    }
    logger.info("Ejecutando POST /posts")
    respuesta = requests.post(f"{BASE_URL}/posts", json=payload, timeout=10)

    assert respuesta.status_code == 201
    data = respuesta.json()
    assert data["title"] == payload["title"]
    assert data["body"] == payload["body"]
    assert data["userId"] == payload["userId"]
    assert "id" in data

def test_api_delete_recurso():
    """Caso API 3 (DELETE): Elimina un recurso existente y valida código 200."""
    recurso_id = 1
    logger.info(f"Ejecutando DELETE /posts/{recurso_id}")
    respuesta = requests.delete(f"{BASE_URL}/posts/{recurso_id}", timeout=10)

    assert respuesta.status_code == 200
    assert respuesta.json() == {}

def test_api_flujo_encadenado_usuario_posts():
    """Caso API 4 (Encadenado): Obtiene un usuario por GET y consulta sus posts asociados."""
    resp_usuario = requests.get(f"{BASE_URL}/users/1", timeout=10)
    assert resp_usuario.status_code == 200
    user_id = resp_usuario.json()["id"]

    resp_posts = requests.get(f"{BASE_URL}/posts", params={"userId": user_id}, timeout=10)
    assert resp_posts.status_code == 200
    posts = resp_posts.json()
    assert len(posts) > 0
    assert all(post["userId"] == user_id for post in posts)