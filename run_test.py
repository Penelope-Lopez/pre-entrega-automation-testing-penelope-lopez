
import pytest
import os
from datetime import datetime

# Carpeta para los reportes
report_dir = "reports"
os.makedirs(report_dir, exist_ok=True)

# Generamos nombre del reporte con timestamp
timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
report_file = os.path.join(report_dir, f"report_{timestamp}.html")

# Lista de archivos de pruebas a ejecutar
test_files = [
    "tests/test_login.py",
    "tests/test_navegacion_inventario.py",
    "tests/test_carrito_compras.py"
]

# Argumentos para pytest con reporte detallado
pytest_args = test_files + [
    f"--html={report_file}",
    "--self-contained-html",
    "--capture=tee-sys",  # Muestra logs en consola y los guarda
    "-v",  # Modo verbose
    "-s",  # Muestra prints
    "--log-cli-level=INFO", # Captura logs en el reporte
    "--maxfail=3",  # Detener tras 3 fallos
    "--disable-warnings",  # Ocultar warnings
    "--metadata", "Proyecto", "Pre-Entrega-Automation-Testing-Penelope-Lopez",
    "--metadata", "Generated", timestamp
]

# Ejecutar pytest
exit_code = pytest.main(pytest_args)

print(f"\n✅ Reporte generado en: {report_file}")


# Intente que el reporte a generar se hiciese tann  detallado como los reportes de cada prueba pero no logre que se muestre el detalle de cada prueba.
# En los reportes por pruebas si se muestra el detalle por cada caso de prueba.