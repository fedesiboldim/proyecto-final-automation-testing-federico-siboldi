from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class CheckoutPage(BasePage):
    # Locators
    _FIRST_NAME = (By.ID, "first-name")
    _LAST_NAME = (By.ID, "last-name")
    _POSTAL_CODE = (By.ID, "postal-code")
    _CONTINUE_BTN = (By.ID, "continue")
    _FINISH_BTN = (By.ID, "finish")
    _COMPLETE_HEADER = (By.CLASS_NAME, "complete-header")

    def completar_datos_envio(self, nombre, apellido, codigo_postal):
        self.escribir_texto(self._FIRST_NAME, nombre)
        self.escribir_texto(self._LAST_NAME, apellido)
        self.escribir_texto(self._POSTAL_CODE, codigo_postal)
        self.hacer_clic(self._CONTINUE_BTN)

    def finalizar_compra(self):
        self.hacer_clic(self._FINISH_BTN)

    def obtener_mensaje_confirmacion(self):
        return self.obtener_texto(self._COMPLETE_HEADER)