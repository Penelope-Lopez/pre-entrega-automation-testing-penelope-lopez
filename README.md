# Pre-Entrega de Automatización de Pruebas con Pytest y Selenium

## Propósito del Proyecto
Este proyecto tiene como objetivo automatizar pruebas funcionales para la aplicación web [SauceDemo](https://www.saucedemo.com/).  
Se validan flujos críticos como:
- Inicio de sesión (casos positivos y negativos).
- Navegación en el inventario.
- Operaciones en el carrito de compras (agregar producto, contador, navegación y validación de detalles).

El proyecto incluye:
- **Fixtures reutilizables** para inicializar el navegador y realizar login.
- **Tests organizados por funcionalidad**.
- **Generación de reportes HTML detallados** con resultados y metadatos.

---

## Tecnologías Utilizadas
- **Python 3.14**
- **Pytest** (framework de pruebas)
- **Selenium WebDriver** (automatización de navegador)
- **pytest-html** (reportes en HTML)
- **pytest-metadata** (información del entorno en reportes)

---

## Estructura del Proyecto
```
├── conftest.py            # Fixtures para driver y login
├── utils.py               # Funciones reutilizables (ej: perform_login)
├── run_test.py            # Script para ejecutar pruebas y generar reporte
├── tests/
│   ├── test_login.py      # Casos positivos y negativos de login
│   ├── test_navegacion_inventario.py  # Validación de inventario
│   ├── test_carrito_compras.py        # Validación del carrito
├── reports/               # Carpeta donde se guardan los reportes HTML
```

---

## Ejemplo de Reporte
Los reportes generados incluyen:
- Resumen de ejecución (tests pasados, fallidos, duración).
- Detalles por cada caso (mensajes, logs, capturas opcionales).
- Metadatos del entorno (SO, versión de Python, etc.).
