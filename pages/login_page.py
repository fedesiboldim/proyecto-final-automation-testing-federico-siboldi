from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class LoginPage(BasePage):
    URL = "https://www.saucedemo.com/"

    # Locators
    _USER_INPUT = (By.ID, "user-name")
    _PASS_INPUT = (By.ID, "password")
    _LOGIN_BTN = (By.ID, "login-button")
    _ERROR_MSG = (By.CSS_SELECTOR, "[data-test='error']")

    def abrir(self):
        self.driver.get(self.URL)
        return self

    def iniciar_sesion(self, username, password):
        """Completa credenciales y hace clic en el botón de login."""
        self.escribir_texto(self._USER_INPUT, username)
        self.escribir_texto(self._PASS_INPUT, password)
        self.hacer_clic(self._LOGIN_BTN)

    def obtener_mensaje_error(self):
        return self.obtener_texto(self._ERROR_MSG)