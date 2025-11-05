# Makefile para tareas comunes del taller
# Usar GNU Make en Windows (mingw/msys) o ejecutar los comandos manualmente

.PHONY: test coverage behave loadtest requirements clean

test:
	python -m pytest -q

coverage:
	python -m pytest --cov=src --cov-report=term-missing --cov-report=html

behave:
	python -m behave

loadtest:
	python -m locust -f locustfile.py --host=http://localhost:5000 --users 50 --spawn-rate 2 --run-time 5m --headless --csv=reports/locust --html=reports/locust.html --only-summary

requirements:
	python -m pip freeze > requirements.txt

clean:
	rm -rf htmlcov reports/*.csv reports/*.html inventory.db
