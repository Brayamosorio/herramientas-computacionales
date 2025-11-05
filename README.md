API Inventario — Taller

Resumen

Este repositorio contiene una API REST de ejemplo para administrar productos de inventario, implementada con Flask y SQLAlchemy, y un conjunto de pruebas y herramientas para validación y carga:

- src/: código fuente de la aplicación Flask
- tests/: pruebas unitarias con pytest
- features/: pruebas BDD con Behave
- locustfile.py: definición de pruebas de carga con Locust
- reports/: artefactos generados (behave, locust, coverage HTML)

Requisitos

- Python 3.9+
- pip

Instalación rápida

Desde la raíz del proyecto:

```powershell
python -m pip install -r requirements.txt
```

Comandos útiles

```powershell
# Ejecutar tests unitarios
python -m pytest -q

# Ejecutar tests y generar coverage HTML
python -m pytest --cov=src --cov-report=html

# Ejecutar Behave (BDD)
python -m behave

# Ejecutar Locust (headless)
python -m locust -f locustfile.py --host=http://localhost:5000 --users 50 --spawn-rate 2 --run-time 5m --headless --csv=reports/locust --html=reports/locust.html --only-summary

# Crear requirements
python -m pip freeze > requirements.txt
```

Notas

- Para pruebas de carga reales, correr la app con un servidor WSGI (por ejemplo `waitress-serve`) y usar una base de datos persistente (se incluye `inventory.db` cuando corres la app por primera vez).
- Reportes se guardan en `reports/` y cobertura en `htmlcov/`.
