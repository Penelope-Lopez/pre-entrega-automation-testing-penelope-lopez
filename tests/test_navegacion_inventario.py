
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_navegacion_inventario(login):
    driver = login #ya estariamos logueados por el fixture
    wait = WebDriverWait(driver, 1)

    # 1. Verificar título de la página
    
def test_titulo_inventario(login):
    titulo = login.find_element(By.CLASS_NAME, "title").text
    assert titulo == "Products"
    print("Título correcto")


    # 2. Comprobar que exista al menos un producto visible
    
def test_productos_visibles(login):
    productos = login.find_elements(By.CLASS_NAME, "inventory_item")
    assert len(productos) > 0
    print(f"Se encontraron {len(productos)} productos")


    # 3. Validar elementos importantes (menú y filtros)
    
    
def test_menu_presente(login):
    assert login.find_element(By.ID, "react-burger-menu-btn").is_displayed()
    print("Menú presente")

    
def test_filtro_presente(login):
    assert login.find_element(By.CLASS_NAME, "product_sort_container").is_displayed()
    print("Filtro presente")


# Se ejecuta desde consola py -m pytest tests/test_navegacion_inventario.py -v -s
# Generar reporte detallado py -m pytest tests/test_navegacion_inventario.py --html=report-test-navegacion-inventario.html --self-contained-html
