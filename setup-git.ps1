# Inicializar el repositorio git si no existe
if (-not (Test-Path .git)) {
    git init
}

# Añadir el repositorio remoto
git remote add origin https://github.com/Brayamosorio/herramientas-computacionales.git

# Añadir todos los archivos
git add .

# Crear el commit
git commit -m "feat: Implementación completa del API con pruebas y CI/CD"

# Forzar el push a main (usar con precaución)
git push -f origin main