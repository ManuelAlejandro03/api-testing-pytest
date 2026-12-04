API Testing Automation with Python

Proyecto de automatización de pruebas de API REST utilizando Python, Pytest y Requests.

Tecnologías utilizadas

Python 3.14

Pytest

Requests

JSONPlaceholder API

Pruebas implementadas

Actualmente, el proyecto contiene 9 casos de prueba automatizados:

Verificación del código de estado HTTP 200.

Validación de los datos de un usuario.

Consulta de múltiples usuarios.

Pruebas parametrizadas con diferentes identificadores.

Verificación de respuestas HTTP 404 para usuarios inexistentes.

Instalación

Clonar el repositorio:

git clone URL_DEL_REPOSITORIO

Entrar al directorio:

cd api-testing-pytest

Crear un entorno virtual:

python -m venv venv

Activar el entorno virtual en Windows PowerShell:

.\venv\Scripts\Activate.ps1

Instalar las dependencias:

pip install -r requirements.txt

Ejecutar las pruebas

pytest -v

API utilizada

JSONPlaceholder

API REST pública utilizada para practicar automatización de pruebas.

Estado del proyecto

En desarrollo. Se incorporarán nuevas pruebas y herramientas de automatización progresivamente.