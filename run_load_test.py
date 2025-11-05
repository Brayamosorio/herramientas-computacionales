import os
import subprocess
from locust.env import Environment
from locust.stats import stats_printer, stats_history
from locust.log import setup_logging
import gevent
from locustfile import InventarioUser, InventarioTestConfig

def run_load_test():
    # Configurar el ambiente de Locust
    env = Environment(
        user_classes=[InventarioUser],
        host=InventarioTestConfig.host
    )
    
    # Iniciar el ambiente
    env.create_local_runner()
    
    # Configurar el logger
    setup_logging("INFO", None)
    
    # Iniciar un greenlet que imprime las estadísticas
    gevent.spawn(stats_printer(env.stats))
    
    # Iniciar la prueba de carga
    env.runner.start(
        user_count=InventarioTestConfig.num_users,
        spawn_rate=InventarioTestConfig.spawn_rate
    )
    
    # Ejecutar por 5 minutos
    gevent.spawn_later(300, lambda: env.runner.quit())
    
    # Esperar a que termine
    env.runner.greenlet.join()
    
    # Imprimir resultados finales
    env.runner.stats.log_stats()
    
    # Detener el runner
    env.runner.quit()

if __name__ == "__main__":
    run_load_test()