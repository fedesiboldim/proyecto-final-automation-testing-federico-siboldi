import json
from pathlib import Path
from selenium import webdriver

def init_driver():
    """Abre el navegador Chrome y lo maximiza."""
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    options.add_experimental_option("prefs", {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False
    })
    driver = webdriver.Chrome(options=options)
    return driver

def cargar_datos_json(nombre_archivo):
    """Lee un archivo JSON desde la carpeta datos/."""
    ruta = Path(__file__).resolve().parent.parent / "datos" / nombre_archivo
    with open(ruta, "r", encoding="utf-8") as archivo:
        return json.load(archivo)