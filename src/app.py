from flask import Flask, jsonify, request
from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.orm import declarative_base, sessionmaker, scoped_session

app = Flask(__name__)

# Use a file-based SQLite DB so it can be shared between threads/processes
# and allow connections from multiple threads (check_same_thread=False)
Base = declarative_base()
engine = create_engine('sqlite:///inventory.db', connect_args={"check_same_thread": False}, echo=False)
Session = scoped_session(sessionmaker(bind=engine))

class Producto(Base):
    __tablename__ = 'productos'
    
    id = Column(Integer, primary_key=True)
    nombre = Column(String(100), nullable=False)
    precio = Column(Float, nullable=False)
    stock = Column(Integer, nullable=False)

Base.metadata.create_all(engine)

def validar_producto(data):
    if not isinstance(data, dict):
        return False
    if not data.get('nombre') or not isinstance(data['nombre'], str) or len(data['nombre']) == 0:
        return False
    if not data.get('precio') or not isinstance(data['precio'], (int, float)) or data['precio'] <= 0:
        return False
    if not data.get('stock') or not isinstance(data['stock'], int) or data['stock'] < 0:
        return False
    return True

@app.route('/api/productos', methods=['GET'])
def listar_productos():
    session = Session()
    productos = session.query(Producto).all()
    return jsonify({"productos": [
        {"id": p.id, "nombre": p.nombre, "precio": p.precio, "stock": p.stock}
        for p in productos
    ]})

@app.route('/api/productos/<int:id>', methods=['GET'])
def obtener_producto(id):
    session = Session()
    producto = session.query(Producto).get(id)
    if producto is None:
        return jsonify({"error": "Producto no encontrado"}), 404
    return jsonify({
        "id": producto.id,
        "nombre": producto.nombre,
        "precio": producto.precio,
        "stock": producto.stock
    })

@app.route('/api/productos', methods=['POST'])
def crear_producto():
    data = request.get_json()
    if not validar_producto(data):
        return jsonify({"error": "Datos de producto inválidos"}), 400
    
    session = Session()
    nuevo_producto = Producto(
        nombre=data['nombre'],
        precio=data['precio'],
        stock=data['stock']
    )
    session.add(nuevo_producto)
    session.commit()
    
    return jsonify({
        "mensaje": "Producto creado",
        "producto": {
            "id": nuevo_producto.id,
            "nombre": nuevo_producto.nombre,
            "precio": nuevo_producto.precio,
            "stock": nuevo_producto.stock
        }
    }), 201

@app.route('/api/productos/<int:id>', methods=['PUT'])
def actualizar_producto(id):
    session = Session()
    producto = session.query(Producto).get(id)
    if producto is None:
        return jsonify({"error": "Producto no encontrado"}), 404
    
    data = request.get_json()
    if not data:
        return jsonify({"error": "No se proporcionaron datos"}), 400
    
    if 'nombre' in data:
        producto.nombre = data['nombre']
    if 'precio' in data:
        producto.precio = data['precio']
    if 'stock' in data:
        producto.stock = data['stock']
    
    session.commit()
    
    return jsonify({
        "mensaje": "Producto actualizado",
        "producto": {
            "id": producto.id,
            "nombre": producto.nombre,
            "precio": producto.precio,
            "stock": producto.stock
        }
    })

@app.route('/api/productos/<int:id>', methods=['DELETE'])
def eliminar_producto(id):
    session = Session()
    producto = session.query(Producto).get(id)
    if producto is None:
        return jsonify({"error": "Producto no encontrado"}), 404
    
    session.delete(producto)
    session.commit()
    
    return jsonify({"mensaje": "Producto eliminado"})

if __name__ == '__main__':
    # Run Flask in threaded mode for simple concurrency during load-tests
    app.run(host='0.0.0.0', port=5000, threaded=True)