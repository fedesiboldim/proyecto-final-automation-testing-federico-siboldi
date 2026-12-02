# Proyecto Final - Automation Testing (UI & API)
**Autor:** Federico Matias Siboldi

Framework de automatizacion de pruebas funcionales End-to-End (UI) y servicios REST (API) desarrollado en Python con Pytest, Selenium WebDriver y Requests bajo el patron **Page Object Model (POM)**.

## Tecnologias utilizadas
* **Python 3.11**
* **Pytest** (runner, fixtures y parametrizacion con @pytest.mark.parametrize)
* **Selenium WebDriver** (automatizacion de interfaz web sobre saucedemo.com)
* **Requests** (validacion de endpoints REST GET, POST, DELETE y flujos encadenados sobre JSONPlaceholder)
* **Pytest-HTML** (reportes unificados autocontenidos con capturas incrustadas ante fallos)
* **Logging (RotatingFileHandler)** (registro de eventos en consola y archivo rotativo logs/suite.log)

## Estructura del proyecto
* datos/datos_prueba.json: Datos externos para pruebas parametrizadas
* logs/suite.log: Log rotativo de ejecuciones
* pages/: Clases Page Object (base_page, login_page, inventory_page, cart_page, checkout_page)
* reports/reporte.html: Reporte HTML generado por pytest-html
* reports/screens/: Capturas automaticas en caso de fallo
* tests/test_saucedemo.py: 6 casos de prueba UI (positivos, negativos y E2E)
* tests/test_api.py: 4 casos de prueba API REST (GET, POST, DELETE y encadenado)
* utils/: Inicializacion de WebDriver, lectura de JSON y logger rotativo
* conftest.py: Fixtures globales y hook de captura ante fallos
* pytest.ini: Configuracion de pythonpath y opciones de reporte

## Instalacion y ejecucion
1. Clonar el repositorio e ingresar a la carpeta del proyecto.
2. Crear y activar el entorno virtual: python -m venv venv y .\venv\Scripts\activate
3. Instalar dependencias: pip install -r requirements.txt
4. Ejecutar toda la suite (UI + API): python -m pytest
