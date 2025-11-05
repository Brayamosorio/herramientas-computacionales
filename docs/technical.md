Documento técnico — Arquitectura y CI/CD

1. Arquitectura (resumen)

La API está implementada con Flask como framework HTTP y SQLAlchemy como ORM. El modelo principal es `Producto` con los campos `id`, `nombre`, `precio` y `stock`. Para pruebas y desarrollo usamos SQLite; durante pruebas de carga configuramos `sqlite:///inventory.db` para que la base de datos sea accesible por múltiples hilos.

Componentes:
- Flask (endpoints REST)
- SQLAlchemy (modelo y persistencia)
- pytest (pruebas unitarias)
- behave (pruebas BDD)
- locust (pruebas de carga)

2. Decisiones y limitaciones

- SQLite en archivo: suficiente para pruebas locales, pero no recomendado en producción por concurrencia y escalabilidad. Para producción usar PostgreSQL o MySQL.
- Servidor de desarrollo vs WSGI: el servidor integrado de Flask (app.run) no es recomendado para carga; para pruebas más reales recomendamos usar `waitress` (Windows) o `gunicorn` (Linux) para servir la app.

3. CI/CD (sugerencia)

Pipeline recomendado (GitHub Actions):
- Instalación del entorno: instalar Python y dependencias
- Ejecutar `pytest` y generar coverage (guardar `htmlcov` como artefacto)
- Ejecutar `behave` y exportar JSON/HTML de resultados
- (Opcional) Ejecutar pruebas de carga ligeras en un job separado o usar locust-cloud para runs más grandes

4. Métricas y observaciones (resumen de la última prueba de carga)

- Locust: ejecución headless 50 usuarios, spawn-rate 2, 5 minutos
- Artefactos: `reports/locust.html`, `reports/locust_stats.csv`, `reports/locust_stats_history.csv`
- Observaciones: durante la primera ejecución con SQLite en memoria hubo muchos errores; tras cambiar a `sqlite:///inventory.db` y correr Flask en modo threaded, la ejecución generó reportes HTML y CSV correctamente. Para pruebas más precisas, ejecutar con WSGI y base de datos externa.

5. Acción siguiente / recomendaciones

- Reemplazar SQLite por PostgreSQL en staging para pruebas de integración
- Añadir CI que corra `pytest`+`behave` y almacene artefactos
- Automatizar generación de reportes y publicación (por ejemplo, en GitHub Pages) para la cobertura HTML y reportes de Behave/Locust
