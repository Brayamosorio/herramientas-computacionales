import pytest
from src.app import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_get_productos_lista_vacia(client):
    response = client.get('/api/productos')
    assert response.status_code == 200
    assert response.get_json() == {"productos": []}

def test_crear_producto_valido(client):
    producto = {
        "nombre": "Producto Test",
        "precio": 100.00,
        "stock": 50
    }
    response = client.post('/api/productos', json=producto)
    assert response.status_code == 201
    data = response.get_json()
    assert data["producto"]["nombre"] == producto["nombre"]
    assert data["producto"]["precio"] == producto["precio"]
    assert data["producto"]["stock"] == producto["stock"]

def test_crear_producto_invalido(client):
    producto = {
        "nombre": "",
        "precio": -100
    }
    response = client.post('/api/productos', json=producto)
    assert response.status_code == 400
    data = response.get_json()
    assert "error" in data

def test_actualizar_producto_existente(client):
    producto = {
        "nombre": "Producto Test",
        "precio": 100.00,
        "stock": 50
    }
    response_crear = client.post('/api/productos', json=producto)
    producto_id = response_crear.get_json()["producto"]["id"]
    
    producto_actualizado = {
        "nombre": "Producto Actualizado",
        "precio": 150.00,
        "stock": 75
    }
    response = client.put(f'/api/productos/{producto_id}', json=producto_actualizado)
    assert response.status_code == 200
    data = response.get_json()
    assert data["producto"]["nombre"] == producto_actualizado["nombre"]
    assert data["producto"]["precio"] == producto_actualizado["precio"]

def test_actualizar_producto_no_existente(client):
    producto = {
        "nombre": "Producto Inexistente",
        "precio": 100.00
    }
    response = client.put('/api/productos/999', json=producto)
    assert response.status_code == 404
    data = response.get_json()
    assert "error" in data

def test_eliminar_producto_existente(client):
    producto = {
        "nombre": "Producto a Eliminar",
        "precio": 100.00,
        "stock": 50
    }
    response_crear = client.post('/api/productos', json=producto)
    producto_id = response_crear.get_json()["producto"]["id"]
    
    response = client.delete(f'/api/productos/{producto_id}')
    assert response.status_code == 200
    data = response.get_json()
    assert data["mensaje"] == "Producto eliminado"
    
    response_verificar = client.get(f'/api/productos/{producto_id}')
    assert response_verificar.status_code == 404

def test_eliminar_producto_no_existente(client):
    response = client.delete('/api/productos/999')
    assert response.status_code == 404
    data = response.get_json()
    assert "error" in data

def test_obtener_producto_por_id(client):
    producto = {
        "nombre": "Producto Individual",
        "precio": 100.00,
        "stock": 50
    }
    response_crear = client.post('/api/productos', json=producto)
    producto_id = response_crear.get_json()["producto"]["id"]
    
    response = client.get(f'/api/productos/{producto_id}')
    assert response.status_code == 200
    data = response.get_json()
    assert data["nombre"] == producto["nombre"]
    assert data["precio"] == producto["precio"]