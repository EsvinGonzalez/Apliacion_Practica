# Cómo configurar un entorno virtual (.venv) en Windows

1. Abre PowerShell en la carpeta del proyecto.
2. Ejecuta el siguiente comando para crear el entorno virtual:

python -m venv .venv

3. Activa el entorno virtual con:

.\.venv\Scripts\Activate

4. Instala los paquetes necesarios:

pip install fastapi uvicorn pydantic requests

5. Para ejecutar la API:

uvicorn main:app --reload

