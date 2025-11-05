from behave import given, when, then
from src.app import app
import json

@given('que el sistema está en funcionamiento')
def step_impl(context):
    context.client = app.test_client()
    context.producto_id = None

@given('que existe un producto con nombre "{nombre}" precio {precio:f} y stock {stock:d}')
def step_impl(context, nombre, precio, stock):
    context.client = app.test_client()
    data = {
        "nombre": nombre,
        "precio": precio,
        "stock": stock
    }
    response = context.client.post('/api/productos', json=data)
    assert response.status_code == 201
    context.producto_id = response.get_json()['producto']['id']
    context.producto_actual = response.get_json()['producto']

@when('creo un producto con nombre "{nombre}" precio {precio:f} y stock {stock:d}')
def step_impl(context, nombre, precio, stock):
    data = {
        "nombre": nombre,
        "precio": precio,
        "stock": stock
    }
    context.response = context.client.post('/api/productos', json=data)
    context.producto_id = context.response.get_json()['producto']['id'] if context.response.status_code == 201 else None

@when('actualizo el precio a {precio:f} y el stock a {stock:d}')
def step_impl(context, precio, stock):
    data = {
        "precio": precio,
        "stock": stock
    }
    context.response = context.client.put(f'/api/productos/{context.producto_id}', json=data)

@when('elimino el producto')
def step_impl(context):
    context.response = context.client.delete(f'/api/productos/{context.producto_id}')

@when('intento crear un producto con precio negativo {precio:d}')
def step_impl(context, precio):
    data = {
        "nombre": "Producto Inválido",
        "precio": precio,
        "stock": 10
    }
    context.response = context.client.post('/api/productos', json=data)

@when('intento actualizar un producto con ID {id:d}')
def step_impl(context, id):
    data = {
        "precio": 100.00,
        "stock": 5
    }
    context.response = context.client.put(f'/api/productos/{id}', json=data)

@then('el producto es creado exitosamente')
def step_impl(context):
    assert context.response.status_code == 201
    data = context.response.get_json()
    assert 'producto' in data
    assert data['producto']['nombre'] == "Laptop"

@then('puedo ver el producto en la lista de productos')
def step_impl(context):
    response = context.client.get('/api/productos')
    assert response.status_code == 200
    productos = response.get_json()['productos']
    assert any(p['id'] == context.producto_id for p in productos)

@then('el producto se actualiza correctamente')
def step_impl(context):
    assert context.response.status_code == 200
    data = context.response.get_json()
    assert 'producto' in data
    assert data['producto']['precio'] == 1299.99
    assert data['producto']['stock'] == 15

@then('los nuevos valores se reflejan en el producto')
def step_impl(context):
    response = context.client.get(f'/api/productos/{context.producto_id}')
    assert response.status_code == 200
    producto = response.get_json()
    assert producto['precio'] == 1299.99
    assert producto['stock'] == 15

@then('el producto es eliminado exitosamente')
def step_impl(context):
    assert context.response.status_code == 200
    assert context.response.get_json()['mensaje'] == "Producto eliminado"

@then('el producto ya no aparece en la lista')
def step_impl(context):
    response = context.client.get('/api/productos')
    productos = response.get_json()['productos']
    assert not any(p['id'] == context.producto_id for p in productos)

@then('recibo un error de validación')
def step_impl(context):
    assert context.response.status_code == 400
    data = context.response.get_json()
    assert 'error' in data

@then('el producto no es creado')
def step_impl(context):
    response = context.client.get('/api/productos')
    productos = response.get_json()['productos']
    assert not any(p['nombre'] == "Producto Inválido" for p in productos)

@then('recibo un error de producto no encontrado')
def step_impl(context):
    assert context.response.status_code == 404
    data = context.response.get_json()
    assert 'error' in data