import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from utils.helpers import cargar_datos_json

datos = cargar_datos_json("datos_prueba.json")
user_ok = datos["login_valido"]["usuario"]
pass_ok = datos["login_valido"]["password"]

def test_login_exitoso(driver):
    """Caso 1: Verifica login válido y redirección a inventario."""
    login = LoginPage(driver).abrir()
    login.iniciar_sesion(user_ok, pass_ok)

    inventory = InventoryPage(driver)
    assert "/inventory.html" in driver.current_url
    assert inventory.obtener_titulo().lower() == "products"

@pytest.mark.parametrize("caso", datos["logins_invalidos"])
def test_login_invalido(driver, caso):
    """Caso 2 (Negativo): Valida mensajes de error ante usuarios bloqueados o inválidos."""
    login = LoginPage(driver).abrir()
    login.iniciar_sesion(caso["usuario"], caso["password"])

    error = login.obtener_mensaje_error()
    assert caso["mensaje_esperado"] in error

def test_catalogo_productos(driver):
    """Caso 3: Verifica catálogo, elementos de interfaz y nombres/precios."""
    LoginPage(driver).abrir().iniciar_sesion(user_ok, pass_ok)
    inventory = InventoryPage(driver)

    assert inventory.obtener_titulo().lower() == "products"
    productos = inventory.obtener_lista_productos()
    assert len(productos) > 0, "No se encontraron productos en el inventario."

    for nombre, precio in productos:
        assert nombre != "", "El producto no tiene nombre"
        assert "$" in precio, "El precio no tiene formato válido"

    assert inventory.interfaz_visible()

def test_interaccion_carrito(driver):
    """Caso 4: Añade producto al carrito, valida badge y presencia en carrito."""
    LoginPage(driver).abrir().iniciar_sesion(user_ok, pass_ok)
    inventory = InventoryPage(driver)

    inventory.agregar_mochila_al_carrito()
    assert inventory.obtener_cantidad_carrito() == "1"

    inventory.ir_al_carrito()
    cart = CartPage(driver)
    assert cart.obtener_producto_en_carrito() == "Sauce Labs Backpack"

def test_flujo_compra_completo(driver):
    """Caso 5 (E2E): Flujo completo desde login hasta confirmación de orden."""
    LoginPage(driver).abrir().iniciar_sesion(user_ok, pass_ok)
    inventory = InventoryPage(driver)
    inventory.agregar_mochila_al_carrito()
    inventory.ir_al_carrito()

    cart = CartPage(driver)
    cart.ir_a_checkout()

    checkout = CheckoutPage(driver)
    datos_envio = datos["checkout"]
    checkout.completar_datos_envio(
        datos_envio["nombre"],
        datos_envio["apellido"],
        datos_envio["codigo_postal"]
    )
    checkout.finalizar_compra()

    assert "Thank you for your order!" in checkout.obtener_mensaje_confirmacion()