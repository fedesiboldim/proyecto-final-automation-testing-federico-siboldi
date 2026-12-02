import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path

def obtener_logger(nombre="suite_qa"):
    """Configura un logger con salida a archivo rotativo y consola."""
    carpeta_logs = Path(__file__).resolve().parent.parent / "logs"
    carpeta_logs.mkdir(parents=True, exist_ok=True)
    ruta_log = carpeta_logs / "suite.log"

    logger = logging.getLogger(nombre)
    logger.setLevel(logging.INFO)

    if not logger.handlers:
        formato = logging.Formatter(
            "%(asctime)s [%(levelname)s] %(name)s - %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S"
        )

        file_handler = RotatingFileHandler(
            ruta_log, maxBytes=1_000_000, backupCount=3, encoding="utf-8"
        )
        file_handler.setFormatter(formato)

        console_handler = logging.StreamHandler()
        console_handler.setFormatter(formato)

        logger.addHandler(file_handler)
        logger.addHandler(console_handler)

    return logger