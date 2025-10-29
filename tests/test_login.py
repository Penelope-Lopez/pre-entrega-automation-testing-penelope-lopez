import pytest
import logging
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


# Con esto veremos los mensajes en los reportes html.

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)



# Lista de casos negativos
negative_cases = [
    (" ", " "),
    ("standard_user", " "),
    (" ", "secret_sauce"),
    ("locked_out_user", "secret_sauce")
]

@pytest.mark.parametrize("username,password", [
    (" ", " "),
    ("standard_user", " "),
    (" ", "secret_sauce"),
    ("locked_out_user", "secret_sauce"),
    ("standard_user", "secret_sauce")
    
])


def test_login(username,password):
    driver = webdriver.Chrome()
    driver.get("https://www.saucedemo.com/")

    wait = WebDriverWait(driver, 1)
    
    
# Interacción con los elementos
    wait.until(EC.presence_of_element_located((By.ID, "user-name"))).send_keys(username)
    driver.find_element(By.ID, "password").send_keys(password)
    driver.find_element(By.ID, "login-button").click()


 # Mensaje indicando tipo de caso
    if (username, password) in negative_cases:
        print(f"Caso NEGATIVO: {username}/{password} → Es correcto que NO se loguee.")
    else:
        print(f"Caso POSITIVO: {username}/{password} → Se espera login exitoso.")

    # Validación: ¿Login exitoso o error?
    
    try:
            # Espera que aparezca el inventario (login exitoso)
        wait.until(EC.presence_of_element_located((By.CLASS_NAME, "inventory_list")))
            # Validar que la URL contiene inventory.html
        assert "/inventory.html" in driver.current_url, f"No se redirigió a /inventory.html para {username}/{password}"
        logger.info(f"Validacion OK: Redireccion correcta a /inventory.html para {username}/{password}")
        print(f"Validación OK: Redirección correcta a inventory.html para {username}/{password}")
    except:
            # Si aparece mensaje de error, login falló
        error_message = driver.find_element(By.CSS_SELECTOR, "[data-test='error']").text
        assert "Epic sadface" in error_message, f"Se esperaba error pero no apareció para {username}/{password}"
        print(f"Login falló como se esperaba para {username}/{password}")

    driver.quit()


# Se ejecuta py -m pytest test_login.py -v -s para que nos muestre los mensaje de tipos de casos
# Se ejecuta py -m pytest test_login.py --html=report-test-login.html --self-contained-html para generar el reporte en html.
