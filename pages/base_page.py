from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class BasePage:
    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def esperar_elemento(self, locator):
        """Espera explícita hasta que el elemento esté visible."""
        return self.wait.until(EC.visibility_of_element_located(locator))

    def hacer_clic(self, locator):
        elemento = self.wait.until(EC.element_to_be_clickable(locator))
        elemento.click()

    def escribir_texto(self, locator, texto):
        elemento = self.esperar_elemento(locator)
        elemento.clear()
        elemento.send_keys(texto)

    def obtener_texto(self, locator):
        return self.esperar_elemento(locator).text