import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

    
# 1. Añadir un producto al carrito

def test_agregar_producto(login):
    driver = login
    # Hacer click en el botón para agregar
    driver.find_element(By.CSS_SELECTOR, "button[data-test='add-to-cart-sauce-labs-backpack']").click()

    # Volver a buscar el botón, ahora debería ser "remove"
    boton_remove = driver.find_element(By.CSS_SELECTOR, "button[data-test='remove-sauce-labs-backpack']")
    assert boton_remove.is_displayed(), "El producto no se añadió correctamente"
    print("Producto añadido al carrito")


# 2. Verificar que el contador del carrito se incremente correctamente
def test_contador_carrito(login):
    driver = login
    # Primero agregar el producto
    driver.find_element(By.CSS_SELECTOR, "button[data-test='add-to-cart-sauce-labs-backpack']").click()
    contador = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CLASS_NAME, "shopping_cart_badge"))
    ).text
    assert contador == "1", f"Contador incorrecto: se esperaba '1', se obtuvo '{contador}'"
    print("Contador del carrito incrementado correctamente")

# 3. Navegar al carrito de compras
def test_navegar_al_carrito(login):
    driver = login
    # Agregar producto antes de navegar
    driver.find_element(By.CSS_SELECTOR, "button[data-test='add-to-cart-sauce-labs-backpack']").click()
    driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
    WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.CLASS_NAME, "cart_list")))
    assert "cart.html" in driver.current_url, "No se navegó correctamente al carrito"
    print("Navegación al carrito exitosa")

# 4. Comprobar que el producto añadido aparezca correctamente en el carrito
def test_producto_en_carrito(login):
    driver = login
    # Agregar producto y navegar al carrito
    driver.find_element(By.CSS_SELECTOR, "button[data-test='add-to-cart-sauce-labs-backpack']").click()
    driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
    WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.CLASS_NAME, "cart_list")))
    
# Validar nombre, precio y descripción
    nombre = driver.find_element(By.CLASS_NAME, "inventory_item_name").text
    descripcion = driver.find_element(By.CLASS_NAME, "inventory_item_desc").text
    precio = driver.find_element(By.CLASS_NAME, "inventory_item_price").text

    # Valores esperados
    nombre_esperado = "Sauce Labs Backpack"
    descripcion_esperada = "carry.allTheThings() with the sleek, streamlined Sly Pack that melds uncompromising style with unequaled laptop and tablet protection."
    precio_esperado = "$29.99"

    # Asserts
    assert nombre == nombre_esperado, f"Nombre incorrecto: {nombre}"
    assert descripcion == descripcion_esperada, f"Descripción incorrecta: {descripcion}"
    assert precio == precio_esperado, f"Precio incorrecto: {precio}"

    # Mensaje detallado
    print(f"Validación exitosa:\n- Nombre: {nombre}\n- Descripción: {descripcion}\n- Precio: {precio}")


# Se ejecuta desde consola py -m pytest tests/test_carrito_compras.py -v -s
# Generar reporte detallado py -m pytest tests/test_carrito_compras.py --html=report-test-carrito-compras.html --self-contained-html