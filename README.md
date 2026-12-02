# Proyecto Final - Automation Testing (UI y API)

Framework de automatizacion de pruebas desarrollado en Python para el Trabajo Final Integrador. Combina pruebas End-to-End de interfaz web sobre **saucedemo.com** (con Selenium WebDriver y patron Page Object Model) y pruebas de servicios REST sobre **JSONPlaceholder** (con Requests).

## Tecnologias utilizadas
- **Python 3.11**
- **Pytest** y **pytest-html** (ejecucion, fixtures, parametrizacion y reportes HTML)
- **Selenium WebDriver** (automatizacion de navegador)
- **Requests** (validacion de endpoints REST)
- **Git y GitHub** (control de versiones)

## Estructura del proyecto
- pages/: clases del Page Object Model (ase_page.py, login_page.py, inventory_page.py, cart_page.py, checkout_page.py).
- 	ests/: casos de prueba separados en 	est_saucedemo.py (6 tests UI) y 	est_api.py (4 tests API).
- datos/datos_prueba.json: credenciales y datos de prueba externos para parametrizar las ejecuciones.
- utils/: inicializacion de Chrome y lectura de JSON (helpers.py) y configuracion de logging rotativo (logger.py).
- conftest.py: fixture del driver y hook para capturar pantalla automaticamente ante fallos.
- pytest.ini: configuracion de pythonpath y parametros de reporte HTML.
- 
eports/ y logs/: reporte HTML de salida, capturas en 
eports/screens/ y registro en logs/suite.log.

## Instalacion y ejecucion
1. Clonar el repositorio:
   git clone https://github.com/fedesiboldim/proyecto-final-automation-testing-federico-siboldi.git
2. Crear y activar el entorno virtual:
   python -m venv venv
   .\venv\Scripts\activate
3. Instalar dependencias:
   pip install -r requirements.txt
4. Ejecutar toda la suite (UI + API):
   python -m pytest

## Como interpretar los reportes generados
- **Reporte HTML (
eports/reporte.html):** Al abrirlo en cualquier navegador muestra el resumen general en la parte superior (cantidad de tests pasados, fallados o saltados y tiempo total de ejecucion). En la tabla inferior se detalla cada caso de prueba con su estado (Passed en verde o Failed en rojo), su duracion individual y el despliegue de logs/traza de error. Si un test de UI falla, la captura de pantalla tomada en el momento exacto del error aparece adjunta dentro del detalle de ese test.
- **Logs de ejecucion (logs/suite.log):** Archivo de texto plano con marcas de tiempo (INFO y ERROR) que registra el inicio y cierre de cada test, las peticiones HTTP enviadas y las rutas de las capturas guardadas, facilitando el seguimiento paso a paso sin necesidad de volver a correr el navegador.
