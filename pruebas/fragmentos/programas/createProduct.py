# Generado por sdks/herramientas/fragmentos.mjs: el fragmento de la documentación, apuntando a Prism. No editar.
import os
from trevol import Trevol

trevol = Trevol(base_url=os.environ["TREVOL_PRISM_URL"], max_retries=0)  # lee TREVOL_API_KEY

resultado = trevol.products.create_product(
    catalog_product_input={
        "external_id": "ERP-SKU-CAF500",
        "code": "CAF-500",
        "name": "Café especial tostado 500 g",
        "unit": "94",
        "unit_price": "32000",
        "taxes": [{"code": "01", "rate": "5"}],
    },
    # idempotency_key="VENTA-2026-000123",  # opcional: si falta, el SDK pone una y la repite en los reintentos
)
print(resultado)
