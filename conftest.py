from datetime import datetime
from pathlib import Path
import pytest
import pytest_html
from utils.helpers import init_driver
from utils.logger import obtener_logger

logger = obtener_logger()

@pytest.fixture
def driver(request):
    """Fixture de Pytest: inicia Chrome, registra la ejecución y lo cierra al finalizar."""
    logger.info(f"Iniciando test: {request.node.name}")
    navegador = init_driver()
    yield navegador
    navegador.quit()
    logger.info(f"Finalizado test: {request.node.name}")

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Captura pantalla automáticamente cuando falla un test de UI y la adjunta al HTML."""
    outcome = yield
    reporte = outcome.get_result()
    extras = getattr(reporte, "extras", [])

    if reporte.when == "call" and reporte.failed:
        logger.error(f"Fallo en el test: {item.name}")
        navegador = item.funcargs.get("driver")
        if navegador:
            carpeta_screens = Path(__file__).resolve().parent / "reports" / "screens"
            carpeta_screens.mkdir(parents=True, exist_ok=True)

            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            nombre_archivo = f"{item.name}_{timestamp}.png"
            ruta_completa = carpeta_screens / nombre_archivo

            navegador.save_screenshot(str(ruta_completa))
            logger.info(f"Captura guardada en: {ruta_completa}")

            ruta_relativa = f"screens/{nombre_archivo}"
            extras.append(pytest_html.extras.image(ruta_relativa))

    reporte.extras = extras