from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class CartPage(BasePage):
    # Locators
    _ITEM_NOMBRE = (By.CLASS_NAME, "inventory_item_name")
    _CHECKOUT_BTN = (By.ID, "checkout")

    def obtener_producto_en_carrito(self):
        return self.obtener_texto(self._ITEM_NOMBRE)

    def ir_a_checkout(self):
        self.hacer_clic(self._CHECKOUT_BTN)