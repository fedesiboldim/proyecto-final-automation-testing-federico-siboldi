from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class InventoryPage(BasePage):
    # Locators
    _TITULO = (By.CSS_SELECTOR, "span.title")
    _PRODUCTOS = (By.CLASS_NAME, "inventory_item")
    _NOMBRE_ITEM = (By.CLASS_NAME, "inventory_item_name")
    _PRECIO_ITEM = (By.CLASS_NAME, "inventory_item_price")
    _MENU_BTN = (By.ID, "react-burger-menu-btn")
    _FILTRO_SELECT = (By.CLASS_NAME, "product_sort_container")
    _ADD_BACKPACK_BTN = (By.ID, "add-to-cart-sauce-labs-backpack")
    _CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    _CART_LINK = (By.CLASS_NAME, "shopping_cart_link")

    def obtener_titulo(self):
        return self.obtener_texto(self._TITULO)

    def obtener_lista_productos(self):
        """Devuelve una lista de tuplas (nombre, precio) de los productos visibles."""
        self.esperar_elemento(self._TITULO)
        items = self.driver.find_elements(*self._PRODUCTOS)
        resultado = []
        for item in items:
            nombre = item.find_element(*self._NOMBRE_ITEM).text
            precio = item.find_element(*self._PRECIO_ITEM).text
            resultado.append((nombre, precio))
        return resultado

    def interfaz_visible(self):
        menu = self.driver.find_element(*self._MENU_BTN).is_displayed()
        filtro = self.driver.find_element(*self._FILTRO_SELECT).is_displayed()
        return menu and filtro

    def agregar_mochila_al_carrito(self):
        self.hacer_clic(self._ADD_BACKPACK_BTN)

    def obtener_cantidad_carrito(self):
        return self.obtener_texto(self._CART_BADGE)

    def ir_al_carrito(self):
        self.hacer_clic(self._CART_LINK)