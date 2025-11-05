from locust import HttpUser, task, between, events
from random import randint, choice
import json

class InventarioUser(HttpUser):
    wait_time = between(1, 2)  # Tiempo entre peticiones
    producto_ids = []  # Lista para almacenar IDs de productos creados

    def on_start(self):
        # Crear algunos productos iniciales
        for _ in range(3):
            nombre = f"Producto-{randint(1000, 9999)}"
            response = self.client.post("/api/productos", json={
                "nombre": nombre,
                "precio": randint(100, 1000),
                "stock": randint(10, 100)
            })
            if response.status_code == 201:
                producto_id = response.json()["producto"]["id"]
                self.producto_ids.append(producto_id)

    @task(4)  # Mayor peso para operaciones de lectura
    def listar_productos(self):
        with self.client.get("/api/productos", catch_response=True) as response:
            if response.status_code == 200:
                response.success()
            else:
                response.failure(f"Error al listar productos: {response.status_code}")

    @task(2)
    def obtener_producto(self):
        if self.producto_ids:
            producto_id = choice(self.producto_ids)
            with self.client.get(f"/api/productos/{producto_id}", catch_response=True) as response:
                if response.status_code == 200:
                    response.success()
                elif response.status_code == 404:
                    self.producto_ids.remove(producto_id)
                    response.failure(f"Producto {producto_id} no encontrado")

    @task(2)
    def crear_producto(self):
        nombre = f"Producto-{randint(1000, 9999)}"
        with self.client.post("/api/productos", json={
            "nombre": nombre,
            "precio": randint(100, 1000),
            "stock": randint(10, 100)
        }, catch_response=True) as response:
            if response.status_code == 201:
                producto_id = response.json()["producto"]["id"]
                self.producto_ids.append(producto_id)
                response.success()
            else:
                response.failure(f"Error al crear producto: {response.status_code}")

    @task(1)
    def actualizar_producto(self):
        if self.producto_ids:
            producto_id = choice(self.producto_ids)
            with self.client.put(f"/api/productos/{producto_id}", json={
                "precio": randint(100, 1000),
                "stock": randint(10, 100)
            }, catch_response=True) as response:
                if response.status_code == 200:
                    response.success()
                elif response.status_code == 404:
                    self.producto_ids.remove(producto_id)
                    response.failure(f"Producto {producto_id} no encontrado")

    @task(1)
    def eliminar_producto(self):
        if self.producto_ids:
            producto_id = choice(self.producto_ids)
            with self.client.delete(f"/api/productos/{producto_id}", catch_response=True) as response:
                if response.status_code == 200:
                    self.producto_ids.remove(producto_id)
                    response.success()
                elif response.status_code == 404:
                    self.producto_ids.remove(producto_id)
                    response.failure(f"Producto {producto_id} no encontrado")

# Configuración de la prueba
class InventarioTestConfig:
    host = "http://localhost:5000"  # URL de la API
    num_users = 50                  # Número de usuarios concurrentes
    spawn_rate = 2                  # Tasa de creación de usuarios por segundo
    run_time = "5m"                # Duración de la prueba